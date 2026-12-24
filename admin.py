"""Private storefront dashboard and browser-bound wellness sign-in."""
import hashlib
import json
import os
import re
import secrets
from datetime import date, timedelta
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

from flask import Blueprint, abort, g, redirect, render_template, request, url_for
from visitors import visitor_report

WELLNESS = "https://app.b2edenwellness.com/api/storefront"
ADMIN_COOKIE = "__Host-b2e-coach"
LOGIN_COOKIE = "__Host-b2e-handoff"
STAGES = ("New", "Follow-up", "Onboarding", "Active Client", "Closed")
ZONE = "America/Chicago"
CONFIRMATION_PERIOD = """d.confirmed_at >= (%s::date::timestamp AT TIME ZONE %s)
                         AND d.confirmed_at < ((%s::date+1)::timestamp AT TIME ZONE %s)"""


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def coach_ids():
    ids = {item.strip() for item in os.getenv("STOREFRONT_COACH_IDS", "").split(",") if item.strip()}
    return ids if len(ids) <= 2 else set()


def initialize_dashboard(db):
    db.execute("ALTER TABLE submissions ADD COLUMN IF NOT EXISTS phone text NOT NULL DEFAULT ''")
    db.execute("ALTER TABLE submissions ADD COLUMN IF NOT EXISTS stage text NOT NULL DEFAULT 'New'")
    db.execute("""CREATE TABLE IF NOT EXISTS coach_sessions (
        token text PRIMARY KEY, challenge text UNIQUE NOT NULL, coach text NOT NULL,
        expires_at timestamptz NOT NULL DEFAULT now() + interval '1 hour')""")
    db.execute("ALTER TABLE community ADD COLUMN IF NOT EXISTS admin_resent_at timestamptz")


def set_secret(response, key, value, ttl):
    response.set_cookie(key, value, max_age=ttl, secure=True, httponly=True, samesite="Lax", path="/")


