// Smoke test of the built public site (site/public) in a real browser at 390 x 844 and 1280 x 800: the main views render
// (site 2.3: each drug has one page, and the research page's old address opens it), a section opens from a drug page's
// menu and an answer opens in it, the quiz answers a tap, and no step shows horizontal scroll or a console or page error.
// Rewritten on 13 November 2026 after the workspace reset (the first smoke test lived in a temporary folder and was lost).
// Usage: node scripts/ux/smoke.js [--port N]   (build first: node site/build.js && python3 -I site/build_public.py)
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const ROOT = path.resolve(__dirname, "..", "..", "site", "public");
const PORT = +((process.argv.indexOf("--port") > 0 && process.argv[process.argv.indexOf("--port") + 1]) || 0);
// the file types as Cloudflare Pages serves them (2.26: on a computer the start page now gets Insight ready by itself, so its runtime is fetched here too)
const TYPES = { ".html": "text/html; charset=utf-8", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".css": "text/css",
  ".js": "text/javascript", ".mjs": "text/javascript", ".wasm": "application/wasm", ".txt": "text/plain; charset=utf-8", ".onnx": "application/octet-stream" };
const results = [], errors = [];
const ok = (name, pass, detail) => { results.push(!!pass); console.log((pass ? "PASS " : "FAIL ") + name + (detail ? "  (" + detail + ")" : "")); };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]); if (p.endsWith("/")) p += "index.html";
  if (p === "/api/ask") { res.writeHead(200, { "Content-Type": "application/json" }); res.end('{"ok":false}'); return; }   // as the site's worker answers before its store is set up
  const f = path.join(ROOT, path.normalize(p)); if (!f.startsWith(ROOT)) { res.writeHead(403); res.end(); return; }
  fs.readFile(f, (err, buf) => { if (err) { res.writeHead(404); res.end(); return; } res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" }); res.end(buf); });
});
(async () => {
  if (!fs.existsSync(path.join(ROOT, "index.html"))) { console.error("No site/public/index.html: build first."); process.exit(2); }
  await new Promise(r => server.listen(PORT, "127.0.0.1", r));
  const BASE = "http://127.0.0.1:" + server.address().port + "/#";
  const browser = await chromium.launch({ args: ["--no-proxy-server"] });
  for (const w of [390, 1280]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: w < 700 ? 844 : 800 } });
    const p = await ctx.newPage();
    p.on("pageerror", e => errors.push(w + " page error: " + String(e).slice(0, 200)));
    p.on("console", m => { if (m.type() === "error") errors.push(w + " console error: " + m.text().slice(0, 200)); });
    const hs = async step => { const [sw, cw] = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); if (sw > cw) errors.push(w + " horizontal scroll at " + step + ": " + sw + " > " + cw); };
    await p.goto(BASE + "home"); await p.waitForTimeout(1200); await hs("home");
    const views = [["home", "view-home"], ["quiz", "view-quiz"], ["s-cannabis", "view-drug"], ["s-lsd", "view-drug"], ["s-mdma", "view-drug"], ["s-heroin", "view-drug"],
      ["s-fentanyl-and-analogues", "view-drug"], ["facts", "view-facts"], ["myths", "view-myths"], ["myths/q-cl_fent_touch", "view-myths"], ["checking/kits", "view-checking"], ["interactions", "view-interactions"], ["emergency", "view-emergency"],
      ["s-cannabis/evidence", "view-drug"], ["s-cannabis/part-d-help", "view-drug"], ["s-mdma/part-d-kits", "view-drug"], ["howto", "view-howto"], ["a/lsd/cl_lsd_chromosomes", "view-shared"]];
    const wrong = [];
    for (const [h, v] of views) { await p.evaluate(x => { location.hash = x; }, "#" + h); await p.waitForTimeout(450); await hs(h);
      const a = await p.evaluate(() => (document.querySelector(".view.active") || {}).id); if (a !== v) wrong.push(h + " -> " + a); }
    ok(w + ": main views render", !wrong.length, wrong.join("; "));
    // a drug page: nothing but its menu at first; a row opens its section alone, and an answer opens in it
    await p.evaluate(() => { location.hash = "#s-lsd"; }); await p.waitForTimeout(600);
    const menu = await p.evaluate(() => ({ rows: document.querySelectorAll("#secmenu .sm-b").length, shown: [...document.querySelectorAll("#drug2 .secs > .sec")].filter(x => !x.hidden).length }));
    await p.click("#secmenu .sm-b"); await p.waitForTimeout(700); await hs("section open");
    const sec = await p.evaluate(() => [...document.querySelectorAll("#drug2 .secs > .sec")].filter(x => !x.hidden).map(x => x.id));
    ok(w + ": a drug page shows its menu of sections, and a row opens its section alone", menu.rows > 4 && menu.shown === 0 && sec.length === 1, menu.rows + " rows; open: " + sec.join());
    await p.click("#drug2 .secs > .sec:not([hidden]) details.ask > summary"); await p.waitForTimeout(700);
    const opened = await p.evaluate(() => { const d = document.querySelector("#drug2 .secs > .sec:not([hidden]) details.ask"); return !!d && d.open && d.getBoundingClientRect().top >= 0; });
    await hs("answer open"); ok(w + ": an answer opens", opened === true, String(opened));
    // the quiz answers a tap
    await p.evaluate(() => { location.hash = "#quiz"; }); await p.waitForTimeout(700);
    const before = await p.evaluate(() => document.querySelector("#view-quiz").innerText.length);
    const btn = await p.$("#quizpage .qz2-o:not([disabled])");   // (site 2.4: the page's first buttons choose a drug)
    if (btn) { await btn.click(); await p.waitForTimeout(500); }
    const after = await p.evaluate(() => document.querySelector("#view-quiz").innerText.length);
    await hs("quiz"); ok(w + ": the quiz answers a tap", !!btn && after !== before, before + " -> " + after);
    // (2.31, decision 52) a short answer written ahead stands, folded, under its question on the list's page: its source is a link, and its line says the day
    if (w === 390) { await p.goto(BASE + "wanted"); await p.waitForTimeout(500);
      const q = await p.evaluate(() => { const n = typeof AUTO_QUICK === "object" && AUTO_QUICK ? Object.keys(AUTO_QUICK).length : 0, d = document.querySelector("#wanted-list details.wl-quick");
        if (d) d.open = true; return { n, has: !!d, link: !!(d && d.querySelector("a.evcite[href^='https://']")), line: d ? /Drafted automatically on \d{1,2} \w+ \d{4} from /.test(d.textContent) : false }; });
      await hs("the list"); ok(w + ": a short answer written ahead stands under its listed question, with its source as a link and its own line (or there is none to show)", q.n === 0 || (q.has && q.link && q.line), JSON.stringify(q));
      // (2.32, decision 55) how sure a short answer is, said by fixed rules where its evidence is limited or tentative, and nowhere else
      const sure = await p.evaluate(() => {
        const txt = h => { const d = document.createElement("div"); d.innerHTML = h; return ((d.querySelector(".ask-sure") || {}).textContent || "").trim(); };
        const page = { k: "page", chip: "NHS", u: "https://www.nhs.uk/x/" }, trial = { k: "paper", a: "Smith J", y: "2021", t: "A trial", doi: "10.1000/x", kind: "Trial" }, review = { k: "paper", a: "Lee K", y: "2020", t: "A review", doi: "10.1000/y", kind: "Review of studies" };
        return { trial: txt(insQuickHtml({ lines: [{ t: "In one trial, the extract eased stress.", r: 0, q: "preliminary evidence that the extract eased stress" }], refs: [trial] })),
          page: txt(insQuickHtml({ lines: [{ t: "There is no evidence that LSD is addictive.", r: 0 }], refs: [page] })),
          tentative: txt(insQuickHtml({ lines: [{ t: "Research suggests kava may help with anxiety.", r: 0 }, { t: "Kava can harm the liver.", r: 1 }], refs: [page, review] })),
          animals: txt(insQuickHtml({ lines: [{ t: "In rats, the drug lowered pain.", r: 0 }], refs: [review] })) }; });
      ok(w + ": a short answer says how sure it is where its evidence is limited (studies alone, animals, its sources' own doubt) or tentative, and says nothing where it rests on an official page or a review with no doubt",
        sure.trial === "Limited evidence. It rests on one study and its source says the evidence is limited or unclear." && sure.page === "" && sure.tentative === "Not certain. Its sources say this only tentatively."
        && sure.animals === "Limited evidence. Some of it comes from studies in animals or cells, not in people.", JSON.stringify(sure));
      // an answer the editor held is never shown; a short answer kept under a reader's own waiting question stands folded in their list, and leaves once the question is answered
      const held = await p.evaluate(() => { const a = { lines: [{ t: "One sentence here.", r: 0 }], refs: [{ k: "page", chip: "NHS", u: "https://www.nhs.uk/x/" }], fp: "a".repeat(20) }, before = quickOk(a); QUICK_HELD.push("a".repeat(20)); const after = quickOk(a); QUICK_HELD.pop(); return [before, after]; });
      ok(w + ": a short answer the editor held is never shown", held[0] === true && held[1] === false, JSON.stringify(held));
      await p.goto(BASE + "home"); await p.waitForTimeout(500);
      const kept = await p.evaluate(() => {
        const day = new Date().toISOString().slice(0, 10), a = { lines: [{ t: "Kratom can lead to dependence.", r: 0, q: "can lead to dependence" }], refs: [{ k: "page", chip: "NCCIH (US)", u: "https://www.nccih.nih.gov/health/kratom" }], fp: "b".repeat(20) };
        localStorage.setItem("pk-asked", JSON.stringify([{ k: "is kratom addictive", q: "is kratom addictive", d: "", t: Date.now(), cv: "x", st: "wait", sent: 1, auto: 1, qa: { a, on: day } },
          { k: "is kava hard on the liver", q: "is kava hard on the liver", d: "", t: Date.now(), cv: "x", st: "ans", id: "cl_none", sent: 1, qa: { a, on: day } }]));
        askedBox(); youOpen(); const d = document.querySelector("#yousheet details.aq-quick"), has = !!d && /Kratom can lead to dependence/.test(d.textContent) && /Drafted automatically on \d{1,2} \w+ \d{4} from 1 official page/.test(d.textContent);
        const left = JSON.parse(localStorage.getItem("pk-asked") || "[]").filter(x => x.qa).map(x => x.k); youClose(); localStorage.removeItem("pk-asked"); askedBox(); return { has, left }; });
      await hs("your questions"); ok(w + ": a short answer kept with a reader's waiting question stands folded under it in their list, and is dropped once the question is answered", kept.has && kept.left.join() === "is kratom addictive", JSON.stringify(kept)); }
    await ctx.close();
  }
  ok("no horizontal scroll, no console or page errors", !errors.length, errors.slice(0, 5).join(" | "));
  await browser.close(); server.close();
  const failed = results.filter(x => !x).length;
  console.log("\n" + (results.length - failed) + " of " + results.length + " checks passed");
  process.exit(failed ? 1 : 0);
})();
