# Storefront dashboard deployment

Deploy the wellness app's CI-039 sign-in routes and the storefront feature together. Set `STOREFRONT_COACH_IDS` on both Render services to the approved coach's wellness User ID. When a second coach is ready, add their ID to both settings, separated by a comma. Each account must have verified email. The wellness role can stay USER. Removing an ID from the storefront setting revokes that coach's access when the configuration takes effect.

The production callback is https://www.b2edenwellness.com/admin/callback. Set the storefront SITE_URL to https://www.b2edenwellness.com and the wellness NEXTAUTH_URL to https://app.b2edenwellness.com. Start at /admin on the storefront. The browser returns with a two-minute ticket and gets a one-hour storefront session. Sign out ends that session. On a shared computer also sign out of the wellness app before switching accounts.

For approximate locations, enable Cloudflare's visitor location headers for the proxied storefront hostname. Add a request-header transform that **overwrites** X-B2E-Origin with a random secret on requests to that origin, then configure CLOUDFLARE_ORIGIN_KEY on the storefront with that value. Use the dashboard's Unknown category until this is in place. Only the city/region or country is stored. The collector accepts public page names and referring hostnames. It does not collect form values, URL parameters, or IP addresses.

After coordinated deployment, verify each configured coach login, a denied ordinary login, opening an existing inquiry, the optional phone field, and a status change on a designated test record. Use a controlled pending test signup for a real email resend. Historical visit counts start with this release. Community confirmation history begins with the dates available in the existing membership records.

## Local checks

Run `python build.py` and `node --test tests/visits.test.cjs`. For the PostgreSQL tests, set DASHBOARD_TEST_DATABASE_URL to an empty, disposable database on localhost and run `python -m unittest discover -s tests -v`. The suite uses fictional coaches, intercepts the wellness-ticket response, and leaves test emails in the isolated outbox.
