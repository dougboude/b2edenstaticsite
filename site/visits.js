// Only generated public content pages include this script.
(() => {
  if (!crypto.randomUUID || document.prerendering) return;
  const page = location.pathname === "/" ? "/index.html" : location.pathname;
  const idle = 120000;
  const visitGap = 1800000;
  let visitor, visit, referrer = "";
  try {
    visitor = localStorage.getItem("b2e-browser") || crypto.randomUUID();
    localStorage.setItem("b2e-browser", visitor);
    const last = Number(sessionStorage.getItem("b2e-last"));
    visit = Date.now() - last < visitGap && sessionStorage.getItem("b2e-visit") || crypto.randomUUID();
    sessionStorage.setItem("b2e-visit", visit);
    if (document.referrer) {
      const previous = new URL(document.referrer);
      if (previous.origin !== location.origin) referrer = previous.hostname;
    }
  } catch { return; }
  let event = crypto.randomUUID(), total = 0, last = performance.now(), activity = last;
  let visible = !document.hidden, sent = -1;
  function advance() {
    const now = performance.now();
    if (visible) total += Math.max(0, Math.min(now, activity + idle) - last);
    last = now;
  }
  function report() {
    advance();
    const seconds = Math.min(86400, Math.floor(total / 1000));
    if (sent === seconds) return;
    sent = seconds;
    const body = new Blob([JSON.stringify({ event, visitor, visit, page, seconds, referrer })], {type:"application/json"});
    if (!navigator.sendBeacon("/api/visit", body)) sent = -1;
  }
  function resume() {
    advance();
    if (performance.now() - activity >= visitGap) {
      report();
      event = crypto.randomUUID(); visit = crypto.randomUUID(); total = 0; sent = -1; referrer = "";
      sessionStorage.setItem("b2e-visit", visit);
    }
    activity = performance.now();
    sessionStorage.setItem("b2e-last", String(Date.now()));
  }
  for (const action of ["pointerdown","pointermove","keydown","scroll","touchstart"]) {
    addEventListener(action, () => { if (performance.now()-activity > 1000) resume(); }, {passive:true});
  }
  document.addEventListener("visibilitychange", () => {
    report(); visible = !document.hidden;
    if (visible) resume();
  });
  addEventListener("pagehide", report);
  if (visible) { resume(); report(); }
  setInterval(() => { if (visible) report(); }, 15000);
})();
