"""Integration checks on an explicitly supplied empty local test database."""
import io
import os
import unittest
import uuid
from unittest.mock import patch
from urllib.parse import urlsplit

import psycopg

import app as storefront
from admin import ADMIN_COOKIE, LOGIN_COOKIE, STAGES, digest

ORIGIN = "https://www.b2edenwellness.com"
HEADERS = {"Origin": ORIGIN}


class StorefrontAddressTest(unittest.TestCase):
    def test_public_pages_use_one_analytics_origin(self):
        client = storefront.app.test_client()
        for path in ("/", "/coaching.html?source=shop"):
            with self.subTest(path=path):
                response = client.get(path, base_url="https://b2edenwellness.com")
                self.assertEqual(response.status_code, 308)
                self.assertEqual(response.location, ORIGIN + path)
                with client.get(path, base_url=ORIGIN) as page:
                    self.assertEqual(page.status_code, 200)


class CoachingPhoneTest(unittest.TestCase):
    def test_optional_phone_formats(self):
        inquiry = dict(name="Test", email="inquiry@example.test", message="Please contact me.",
                       submissionId=str(uuid.uuid4()))
        client = storefront.app.test_client()
        with patch("app.connect") as connect, patch("app.enqueue"):
            db = connect.return_value.__enter__.return_value
            for phone in (None, "", "555 0123", "4175550123", "(417) 555-0123", "1-417-555-0123",
                          " +1 (417) 555-0123 ", "+44 (20) 7946 0958"):
                with self.subTest(phone=phone), patch.dict(os.environ, SITE_URL=ORIGIN):
                    db.execute.return_value.fetchone.side_effect = [None, (0,)]
                    data = inquiry if phone is None else dict(inquiry, phone=phone)
                    response = client.post("/api/coaching", json=data, base_url=ORIGIN)
                    self.assertEqual(response.status_code, 201)
                    self.assertEqual(db.execute.call_args.args[1][-1], (phone or "").strip())
            connect.reset_mock()
            for phone in ("abc", "123", "417-55-0123", "(417 555-0123", "417) 555-0123",
                          "417--555-0123", "417-555-ABCD", "+4412345678901234", 4175550123):
                with self.subTest(phone=phone):
                    response = client.post("/api/coaching", json=dict(inquiry, phone=phone), base_url=ORIGIN)
                    self.assertEqual(response.status_code, 400)
                    self.assertIn("(417) 555-0123", response.json["message"])
            connect.assert_not_called()