def configure_dashboard(app, connect, send_confirmation):
    bp = Blueprint("admin", __name__, url_prefix="/admin")

    @bp.after_request
    def private(response):
        response.headers.update({"Cache-Control": "private, no-store", "Referrer-Policy": "same-origin",
                                 "X-Robots-Tag": "noindex, nofollow", "X-Content-Type-Options": "nosniff",
                                 "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'"})
        return response

    @bp.before_request
    def protect():
        if request.method == "POST":
            site = os.environ["SITE_URL"].rstrip("/")
            origin = request.headers.get("Origin")
            if request.endpoint == "admin.logout":
                # Some browsers omit Origin on a form POST but still identify a same-origin navigation.
                same_origin_form = (origin in (None, "null") and request.host == urlsplit(site).netloc
                                    and request.headers.get("Sec-Fetch-Site") == "same-origin")
                if origin != site and not same_origin_form:
                    abort(403)
                return None  # An expired session can still finish signing out.
            if origin != site:
                abort(403)
        if request.endpoint in {"admin.start", "admin.callback"}:
            return None
        token = request.cookies.get(ADMIN_COOKIE, "")
        if re.fullmatch(r"[\w-]{43}", token):
            with connect() as db:
                row = db.execute("SELECT coach FROM coach_sessions WHERE token=%s AND expires_at>now()",
                                 (digest(token),)).fetchone()
            if row and row[0] in coach_ids():
                g.coach = row[0]
                return None
        if request.method == "GET":
            return redirect(url_for("admin.start"))
        abort(403)

    @bp.get("/login")
    def start():
        if not coach_ids():
            return "Storefront coach sign-in has not been configured.", 503
        if request.host != urlsplit(os.environ["SITE_URL"]).netloc:
            return redirect(os.environ["SITE_URL"].rstrip("/") + "/admin/login")
        verifier = secrets.token_urlsafe(32)
        response = redirect(WELLNESS + "/authorize?challenge=" + digest(verifier))
        set_secret(response, LOGIN_COOKIE, verifier, 600)
        return response

    @bp.route("/callback", methods=["GET", "POST"])
    def callback():
        if request.method == "GET":
            return render_template("admin-callback.html")
        verifier = request.cookies.get(LOGIN_COOKIE, "")
        ticket = request.form.get("ticket", "")
        if not re.fullmatch(r"[\w-]{43}", verifier) or not 1 <= len(ticket) <= 4096:
            abort(403)
        payload = json.dumps({"ticket": ticket, "verifier": verifier}).encode()
        try:
            with urlopen(Request(WELLNESS + "/redeem", data=payload,
                                 headers={"Content-Type": "application/json"}), timeout=6) as upstream:
                coach = json.load(upstream)["id"]
        except HTTPError as exc:
            abort(403 if exc.code in (400, 401, 403) else 503)
        except (URLError, TimeoutError, ValueError, KeyError):
            abort(503)
        if coach not in coach_ids():
            abort(403)
        token = secrets.token_urlsafe(32)
        with connect() as db:
            db.execute("DELETE FROM coach_sessions WHERE expires_at < now() - interval '5 minutes'")
            row = db.execute("""INSERT INTO coach_sessions(token,challenge,coach) VALUES (%s,%s,%s)
                               ON CONFLICT(challenge) DO NOTHING RETURNING coach""",
                             (digest(token), digest(verifier), coach)).fetchone()
            if not row:
                abort(403)
        response = redirect(url_for("admin.home"), code=303)
        set_secret(response, ADMIN_COOKIE, token, 3600)
        set_secret(response, LOGIN_COOKIE, "", 0)
        return response

    @bp.post("/logout")
    def logout():
        token = request.cookies.get(ADMIN_COOKIE, "")
        if re.fullmatch(r"[\w-]{43}", token):
            with connect() as db:
                db.execute("UPDATE coach_sessions SET expires_at=now() WHERE token=%s AND expires_at>now()",
                           (digest(token),))
        response = redirect("/", code=303)
        set_secret(response, ADMIN_COOKIE, "", 0)
        set_secret(response, LOGIN_COOKIE, "", 0)
        return response

    @bp.get("")
    @bp.get("/")
    def home():
        page = list_page()
        with connect() as db:
            rows = db.execute("""SELECT id,name,created_at AT TIME ZONE %s,stage FROM submissions
                WHERE kind='coaching' ORDER BY created_at DESC,id DESC LIMIT 51 OFFSET %s""",
                              (ZONE, 50*(page-1))).fetchall()
        return render_template("inquiries.html", rows=rows[:50], more=len(rows)>50, page=page)

    @bp.route("/inquiries/<uuid:ident>", methods=["GET","POST"])
    def inquiry(ident):
        page = list_page()
        conflict = False
        with connect() as db:
            if request.method == "POST":
                stage = request.form.get("stage")
                if stage not in STAGES:
                    abort(400)
                changed = db.execute("""UPDATE submissions SET stage=%s WHERE id=%s AND kind='coaching'
                                        AND stage=%s""", (stage, ident, request.form.get("previous")))
                if changed.rowcount:
                    return redirect(url_for("admin.home", page=page, saved=1), code=303)
                conflict = True
            row = db.execute("""SELECT name,email,phone,message,created_at AT TIME ZONE %s,stage
                                FROM submissions WHERE kind='coaching' AND id=%s""", (ZONE,ident)).fetchone()
            if not row:
                abort(404)
        return render_template("inquiry.html", row=row, stages=STAGES, page=page,
                               conflict=conflict), 409 if conflict else 200

    @bp.route("/community", methods=["GET","POST"])
    def community():
        with connect() as db:
            start, end = reporting_period(db)
            totals = db.execute(f"""SELECT count(*) FILTER(WHERE status='confirmed'),count(*) FILTER(WHERE status='pending'),
                (SELECT count(*) FROM confirmation_dates d WHERE {CONFIRMATION_PERIOD}) FROM community""",
                                (start,ZONE,end,ZONE)).fetchone()
            email = request.form.get("email","").strip().lower()[:254]
            notice = ""
            member = None
            if email:
                member = db.execute("""SELECT name,email,confirm_token,unsubscribe_token FROM community
                    WHERE email=%s AND status='pending' FOR UPDATE""", (email,)).fetchone()
                if not member:
                    notice = "No pending signup for that email address."
                elif request.form.get("action") == "resend":
                    updated = db.execute("""UPDATE community SET admin_resent_at=now() WHERE email=%s AND
                        (admin_resent_at IS NULL OR admin_resent_at < now()-interval '1 minute')""",(email,))
                    if updated.rowcount:
                        send_confirmation(db, *member)
                        notice = "Confirmation email queued."
                    else:
                        notice = "A confirmation was just queued for this address."
        return render_template("community-admin.html", totals=totals, start=start, end=end, member=member,
                               email=email, notice=notice)

    @bp.get("/community/members/<view>")
    def members(view):
        if view not in ("confirmed", "new"):
            abort(404)
        page = list_page()
        offset = 50 * (page - 1)
        with connect() as db:
            start, end = reporting_period(db)
            if view == "confirmed":
                rows = db.execute("""SELECT name, email, confirmed_at AT TIME ZONE %s FROM community
                    WHERE status='confirmed' ORDER BY confirmed_at DESC NULLS LAST, email
                    LIMIT 51 OFFSET %s""", (ZONE, offset)).fetchall()
            else:
                rows = db.execute(f"""SELECT c.name, d.email, d.confirmed_at AT TIME ZONE %s
                    FROM confirmation_dates d LEFT JOIN community c ON c.email=d.email
                    WHERE {CONFIRMATION_PERIOD} ORDER BY d.confirmed_at DESC, d.email
                    LIMIT 51 OFFSET %s""", (ZONE, start, ZONE, end, ZONE, offset)).fetchall()
        return render_template("community-members.html", view=view, start=start, end=end,
                               rows=rows[:50], page=page, more=len(rows)>50)

    @bp.get("/visitors")
    def visitors():
        with connect() as db:
            start,end = reporting_period(db)
            return visitor_report(db,start,end,ZONE)

    app.register_blueprint(bp)


def list_page():
    return max(1, min(1000000, request.args.get("page", 1, type=int)))


def reporting_period(db):
    today = db.execute("SELECT (now() AT TIME ZONE %s)::date",(ZONE,)).fetchone()[0]
    try:
        start = date.fromisoformat(request.args.get("start", str(today-timedelta(days=6))))
        end = date.fromisoformat(request.args.get("end", str(today)))
        if start > end:
            raise ValueError
    except ValueError:
        abort(400, "Choose a valid date range.")
    return start,end
