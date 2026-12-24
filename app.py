"""Serve Back to Eden's public site and record opt-in and inquiry submissions."""
import json
import logging
import os
import re
import secrets
import threading
import time
import uuid
from urllib.request import Request, urlopen

import psycopg
from flask import Flask, abort, jsonify, make_response, redirect, request, send_from_directory
from waitress import serve
from admin import configure_dashboard, digest, initialize_dashboard, set_secret
from visitors import PUBLIC, collect_visit, initialize_visitors
from phone import PHONE_HINT, PHONE_PATTERN

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 12000
SCHEMA = "b2e_outreach"
INBOX = "info@b2edenwellness.com"


def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=6,
                           options="-c search_path=b2e_outreach")


def initialize():
    with connect() as db:
        db.execute("CREATE SCHEMA IF NOT EXISTS b2e_outreach")
        db.execute("""CREATE TABLE IF NOT EXISTS submissions (
            id uuid PRIMARY KEY, kind text NOT NULL, name text NOT NULL, email text NOT NULL,
            message text NOT NULL, created_at timestamptz NOT NULL DEFAULT now())""")
        db.execute("CREATE INDEX IF NOT EXISTS submissions_email_time ON submissions(email,created_at)")
        db.execute("""CREATE TABLE IF NOT EXISTS community (
            email text PRIMARY KEY, name text NOT NULL, status text NOT NULL,
            consent_at timestamptz NOT NULL DEFAULT now(), confirmed_at timestamptz,
            confirm_token text UNIQUE, unsubscribe_token text UNIQUE NOT NULL)""")
        db.execute("""CREATE TABLE IF NOT EXISTS mail_queue (
            id uuid PRIMARY KEY, payload jsonb NOT NULL, attempts int NOT NULL DEFAULT 0,
            queued_at timestamptz NOT NULL DEFAULT now(), next_at timestamptz DEFAULT now(),
            sent_at timestamptz)""")
        initialize_dashboard(db)
        initialize_visitors(db)


def enqueue(db, to, subject, body, reply=INBOX):
    payload = dict(to=[to], subject=subject, text=body, reply_to=reply)
    payload["from"] = os.environ["EMAIL_FROM"]
    db.execute("INSERT INTO mail_queue(id,payload) VALUES (%s,%s::jsonb)",
               (uuid.uuid4(), json.dumps(payload)))


def signup(db, name, email, row):
    token = row[1] if row and row[0] == "pending" else secrets.token_urlsafe(32)
    leave = row[2] if row and row[0] == "pending" else secrets.token_urlsafe(32)
    db.execute("""INSERT INTO community(email,name,status,confirm_token,unsubscribe_token)
                  VALUES (%s,%s,'pending',%s,%s) ON CONFLICT(email) DO UPDATE SET
                  name=excluded.name,status='pending',consent_at=now(),confirmed_at=NULL,
                  confirm_token=excluded.confirm_token,unsubscribe_token=excluded.unsubscribe_token""",
               (email, name, token, leave))
    confirmation_email(db, name, email, token, leave)


def confirmation_email(db, name, email, token, leave):
    base = os.environ["SITE_URL"].rstrip("/")
    enqueue(db, email, "Confirm your Back to Eden community signup",
            f"Hi {name},\n\nConfirm your email to hear from Doug and Jen about shop news and educational pieces:\n"
            f"{base}/membership/confirm#{token}\n\nIf you didn't sign up, you can ignore this email.\n"
            f"Unsubscribe: {base}/membership/unsubscribe#{leave}")


@app.post("/api/<kind>")
def submit(kind):
    if kind not in {"community", "coaching"}:
        abort(404)
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400)
    def field(key):
        value = data.get(key)
        return value.strip() if isinstance(value, str) else ""
    name, email, message = field("name"), field("email").lower(), field("message") if kind == "coaching" else ""
    phone = data.get("phone", "") if kind == "coaching" else ""
    if not isinstance(phone, str) or len(phone) > 40 or not re.fullmatch(PHONE_PATTERN, phone):
        return jsonify(message=PHONE_HINT), 400
    phone = phone.strip()
    if (not 1 <= len(name) <= 100 or not name.isprintable() or len(email) > 254
            or not re.fullmatch(r"[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+", email)
            or "\x00" in email + message or (kind == "coaching" and not 1 <= len(message) <= 1000)):
        return jsonify(message="Please check your name, email and form details."), 400
    try:
        ident = uuid.UUID(field("submissionId"))
    except ValueError:
        abort(400)
    result = "Thank you. Doug and Jen received your inquiry."
    with connect() as db:
        db.execute("SELECT pg_advisory_xact_lock(hashtextextended(%s,0))", (email,))
        old = db.execute("SELECT kind,name,email,message,phone FROM submissions WHERE id=%s", (ident,)).fetchone()
        if old and old != (kind,name,email,message,phone):
            return jsonify(message="Please refresh the page and try again."), 409
        if kind == "community":
            member = db.execute("SELECT status,confirm_token,unsubscribe_token FROM community WHERE email=%s FOR UPDATE",
                                (email,)).fetchone()
            if member and member[0] == "confirmed":
                return jsonify(message="You’re already a confirmed member of our community.")
            result = "Check your email to confirm your Back to Eden community membership."
        if old:
            return jsonify(message=result)
        count = db.execute("SELECT count(*) FROM submissions WHERE email=%s AND created_at > now()-interval '1 hour'", (email,)).fetchone()[0]
        if count >= 3:
            return jsonify(message="Please wait an hour before submitting again."), 429
        db.execute("INSERT INTO submissions(id,kind,name,email,message,phone) VALUES (%s,%s,%s,%s,%s,%s)",
                   (ident,kind,name,email,message,phone))
        if kind == "community":
            signup(db,name,email,member)
        else:
            enqueue(db,INBOX,"New Back to Eden coaching inquiry",
                    f"An inquiry is ready for review in your private dashboard.\n{os.environ['SITE_URL'].rstrip('/')}/admin")
            enqueue(db,email,"We received your coaching inquiry",
                    f"Hi {name},\n\nThank you for reaching out to Back to Eden. Doug and Jen received your message. You can reply to this email to follow up.")
    return jsonify(message=result), 201