@unittest.skipUnless(os.getenv("DASHBOARD_TEST_DATABASE_URL"), "requires an empty local test database")
class DashboardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        url = os.environ["DASHBOARD_TEST_DATABASE_URL"]
        if urlsplit(url).hostname not in {"localhost", "127.0.0.1"}:
            raise ValueError("Use a disposable local database")
        with psycopg.connect(url) as db:
            if db.execute("SELECT to_regnamespace('b2e_outreach')").fetchone()[0]:
                raise ValueError("Provide an empty database")
        cls.settings = patch.dict(os.environ, DATABASE_URL=url, SITE_URL=ORIGIN,
                                  EMAIL_FROM="shop@example.test", STOREFRONT_COACH_IDS="coach-a,coach-b")
        cls.settings.start()
        cls.addClassCleanup(cls.settings.stop)
        # Simulate an existing installation before the pilot migration.
        with psycopg.connect(url) as db:
            db.execute("CREATE SCHEMA b2e_outreach")
            db.execute("""CREATE TABLE b2e_outreach.submissions(id uuid PRIMARY KEY,kind text NOT NULL,
                name text NOT NULL,email text NOT NULL,message text NOT NULL,created_at timestamptz DEFAULT now())""")
            cls.old = uuid.uuid4()
            db.execute("INSERT INTO b2e_outreach.submissions(id,kind,name,email,message) VALUES (%s,'coaching','Earlier','first@example.test','Original')",(cls.old,))
        storefront.initialize()
        storefront.initialize()

    def setUp(self):
        self.client = storefront.app.test_client()

    def call(self, method, path, **kwargs):
        return self.client.open(path, method=method, base_url=ORIGIN, headers=HEADERS, **kwargs)

    def login(self, coach="coach-a"):
        start = self.call("GET","/admin/login")
        self.assertEqual(start.status_code,302)
        self.assertTrue(start.location.startswith("https://app.b2edenwellness.com/api/storefront/authorize?challenge="))
        cookie = self.client.get_cookie(LOGIN_COOKIE, domain=urlsplit(ORIGIN).hostname)
        with patch("admin.urlopen",return_value=io.BytesIO(('{"id":"'+coach+'"}').encode())):
            response = self.call("POST","/admin/callback",data={"ticket":"fixture"})
        return cookie.value,response

    def test_access(self):
        self.assertEqual(self.call("GET",f"/admin/inquiries/{self.old}").status_code,302)
        self.assertEqual(self.login("ordinary-user")[1].status_code,403)
        verifier,response = self.login()
        self.assertEqual(response.status_code,303)
        self.client.set_cookie(LOGIN_COOKIE,verifier,domain=urlsplit(ORIGIN).hostname)
        with patch("admin.urlopen",return_value=io.BytesIO(b'{"id":"coach-a"}')):
            self.assertEqual(self.call("POST","/admin/callback",data={"ticket":"same"}).status_code,403)
        self.assertEqual(self.client.post("/admin/logout", base_url=ORIGIN,headers={"Origin":"https://other.test"}).status_code,403)
        self.assertEqual(self.call("POST","/admin/logout").status_code,303)
        self.assertEqual(self.call("GET","/admin").status_code,302)

    @patch.dict(os.environ, STOREFRONT_COACH_IDS="coach-a")
    def test_one_approved_coach(self):
        self.assertEqual(self.login("coach-b")[1].status_code, 403)
        self.assertEqual(self.login("coach-a")[1].status_code, 303)
        self.assertEqual(self.call("GET", "/admin").status_code, 200)

    def test_sign_out_from_an_open_dashboard_tab(self):
        host = urlsplit(ORIGIN).hostname
        for expired in (False, True):
            with self.subTest(expired=expired):
                self.login()
                token = self.client.get_cookie(ADMIN_COOKIE, domain=host).value
                if expired:
                    with storefront.connect() as db:
                        db.execute("UPDATE coach_sessions SET expires_at=now() WHERE token=%s", (digest(token),))
                result = self.client.post("/admin/logout", base_url=ORIGIN, headers={"Sec-Fetch-Site":"same-origin"})
                self.assertEqual((result.status_code, result.location), (303, "/"))
                self.assertIsNone(self.client.get_cookie(ADMIN_COOKIE, domain=host))
                with storefront.connect() as db:
                    active = db.execute("SELECT expires_at>now() FROM coach_sessions WHERE token=%s",
                                        (digest(token),)).fetchone()[0]
                    self.assertFalse(active)
                self.assertEqual(self.call("GET", "/admin").status_code, 302)
        self.assertEqual(self.call("POST", "/admin/logout").location, "/")
        self.assertEqual(self.client.post("/admin/logout", base_url=ORIGIN).status_code, 403)
        self.assertEqual(self.client.post("/admin/logout", base_url=ORIGIN,
                         headers={"Origin":"null", "Sec-Fetch-Site":"cross-site"}).status_code, 403)

    def test_coaching(self):
        self.login()
        detail = self.call("GET",f"/admin/inquiries/{self.old}")
        self.assertIn(b"Not provided",detail.data)
        self.assertIn(b"Original",detail.data)
        self.assertIn("no-store",detail.headers["Cache-Control"])
        for i,phone in enumerate(("555 0100","")):
            ident = uuid.uuid4()
            data = dict(name="Test coach inquiry", email=f"inquiry{i}@example.test",message="<script>private</script>",submissionId=str(ident))
            if phone:
                data["phone"] = phone
            self.assertEqual(self.call("POST","/api/coaching",json=data).status_code,201)
            self.assertEqual(self.call("POST","/api/coaching",json=data).status_code,200)
            detail = self.call("GET",f"/admin/inquiries/{ident}")
            self.assertIn((phone or "Not provided").encode(),detail.data)
            self.assertIn(b"&lt;script&gt;",detail.data)
        prior = "New"
        for stage in STAGES:
            response = self.call("POST",f"/admin/inquiries/{ident}",data={"previous":prior,"stage":stage})
            self.assertEqual(response.status_code,303)
            listing = self.call("GET", response.location)
            self.assertIn(b"Coaching status saved.", listing.data)
            self.assertIn(f'<span class="stage">{stage}</span>'.encode(), listing.data)
            prior = stage
        self.login("coach-b")
        self.assertIn(b"selected>Closed",self.call("GET",f"/admin/inquiries/{ident}").data)
        self.assertEqual(self.call("POST",f"/admin/inquiries/{ident}",data={"previous":"New","stage":"Active Client"}).status_code,409)
        with storefront.connect() as db:
            notices = db.execute("SELECT payload->>'text' FROM mail_queue WHERE payload->>'subject'='New Back to Eden coaching inquiry'").fetchall()
            self.assertEqual(len(notices),2)
            for (notice,) in notices:
                self.assertNotIn("<script>private</script>",notice)
                self.assertIn("/admin",notice)

    def test_community_and_stats(self):
        self.login()
        email = "member@example.test"
        self.assertEqual(self.call("POST","/api/community",json={"submissionId":str(uuid.uuid4()),"name":"Member","email":email}).status_code,201)
        with storefront.connect() as db:
            before = db.execute("SELECT consent_at,confirm_token,unsubscribe_token FROM community WHERE email=%s",(email,)).fetchone()
        data = {"action":"resend","email":email}
        self.assertIn(b"queued",self.call("POST","/admin/community",data=data).data)
        with storefront.connect() as db:
            self.assertEqual(before,db.execute("SELECT consent_at,confirm_token,unsubscribe_token FROM community WHERE email=%s",(email,)).fetchone())
        visit = dict(visitor=str(uuid.uuid4()),visit=str(uuid.uuid4()),event=str(uuid.uuid4()),seconds=0,page="/index.html",referrer="example.org")
        self.assertEqual(self.call("POST","/api/visit",json=visit).status_code,204)
        self.assertEqual(self.call("POST","/api/visit",json={**visit,"page":"/admin"}).status_code,400)
        self.call("POST","/membership/confirm",data={"token":before[1]})
        self.assertIn(b"No pending signup",self.call("POST","/admin/community",data=data).data)
        summary = self.call("GET", "/admin/community").data
        for view in ("confirmed", "new"):
            path = f"/admin/community/members/{view}"
            self.assertIn(path.encode(), summary)
            self.assertIn(email.encode(), self.call("GET", path).data)
            historical = self.call("GET", path + "?start=2000-01-01&end=2000-01-02")
            self.assertEqual(email.encode() in historical.data, view == "confirmed")
            self.assertEqual(self.client.application.test_client().get(path, base_url=ORIGIN).status_code, 302)
        visit.update(visit=str(uuid.uuid4()),event=str(uuid.uuid4()),page="/shop.html")
        self.call("POST","/api/visit",json=visit)
        self.call("POST","/membership/unsubscribe",data={"token":before[2]})
        self.assertNotIn(email.encode(), self.call("GET", "/admin/community/members/confirmed").data)
        self.assertIn(email.encode(), self.call("GET", "/admin/community/members/new").data)
        self.call("POST","/api/visit",json={**visit,"event":str(uuid.uuid4())})
        with storefront.connect() as db:
            self.assertEqual(db.execute("SELECT count(*),count(DISTINCT visitor),count(*) FILTER(WHERE member) FROM visit_pages").fetchone(),(3,1,1))
        report = self.call("GET","/admin/visitors")
        self.assertEqual(report.status_code,200)
        self.assertIn(b"example.org",report.data)
        self.assertIn(b"shop",report.data)
