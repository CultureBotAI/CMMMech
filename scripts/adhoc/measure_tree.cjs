// Measure three cold visits to a rendered material tree over gzip on loopback.
// From the repository root with Playwright and Chromium available, run
// node scripts/adhoc/measure_tree.cjs [pages-directory]. BROWSER can name a Chromium binary.
// Times start at navigation. A link counts after it passes a hit test and another frame.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const zlib = require("node:zlib");
const {chromium} = require("playwright");

const root = process.argv[2] || "pages";
const files = new Map();
const mime = {html: "text/html", css: "text/css", js: "text/javascript", json: "application/json"};
function add(name) {
  files.set(name, zlib.gzipSync(fs.readFileSync(path.join(root, name)), {level: 6}));
}
for (const name of ["catalogue-tree.html", "style.css", "theme-toggle.js", "index.json"]) add(name);
const lists = path.join(root, "tree");
if (fs.existsSync(lists)) {
  for (const file of fs.readdirSync(lists)) if (file.endsWith(".json")) add("tree/" + file);
}
const server = http.createServer((req, res) => {
  const key = req.url.slice(1), body = files.get(key);
  if (!body) return res.writeHead(404).end();
  res.writeHead(200, {
    "Content-Type": mime[key.split(".").pop()] + "; charset=utf-8",
    "Content-Encoding": "gzip", "Content-Length": body.length, "Cache-Control": "no-store",
  });
  res.end(body);
});

async function sample(browser, base) {
  const context = await browser.newContext({
    viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
    serviceWorkers: "block",
  });
  const page = await context.newPage();
  const cdp = await context.newCDPSession(page);
  await cdp.send("Network.enable");
  await cdp.send("Network.setCacheDisabled", {cacheDisabled: true});
  await cdp.send("Network.emulateNetworkConditions", {
    offline: false, latency: 400, downloadThroughput: 50000, uploadThroughput: 50000, connectionType: "cellular3g",
  });
  await cdp.send("Emulation.setCPUThrottlingRate", {rate: 4});
  await page.addInitScript(() => {
    const tick = () => new Promise(requestAnimationFrame);
    async function shown(css) {
      for (;;) {
        await tick();
        if (performance.now() > 30000) throw Error("Timeout waiting for " + css);
        const link = document.querySelector(css);
        if (!link?.href || link.closest("[aria-busy=true]")) continue;
        const box = link.getBoundingClientRect();
        if (!box.width || !box.height) continue;
        if (box.top < 0 || box.bottom > innerHeight) {
          link.scrollIntoView({block: "center"});
          continue;
        }
        if (!link.contains(document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2))) continue;
        await tick();
        return link;
      }
    }
    function resources() {
      return [...performance.getEntriesByType("navigation"), ...performance.getEntriesByType("resource")]
        .map(r => [new URL(r.name).pathname.slice(1), r.encodedBodySize]);
    }
    window.treeTiming = (async () => {
      const category = await shown(".mt-category");
      const categoryMs = Math.round(performance.now());
      const initial = resources();
      const kind = new URLSearchParams(category.hash.slice(1)).get("category");
      const count = category.querySelector(".mt-count").textContent;
      category.click();
      const first = await shown(".mt-record");
      const rowMs = Math.round(performance.now());
      first.click();
      const full = await shown("a.mt-source");
      return {
        categoryMs, rowMs, detailMs: Math.round(performance.now()), kind, count,
        id: document.querySelector(".mt-primary-id").textContent, href: full.href,
        initialBytes: initial.reduce((sum, [, bytes]) => sum + bytes, 0), files: resources(),
      };
    })();
  });
  await page.goto(base + "catalogue-tree.html", {waitUntil: "domcontentloaded"});
  const result = await page.evaluate(() => window.treeTiming);
  await context.close();
  for (const [name, size] of result.files) assert.equal(size, files.get(name).length, name);
  const rows = JSON.parse(zlib.gunzipSync(files.get("index.json")));
  const members = rows.filter(r => r.material_kind.replaceAll("_", " ") === result.kind)
    .sort((a, b) => a.name.localeCompare(b.name) || a.id.localeCompare(b.id));
  assert.equal(String(members.length), result.count);
  assert.equal(members[0].id, result.id);
  assert.equal(base + members[0].page, result.href);
  return result;
}

async function main() {
  await new Promise((resolve, reject) => server.on("error", reject).listen(0, "127.0.0.1", resolve));
  const base = "http://127.0.0.1:" + server.address().port + "/";
  const browser = await chromium.launch({executablePath: process.env.BROWSER, args: [
    "--disable-background-networking", "--disable-component-update", "--disable-sync", "--renderer-process-limit=1",
  ]});
  try {
    console.log("Chromium", browser.version(), "gzip level 6, bytes and milliseconds");
    for (let run = 1; run <= 3; run++) console.log(JSON.stringify({run, ...await sample(browser, base)}));
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; }).finally(() => server.close());