@app.route("/membership/<action>", methods=["GET","POST"])
def membership(action):
    if action not in {"confirm","unsubscribe"}:
        abort(404)
    if request.method == "GET":
        return send_from_directory("site","membership.html")
    token = request.form.get("token","")
    if not re.fullmatch(r"[\w-]{43}", token):
        return "This link is invalid.", 400
    recognition = None
    with connect() as db:
        if action == "confirm":
            changed = db.execute("""UPDATE community
                                    SET status='confirmed',confirmed_at=now(),confirm_token=NULL
                                    WHERE confirm_token=%s AND status='pending'
                                    RETURNING name,email""", (token,))
            member = changed.fetchone()
            if member:
                name, email = member
                recognition = secrets.token_urlsafe(32)
                db.execute("INSERT INTO member_browsers(token,email) VALUES (%s,%s)",(digest(recognition),email))
                db.execute("INSERT INTO confirmation_dates SELECT email,confirmed_at FROM community WHERE email=%s",(email,))
                enqueue(db, INBOX, "New Back to Eden community member",
                        f"{name} ({email}) confirmed their email and joined the Back to Eden community.",
                        reply=email)
        else:
            changed = db.execute("""UPDATE community SET status='unsubscribed',confirm_token=NULL
                                    WHERE unsubscribe_token=%s RETURNING email""", (token,))
            removed = changed.fetchone()
            if removed:
                db.execute("DELETE FROM member_browsers WHERE email=%s",removed)
        if not changed.rowcount:
            return "This link has expired or was already used."
    response = make_response("Your email is confirmed. Welcome to the Back to Eden community!" if recognition
                             else "You have unsubscribed from community emails.")
    if recognition:
        set_secret(response, "__Host-b2e-member", recognition, 365*86400)
    elif action == "unsubscribe":
        set_secret(response, "__Host-b2e-member", "", 0)
    return response


@app.post("/api/visit")
def measure():
    return collect_visit(connect,digest,os.environ["SITE_URL"].rstrip("/"))


def deliver_one():
    with connect() as db:
        row = db.execute("""SELECT id,payload,attempts FROM mail_queue WHERE sent_at IS NULL AND next_at<=now()
                            ORDER BY next_at LIMIT 1 FOR UPDATE SKIP LOCKED""").fetchone()
        if not row:
            return False
        ident,payload,attempts = row
        headers = {"Authorization":"Bearer "+os.environ["RESEND_API_KEY"], "Content-Type":"application/json",
                   "User-Agent":"BackToEdenWebsite/1", "Idempotency-Key":str(ident)}
        try:
            with urlopen(Request("https://api.resend.com/emails",data=json.dumps(payload).encode(),headers=headers),timeout=10) as response:
                if not json.load(response).get("id"):
                    raise ValueError("Missing provider receipt")
        except Exception:
            logging.warning("Delivery deferred for message %s (attempt %d)",ident,attempts+1)
            delay = min(3600, 30 * 2**min(attempts,7)) if attempts < 14 else None
            db.execute("UPDATE mail_queue SET attempts=attempts+1,next_at=now() + %s * interval '1 second' WHERE id=%s",(delay, ident))
        else:
            db.execute("UPDATE mail_queue SET attempts=attempts+1,sent_at=now(),payload='{}' WHERE id=%s",(ident,))
    return True


def worker():
    while True:
        try:
            if deliver_one():
                continue
        except psycopg.Error:
            logging.warning("Mail worker could not access the database")
        time.sleep(5)


@app.get("/healthz")
def health():
    with connect() as db:
        db.execute("SELECT 1 FROM submissions LIMIT 0")
    return "ok"


@app.get("/")
@app.get("/<path:path>")
def website(path="index.html"):
    if request.host == "b2edenwellness.com" and "/" + path in PUBLIC:
        target = "https://www.b2edenwellness.com" + request.path
        if request.query_string:
            target += "?" + request.query_string.decode("latin-1")
        return redirect(target, code=308)
    return send_from_directory("site",path)


configure_dashboard(app, connect, confirmation_email)


if __name__ == "__main__":
    for key in ("SITE_URL","DATABASE_URL","EMAIL_FROM","RESEND_API_KEY"):
        if not os.environ.get(key):
            raise RuntimeError("Missing setting: " + key)
    initialize()
    threading.Thread(target=worker,daemon=True).start()
    serve(app,host="0.0.0.0",port=int(os.getenv("PORT","8080")))
