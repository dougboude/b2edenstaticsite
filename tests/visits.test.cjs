const test = require("node:test");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");

test("counts foreground reading up to the idle cutoff and the final partial page", () => {
  let now = 10000;
  const hooks = {}, samples = [], values = new Map();
  const storage = { getItem: k => values.get(k), setItem: (k,v) => values.set(k,v) };
  const document = { hidden: false, referrer: "", addEventListener: (k,v) => hooks[k] = v };
  vm.runInNewContext(fs.readFileSync("site/visits.js","utf8"), {
    crypto: require("node:crypto").webcrypto, document, location: { pathname: "/" },
    localStorage: storage, sessionStorage: storage, performance: { now: () => now },
    Date: { now: () => now }, addEventListener: (k,v) => hooks[k]=v, setInterval: f => hooks.tick=f,
    Blob: class { constructor(parts) { this.payload = JSON.parse(parts[0]); } },
    navigator: { sendBeacon: (_,body) => {samples.push(body.payload); return true;} }
  });
  assert.equal(samples[0].seconds,0);
  now += 300000; hooks.tick();
  assert.equal(samples.at(-1).seconds,120);
  hooks.keydown(); now += 5000; document.hidden = true; hooks.visibilitychange();
  assert.equal(samples.at(-1).seconds,125);
  now += 30000; document.hidden = false; hooks.visibilitychange();
  now += 3300; hooks.pagehide();
  assert.equal(samples.at(-1).seconds,128);
});
