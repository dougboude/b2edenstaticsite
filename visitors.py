"""Aggregate first-party measurements for public storefront pages."""
import re
import uuid
from pathlib import Path
from os import getenv
from secrets import compare_digest

from flask import abort, render_template, request

PUBLIC = {"/" + p.name for p in (Path(__file__).parent / "src" / "pages").glob("*.html")}
BROWSERS = (("Edg", "Edge"), ("Firefox", "Firefox"), ("FxiOS", "Firefox"),
            ("OPR", "Opera"), ("Chrome", "Chrome"), ("CriOS", "Chrome"), ("Safari", "Safari"))


def initialize_visitors(db):
    db.execute("""CREATE TABLE IF NOT EXISTS visit_pages (
        event uuid PRIMARY KEY, visitor uuid NOT NULL, visit uuid NOT NULL, page text NOT NULL,
        started timestamptz NOT NULL DEFAULT now(), seconds integer NOT NULL DEFAULT 0,
        member boolean NOT NULL, browser text NOT NULL, location text NOT NULL, referrer text NOT NULL)""")
    db.execute("CREATE INDEX IF NOT EXISTS visit_pages_period ON visit_pages(started)")
    db.execute("""CREATE TABLE IF NOT EXISTS member_browsers (
        token text PRIMARY KEY, email text NOT NULL REFERENCES community(email) ON DELETE CASCADE)""")
    db.execute("CREATE INDEX IF NOT EXISTS member_browsers_email ON member_browsers(email)")
    db.execute("""CREATE TABLE IF NOT EXISTS confirmation_dates (
        email text NOT NULL, confirmed_at timestamptz NOT NULL, PRIMARY KEY(email,confirmed_at))""")
    db.execute("""INSERT INTO confirmation_dates SELECT email,confirmed_at FROM community
               WHERE confirmed_at IS NOT NULL ON CONFLICT DO NOTHING""")


def collect_visit(connect, digest, origin):
    if request.headers.get("Origin") != origin:
        abort(403)
    data = request.get_json()
    if not isinstance(data,dict) or not isinstance(data.get("page"),str) or data["page"] not in PUBLIC:
        abort(400)
    try:
        ids = tuple(uuid.UUID(data[key]) for key in ("event","visitor","visit"))
        seconds = data["seconds"]
        if type(seconds) is not int or not 0 <= seconds <= 86400:
            raise ValueError
    except (ValueError, KeyError, TypeError, AttributeError):
        abort(400)
    browser = next((label for fragment,label in BROWSERS if fragment in request.user_agent.string), "Other")
    referrer = data.get("referrer")
    if not isinstance(referrer,str) or not re.fullmatch(r"[a-z0-9.-]{1,253}",referrer):
        referrer = "Direct or unknown"
    # Cloudflare's visitor location headers are meaningful only when supplied by the edge.
    # Enable a shared origin header in Cloudflare before using its location transform.
    edge_key = getenv("CLOUDFLARE_ORIGIN_KEY","")
    location = "Unknown"
    if edge_key and compare_digest(request.headers.get("X-B2E-Origin","").encode(), edge_key.encode()):
        country = request.headers.get("CF-IPCountry","")[:2].upper()
        if country == "US":
            location = ", ".join(filter(None,[request.headers.get("CF-IPCity","")[:80],
                                               request.headers.get("CF-Region-Code","")[:12]])) or "US"
        elif re.fullmatch("[A-Z]{2}",country):
            location = country
    token = digest(request.cookies.get("__Host-b2e-member",""))
    with connect() as db:
        db.execute("""INSERT INTO visit_pages(event,visitor,visit,page,member,browser,location,referrer)
            VALUES (%s,%s,%s,%s, EXISTS(SELECT 1 FROM member_browsers b JOIN community c USING(email)
            WHERE b.token=%s AND c.status='confirmed'),%s,%s,%s) ON CONFLICT(event) DO NOTHING""",
                   (*ids,data["page"],token,browser,location,referrer))
        if seconds:
            db.execute("""UPDATE visit_pages SET seconds=greatest(seconds,least(%s,
                greatest(0,ceil(extract(epoch FROM now()-started))::int + 2))) WHERE event=%s AND visitor=%s AND visit=%s""",
                       (seconds,*ids))
    return "",204


def visitor_report(db,start,end,zone):
    # Restrict rows once for all charts and count browsers across the entire date window.
    db.execute("""CREATE TEMP TABLE period_pages ON COMMIT DROP AS SELECT * FROM visit_pages
        WHERE started >= (%s::date::timestamp AT TIME ZONE %s) AND started < ((%s::date+1)::timestamp AT TIME ZONE %s)""",
               (start,zone,end,zone))
    totals = db.execute("SELECT count(DISTINCT visitor),count(DISTINCT (visitor,visit)) FROM period_pages").fetchone()
    charts = {}
    for field,title in (("browser","Browsers"),("location","Approximate locations"),("referrer","Referring websites")):
        charts[title] = db.execute(f"""SELECT {field},count(*) FROM (
            SELECT DISTINCT ON (visitor,visit) {field} FROM period_pages ORDER BY visitor,visit,started,event
            ) first_pages GROUP BY 1 ORDER BY 2 DESC,1 LIMIT 20""").fetchall()
    groups = []
    for flag,title in ((True,"Recognized members"),(False,"Unknown visitors")):
        visits = db.execute("SELECT count(DISTINCT (visitor,visit)) FROM period_pages WHERE member=%s",(flag,)).fetchone()[0]
        pages = db.execute("""SELECT page,count(*),round(avg(seconds))::int FROM period_pages WHERE member=%s
                              GROUP BY page ORDER BY count(*) DESC,page LIMIT 20""",(flag,)).fetchall()
        paths = db.execute("""SELECT path,count(*) FROM (SELECT visitor,visit,string_agg(replace(replace(page,'/',''),'.html',''),
            ' → ' ORDER BY started,event) AS path FROM period_pages WHERE member=%s GROUP BY visitor,visit) routes
            GROUP BY path ORDER BY count(*) DESC,path LIMIT 10""",(flag,)).fetchall()
        groups.append((title,visits,pages,paths))
    return render_template("visitors.html",start=start,end=end,totals=totals,charts=charts,groups=groups)
