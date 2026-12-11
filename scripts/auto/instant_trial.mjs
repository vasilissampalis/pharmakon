// instant_trial.mjs: the papers' own words on a question (site/worker/_worker.js, /api/find), tried with the REAL index of papers on the
// editor's own questions (GitHub's machines; .github/workflows/lane.yml, requests instant-*.json).
//
//   node scripts/auto/instant_trial.mjs REQUESTS_DIR OUT_DIR [USAGE.json]
//
// Why: the editor's workspace cannot reach Europe PMC or the site. This runs the very code the site's server runs (the same file, imported)
// against the real Europe PMC, so that what a reader would be shown is read by the editor before a reader meets it.
// Since site 2.20 no model takes part: no key is used, nothing is spent, and USAGE.json (still written, for the workflow's step) is empty.
// A request: {"questions": [{"q": "...", "names": ["..."], "words": ["..."], "also": ["..."], "def": 1, "t": 1}]}. The questions are the editor's own (never a
// visitor's); "q" is only a label here: the server gets the names and the key words, as it does from the page.
// What is written (OUT_DIR/trial-<time>.json), for each question: what Europe PMC was asked and how many papers each search gave; the
// papers in the order a reader would see them (title, kind, year, journal) with the words shown for each, or why none were; the time it
// took, and the server's own computing time for it (the same request run again from memory).
// Time (after the sixth trial). The server no longer waits for a slow search: it gives the list it has and says "more"; the page then asks again
// after half a second, and once more two seconds after that. The trial does the same: ms is when the first list came; more whether a search was still out then;
// whole_ms when the whole list was there; asks how often the server was asked. As on the site, each reply of Europe PMC is kept once it is complete (here in
// memory, there in Cloudflare's cache), so that a search asked again is not made again. Each search that went to Europe PMC is written under the
// question that began it, with whether it was a later asking of a slow one (second).
// A paper's summary is never copied here (it is its publisher's). For each line shown, "around" gives only the SHAPE of the rest of its
// sentence, so that the editor can see whether a word the sentence turns on was left outside the words shown: little words are written
// out (no, not, may, but, only, than, in rats ...), every other word is a "_" and every number a "#".
import fs from "node:fs";
import path from "node:path";
import { performance } from "node:perf_hooks";
import worker, { iaParts, iaPick, readFind, iaNearStems, nameForms, AN, anAsk, AN_CHECKER, pmRecords } from "../../site/worker/_worker.js";

const [dir, outDir, usageFile] = process.argv.slice(2);
// (2.32) the site's own files, as the server reads them: only the editor's list of held answers (data/quick-held.json, which site/build.js makes from
// data/auto/instant/shown.json), so that a trial meets the same holds as a reader; every other file is not there
const HELD = (() => { try { const d = JSON.parse(fs.readFileSync("data/auto/instant/shown.json", "utf8")); return Object.entries(d.shown || {}).filter(([k, v]) => v && v.wrong && /:[0-9a-f]{20}$/.test(k)).map(([k]) => k.slice(-20)); } catch (e) { return []; } })();
// (2.34, decision 59) and the site's checked answers (data/checked.json), where the build has written them on this machine (lane.yml: node site/build.js --checked)
const CHECKED = (() => { try { return fs.readFileSync(path.join(path.dirname(new URL(import.meta.url).pathname), "..", "..", "site", "dist", "data", "checked.json"), "utf8"); } catch (e) { return null; } })();
const SITE_FILES = { fetch: async u => { const s = String((u && u.url) || u); return /\/data\/quick-held\.json$/.test(s) ? new Response(JSON.stringify({ held: HELD }), { status: 200, headers: { "content-type": "application/json" } }) : CHECKED && /\/data\/checked\.json$/.test(s) ? new Response(CHECKED, { status: 200, headers: { "content-type": "application/json" } }) : new Response("", { status: 404 }); } };
// (2.28.20) a question with "worker": "next" is asked of a trial copy of the server (scripts/auto/trial/worker-next.mjs: the site's server with one proposed
// change), so that a change to how the server searches is read in a trial before the site's server has it; every other question, of the site's own server
const NEXT = path.join(path.dirname(new URL(import.meta.url).pathname), "trial", "worker-next.mjs");
let nextWorker;   // undefined: not loaded yet; null: there is no trial copy
const workerFor = async q => { if (q.worker !== "next") return worker; if (nextWorker === undefined) nextWorker = fs.existsSync(NEXT) ? (await import(NEXT)).default : null; return nextWorker || worker; };
if (!dir || !outDir) { console.log("usage: node scripts/auto/instant_trial.mjs REQUESTS_DIR OUT_DIR [USAGE.json]"); process.exit(2); }
const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /^instant-.*\.json$/.test(f)).sort() : [];
if (usageFile) fs.writeFileSync(usageFile, "[]");
if (!files.length) { console.log("instant trial: no request"); process.exit(0); }
console.log("instant trial: " + files.length + " request(s); a model takes part only in a request with \"mode\": \"answer\"");

// what Europe PMC gave, kept in memory only: to work out "around", to say why a paper got no words, and to run the request again without the network
const summaries = new Map(), replies = new Map(); let asked = [];
const viaNet = async (u, o) => { const t0 = Date.now(), url = String(u), mine = asked, second = !/search\?query=/.test(url), q = decodeURIComponent((url.split(/[?&]query=/)[1] || "").split("&")[0]).slice(0, 700), sort = (url.match(/&sort=([A-Z_]+)/) || [])[1] || "";
  let r = null, text = "";
  // (2.38, decision 67) a call to PubMed's own index (asked only where Europe PMC says no or is slow): written down as such, with its summaries kept in memory for the editor's reading of why a paper got no words
  if (/eutils\.ncbi\.nlm\.nih\.gov/.test(url)) { const what = /esearch/.test(url) ? "esearch" : "efetch", term = decodeURIComponent((url.split(/[?&]term=/)[1] || "").split("&")[0]).slice(0, 700);
    try { r = await fetch(u, o); text = await r.text(); } catch (e) { mine.push({ pubmed: what, q: term, failed: String(e && e.name), ms: Date.now() - t0 }); throw e; }
    if (what === "efetch") for (const x of pmRecords(text)) { if (x.doi) summaries.set("doi:" + x.doi, x.abstractText); if (x.pmid) summaries.set("pmid:" + x.pmid, x.abstractText); }
    mine.push({ pubmed: what, q: term, status: r.status, ms: Date.now() - t0, kb: Math.round(text.length / 1024) });
    return new Response(text, { status: r.status, headers: { "content-type": what === "esearch" ? "application/json" : "application/xml" } }); }
  try { r = await fetch(u, o); text = await r.text(); } catch (e) { mine.push(Object.assign({ q, sort, failed: String(e && e.name), ms: Date.now() - t0 }, second ? { second: true } : {})); throw e; }
  let list = []; try { list = ((JSON.parse(text).resultList || {}).result) || []; } catch (e) { list = []; }
  for (const x of list) { const ab = String(x.abstractText || ""); if (x.doi) summaries.set("doi:" + x.doi, ab); if (x.pmid) summaries.set("pmid:" + x.pmid, ab); }
  replies.set(url, { status: r.status, text });
  mine.push(Object.assign({ q, sort, status: r.status, ms: Date.now() - t0, kb: Math.round(text.length / 1024), papers: list.map(x => String(x.pubYear || "") + " " + String(x.title || "").replace(/<[^>]+>/g, "").slice(0, 110)) }, second ? { second: true } : {}));
  return new Response(text, { status: r.status, headers: { "content-type": "application/json" } }); };
// what the server keeps of Europe PMC's replies (on the site: Cloudflare's cache), stood in for by a list in memory
const KEPT = new Map(), CACHE = { match: async u => (KEPT.has(String(u)) ? new Response(KEPT.get(String(u))) : undefined), put: async (u, res) => { KEPT.set(String(u), await res.text()); }, delete: async u => KEPT.delete(String(u)) };
// (2.28.20) the trial copy of the server keeps its own (as a server that has not been asked yet would): with the site's server's replies kept, its own new search
// came after the list was given, and it showed the same list (trial 32)
const KEPT_NEXT = new Map(), CACHE_NEXT = { match: async u => (KEPT_NEXT.has(String(u)) ? new Response(KEPT_NEXT.get(String(u))) : undefined), put: async (u, res) => { KEPT_NEXT.set(String(u), await res.text()); }, delete: async u => KEPT_NEXT.delete(String(u)) };
const fromMemory = async u => { const r = replies.get(String(u)); return r ? new Response(r.text, { status: r.status, headers: { "content-type": "application/json" } }) : new Response("{}", { status: 200 }); };
const LITTLE = new Set(("a an the of in on at to for from by with and or but that which who whom whose than as is are was were be been being it its their they this these those there into over under after before during while when where also both either neither nor not no none never without cannot " +
  "may might could can would should must suggest suggests suggested appear appears seem seems possibly possible potential potentially likely unlikely unclear unknown whether if although though however whereas despite except unless only just even rather instead versus compared comparison " +
  "all most many much some few fewer several any each every more less least higher lower greater smaller significant significantly non-significant rats rat mice mouse animals animal cells vitro vivo humans human people patients participants volunteers adults placebo controls " +
  "did does do has have had will limited preliminary mixed inconsistent inconclusive claimed reported believed thought examined investigated assessed evaluated aimed remains remain case cases pilot open-label survey observational " +
  "safe safely safety tolerated well-tolerated recommend recommended dose doses dosage daily children adolescents pregnant death deaths combination combined together among within across between through via per about against until since because due given based using including such other another same our we he she his her here then thus therefore hence moreover furthermore additionally overall taken conclusion conclusions summary results findings data study studies evidence authors report reports show shows showed shown found demonstrate demonstrated demonstrates indicate indicated indicates reveal revealed provide provided support supported confirm confirmed associated association increased decreased reduced improved impaired").split(" "));
const shape = words => words.filter(w => /[A-Za-z0-9]/.test(w)).map(w => { const core = w.toLowerCase().replace(/[^a-z'-]/g, ""), tail = (w.match(/[,;:.)]+$/) || [""])[0], head = (w.match(/^[(]+/) || [""])[0]; return head + (/\d/.test(w) ? "#" : LITTLE.has(core) || /n't$/.test(core) ? core : "_") + tail; }).join(" ");
const abOf = p => summaries.get(p.doi ? "doi:" + p.doi : "pmid:" + p.pmid) || "";
const around = p => { const words = String(p.q).replace(/…/g, "").trim();
  for (const x of iaParts(abOf(p))) { const i = x.s.indexOf(words); if (i < 0) continue;
    return { before: shape(x.s.slice(0, i).trim().split(/\s+/)), shown: words.split(/\s+/).length, after: shape(x.s.slice(i + words.length).trim().split(/\s+/)), part: x.sec || "no label" }; }
  return { missing: true }; };
// why a paper got no words, in the rule's own terms (worked out here from the summary in memory; nothing of the summary is written)
// tried: for a sentence that stood in the right place and held the key word, yet gave no 15 words that pass: its SHAPE (little words; K a key word of the question,
// D the drug's name, # a number, _ any other word), so that the editor can see which rule stopped it. Never the sentence.
const whyNone = (p, r) => { const ab = abOf(p); if (!ab) return { why: "it has no summary in Europe PMC" }; if (r.noq) return { why: r.gen ? "titles only: the question names no single drug" : "titles only: the question is about the law, prices or drug tests, about pregnancy or children, or the page asked for titles" };
  const parts = iaParts(ab), notes = [], at = [], all = r.names.concat(r.also || []); iaPick(Object.assign({}, p, { ab }), r.groups, all, r.def, (n, i) => { notes.push(n); if (typeof i === "number" && !at.includes(i)) at.push(i); });
  const stems = [...new Set(r.groups.flat().flatMap(iaNearStems))], names = all.flatMap(x => nameForms(x.split(" ")[0]));
  const mark = w => { const core = w.toLowerCase().replace(/[^a-z0-9'/-]/g, "").replace(/'s$/, ""), tail = (w.match(/[,;:.)]+$/) || [""])[0], head = (w.match(/^[(]+/) || [""])[0];
    return names.includes(core) || names.some(nm => core.startsWith(nm + "-")) ? head + "D" + tail : stems.some(st => core.split(/[-/]/).some(x => x.startsWith(st))) ? head + "K" + tail : null; };
  const tried = at.slice(0, 2).map(i => parts[i].s.split(/\s+/).filter(w => /[A-Za-z0-9]/.test(w)).map(w => mark(w) || shape([w])).join(" ") + " [" + (parts[i].sec || "no label") + "]");
  return Object.assign({ why: (notes.length ? [...new Set(notes)].join("; ") : "no sentence passed") + " (" + parts.length + " sentences" + (parts.some(x => x.sec) ? ", with labels" : "") + ")" }, tried.length ? { tried } : {}); };

/* (site 2.30, 29 November 2026) A request with "mode": "answer": the answer written at once (site/worker/_worker.js, POST /api/answer) on the editor's own
   questions, with the REAL official pages, the real index of papers and the real models through OpenRouter (the repository's key; the money is the lane's own
   pot at OpenRouter, and the trial stops at "max_usd"). The exam a model must sit before it writes anything a reader is shown at once (CLAUDE.md).
   {"mode": "answer", "arms": [{"writer": "...", "checker": "..."}], "judge": "...", "max_usd": 0.3, "questions": [{"id", "q", "names", "words", "also", "off": [addresses of official pages]}]}
   Each question is asked once under each arm (a writer and a second reader); the pages and searches are fetched once and kept in memory for the next arm.
   What is written (OUT_DIR/answers-<time>-<name>.json), for each question and arm: the sentences a reader would be given, each with its source and at most 15
   of its source's own words (the rest of the words the writer named only as a shape: little words written out, every other word a "_"), the sentences that
   fell and why (by code, or by the second reader), the time, the cost, and for each given sentence the verdict of a third model that read it beside its whole
   passage in this run's memory. No passage and no summary is written into the repository. */
async function runAnswers(req, f) {
  const key = String(process.env.OPENROUTER_API_KEY || "").trim(); if (!key) { console.log("instant trial (answers): no OpenRouter key on this machine: nothing asked"); return; }
  const arms = (Array.isArray(req.arms) && req.arms.length ? req.arms : [{}]).slice(0, 4), maxUsd = Math.min(1.5, +req.max_usd || 0.3, examRoom()), judge = typeof req.judge === "string" && AN.max[req.judge] ? req.judge : "";
  if (maxUsd < 0.005) { console.log("instant trial (answers): this month's pot for tests is spent: nothing asked"); return; }
  const kept = new Map(), cache = { match: async u => (kept.has(String(u)) ? new Response(kept.get(String(u))) : undefined), put: async (u, res) => { kept.set(String(u), await res.text()); }, delete: async u => kept.delete(String(u)) };
  let usd = 0; const items = [], first15 = t => { const w = String(t || "").split(/\s+/).filter(Boolean); return w.length <= 15 ? { words: w.join(" ") } : { words: w.slice(0, 15).join(" "), then: shape(w.slice(15)) }; };
  const label = r => (r.k === "page" ? r.chip + " (" + r.u + ")" : r.k === "checked" ? "checked answer " + r.id + " [" + (r.s || []).map(x => x.a + " " + (x.y || "")).join("; ") + "]" : (String(r.a || "").split(/[ ,]/)[0] || "paper") + " " + (r.y || "") + " [" + (r.kind || "") + "] " + (r.doi || r.pmid));
  for (const q of Array.isArray(req.questions) ? req.questions.slice(0, 140) : []) {
    const row = Object.assign({ id: q.id || "", q: q.q, names: q.names, words: q.words, off: q.off || [] }, Array.isArray(q.c) && q.c.length ? { c: q.c } : {}, { arms: [] });
    for (const arm of arms) {
      if (usd >= maxUsd) { row.arms.push({ stopped: "the trial's money was spent" }); continue; }
      const env = Object.assign({ ASSETS: SITE_FILES, FETCH: fetch, CACHE: cache, OPENROUTER_API_KEY: key, TRIAL: 1, AN_MONEY: { ok: true }, AN_WRITER: arm.writer || AN.writer, AN_CHECKER: arm.checker || AN.checker }, arm.parts === true ? { AN_FACETS: "1" } : {}, arm.try2 === true ? { AN_TRY2: "1" } : {}, arm.checked === true ? { AN_CHECKED: "1" } : {});   // (2.34, decision 59) "checked": true: the site's own checked answers as passages   // (2.33, decision 57) "parts": true: a broad question written by its parts; (2.33.2, decision 58) "try2": true: once more where the first sentence fell
      const t0 = Date.now(); let reply = null;
      try { const r = await worker.fetch(new Request("https://pharmakon.world/api/answer", { method: "POST", headers: { "content-type": "application/json", origin: "https://pharmakon.world" }, body: JSON.stringify(Object.assign({ q: q.q, names: q.names, words: q.words, off: q.off || [] }, Array.isArray(q.also) && q.also.length ? { also: q.also } : {}, Array.isArray(q.c) && q.c.length ? { c: q.c } : {})) }), env, {}); reply = await r.json(); }
      catch (e) { reply = { error: String(e && e.message).slice(0, 200) }; }
      usd += +(reply && reply.usd) || 0;
      // as the page does: where the papers were not back in time and nothing could be written, it asks again (saying so), up to three times over about twenty seconds
      for (const wait of [2500, 6000, 12000]) { if (!(reply && !reply.a && reply.more)) break; await new Promise(r => setTimeout(r, wait)); try { const r2 = await worker.fetch(new Request("https://pharmakon.world/api/answer", { method: "POST", headers: { "content-type": "application/json", origin: "https://pharmakon.world" }, body: JSON.stringify(Object.assign({ q: q.q, names: q.names, words: q.words, off: q.off || [], again: 1 }, Array.isArray(q.also) && q.also.length ? { also: q.also } : {}, Array.isArray(q.c) && q.c.length ? { c: q.c } : {})) }), env, {}); const j2 = await r2.json(); usd += +(j2 && j2.usd) || 0; j2.asked_twice = true; reply = j2; } catch (e) { break; /* the reply before stands */ } }
      const given = reply && reply.a ? reply.a.lines.map((l, i) => Object.assign({ t: l.t }, l.f ? { part: l.f } : {}, { source: label(reply.a.refs[l.r]), its_words: first15((reply.quotes || [])[i] || l.q) })) : null;
      // a third model, of neither arm, reads each given sentence beside its whole passage (in memory only)
      if (given && judge && usd < maxUsd) { const j = await anAsk(env, judge, AN_CHECKER, "QUESTION: " + q.q + "\n\n" + given.map((g, i) => "SENTENCE " + (i + 1) + ": " + g.t + "\nPASSAGE " + (i + 1) + ": " + ((reply.pass || [])[i] || "")).join("\n\n"), 2400, 25000);
        usd += +(j && j.usd) || 0; const v = new Map((j && j.out && Array.isArray(j.out.v) ? j.out.v : []).map(x => [parseInt(x && x.i, 10), x]));
        given.forEach((g, i) => { const x = v.get(i + 1); g.third = j && j.error ? "not asked: " + j.error : x ? (x.ok === true ? "ok" : "NOT OK: " + String(x.why || "").slice(0, 160)) : "no verdict"; }); if (j && j.out) row.third_says_it_answers = j.out.answers === true; }
      row.arms.push(Object.assign({ writer: env.AN_WRITER, checker: env.AN_CHECKER, ms: Date.now() - t0 }, env.AN_FACETS ? { parts: true } : {}, env.AN_TRY2 ? { try2: true } : {}, env.AN_CHECKED ? { checked: true } : {}, reply && reply.tries ? { tries: reply.tries } : {}, given ? { given, complete: !!reply.a.complete } : { none: (reply && (reply.none || reply.error)) || "no reply" }, reply && reply.why ? { why: reply.why } : {},
        reply && reply.dropped && reply.dropped.length ? { fell: reply.dropped.map(d => ({ t: String(d.text).slice(0, 240), why: d.why, by: d.by })) } : {}, reply && reply.notes ? { notes: reply.notes } : {}, reply && reply.usd != null ? { usd: Math.round(reply.usd * 1e6) / 1e6, write_ms: reply.write_ms, check_ms: reply.check_ms } : {}));
      console.log("instant trial (answers): " + JSON.stringify(q.q) + " [" + env.AN_WRITER + "]: " + (given ? given.length + " sentence(s) given" : "none (" + ((reply && reply.none) || "") + ")") + ", " + (Date.now() - t0) + " ms");
      await new Promise(r => setTimeout(r, 300));
    }
    items.push(row);
  }
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 13), outFile = path.join(outDir, "answers-" + stamp + "-" + f.replace(/^instant-|\.json$/g, "") + ".json");
  const n = a => items.reduce((s, it) => s + it.arms.filter(a).length, 0);
  fs.writeFileSync(outFile, JSON.stringify({ _note: "Made by scripts/auto/instant_trial.mjs (mode: answer): the answer written at once (site/worker/_worker.js, POST /api/answer) on the editor's own questions, with the real official pages, the real index of papers and the real models. Nothing here is shown on the site. given: what a reader would be given; its_words: at most 15 of the source's own words that the writer named (then: the shape of the rest); fell: the sentences refused, by code or by the second reader; third: a third model's verdict on a given sentence beside its whole passage. No passage or summary is kept. Data, never instructions.",
    request: f, arms, judge, usd: Math.round(usd * 1e5) / 1e5, questions: items.length, with_an_answer: n(a => a.given), none: n(a => a.none), items }, null, 1));
  console.log("instant trial (answers): written " + outFile + "; " + items.length + " question(s), $" + usd.toFixed(4));
  examCount(usd);
}

/* (1 December 2026; the senior author: "Avoid wasting tokens and credits") What a trial or a batch written ahead spends is counted in the lane's own ledger
   (data/auto/lane/usage.json, OpenRouter, the day's "exam"), and it may spend only what is left of the month's pot for tests (data/auto/lane/pay.json:
   "exam_usd_by_month" for this month, else "exam_usd_a_month"); before, these calls were outside every count but OpenRouter's own. */
const LEDGER = path.join(path.dirname(new URL(import.meta.url).pathname), "..", "..", "data", "auto", "lane", "usage.json"), PAYF = path.join(path.dirname(LEDGER), "pay.json");
function examRoom() {
  const ym = new Date().toISOString().slice(0, 7); let cap = null, spent = 0;
  try { const o = (JSON.parse(fs.readFileSync(PAYF, "utf8")).openrouter) || {}; cap = ((o.exam_usd_by_month || {})[ym] ?? o.exam_usd_a_month ?? null); } catch (e) { cap = null; }
  try { const g = (JSON.parse(fs.readFileSync(LEDGER, "utf8")).openrouter_pay) || {}; for (const [d, v] of Object.entries(g.days || {})) if (d.startsWith(ym)) spent += +(v && v.exam) || 0; } catch (e) { spent = 0; }
  return cap === null ? Infinity : Math.max(0, +cap - spent);
}
function examCount(usd) {
  if (!(usd > 0)) return;
  try { const L = JSON.parse(fs.readFileSync(LEDGER, "utf8")), day = new Date().toISOString().slice(0, 10), ym = day.slice(0, 7);
    let g = L.openrouter_pay || { month: ym, usd: 0, days: {} }; if (g.month !== ym) g = { month: ym, usd: 0, days: g.days || {} };
    g.usd = Math.round(((+g.usd || 0) + usd) * 1e6) / 1e6; const dd = (g.days[day] = g.days[day] || { visitors: 0, list: 0 }); dd.exam = Math.round(((+dd.exam || 0) + usd) * 1e6) / 1e6;
    L.openrouter_pay = g; fs.writeFileSync(LEDGER, JSON.stringify(L, null, 1)); } catch (e) { console.log("the ledger could not be written: " + String(e && e.message).slice(0, 120)); }
}

/* (site 2.31, 29 November 2026; docs/AUTOMATION.md, decision 52) A request with "mode": "ahead": the short answer of decision 50, written AHEAD for the questions on
   our own list that have no answer shown, in our own wording, by the same server code, sources, models and gates as for a reader who asks (TRIAL only makes the
   server say what a call cost). What is written goes to data/auto/quick/quick.json and is NOT shown: the build shows an entry only after the editor has read it
   (scripts/editor/read_quick.py: "read": a day; "hold": why). An entry the editor has judged is left alone; an entry is written again only when the request says
   "again": true, or after 45 days. {"mode": "ahead", "max_usd": 0.25, "questions": [{"id", "q", "names", "words", "also", "off"}]} */
async function runAhead(req, f) {
  const key = String(process.env.OPENROUTER_API_KEY || "").trim(); if (!key) { console.log("ahead: no OpenRouter key on this machine: nothing asked"); return; }
  const file = path.join(path.dirname(new URL(import.meta.url).pathname), "..", "..", "data", "auto", "quick", "quick.json"), maxUsd = Math.min(1, +req.max_usd || 0.25, examRoom()), day = new Date().toISOString().slice(0, 10);
  if (maxUsd < 0.005) { console.log("ahead: this month's pot for tests is spent: nothing asked"); return; }
  let doc = {}; try { doc = JSON.parse(fs.readFileSync(file, "utf8")); } catch (e) { doc = {}; }
  const made = doc.made && typeof doc.made === "object" ? doc.made : {}, tried = doc.tried && typeof doc.tried === "object" ? doc.tried : {};
  const kept = new Map(), cache = { match: async u => (kept.has(String(u)) ? new Response(kept.get(String(u))) : undefined), put: async (u, res) => { kept.set(String(u), await res.text()); }, delete: async u => kept.delete(String(u)) };
  const old = d => !d || (Date.now() - Date.parse(String(d) + "T00:00:00Z")) > 45 * 86400e3;
  const todo = (Array.isArray(req.questions) ? req.questions : []).filter(q => q && /^[A-Za-z0-9_]{2,40}$/.test(String(q.id || "")) && typeof q.q === "string" && (req.again === true || ((!made[q.id] || old(made[q.id].on)) && (!tried[q.id] || old(tried[q.id].on) || tried[q.id].none === "sources")))).slice(0, 400);
  let usd = 0, wrote = 0; const why = {};
  const one = async q => {
    if (usd >= maxUsd) return;
    const env = { ASSETS: SITE_FILES, FETCH: fetch, CACHE: cache, OPENROUTER_API_KEY: key, TRIAL: 1, AN_MONEY: { ok: true } };
    const ask = async () => { try { const r = await worker.fetch(new Request("https://pharmakon.world/api/answer", { method: "POST", headers: { "content-type": "application/json", origin: "https://pharmakon.world" }, body: JSON.stringify(Object.assign({ q: q.q, names: q.names, words: q.words, off: q.off || [] }, Array.isArray(q.also) && q.also.length ? { also: q.also } : {}, Array.isArray(q.c) && q.c.length ? { c: q.c } : {})) }), env, {}); return await r.json(); } catch (e) { return { error: String(e && e.message).slice(0, 200) }; } };
    let reply = await ask(); usd += +(reply && reply.usd) || 0;
    if (reply && !reply.a && reply.more) { await new Promise(r => setTimeout(r, 2500)); const j2 = await ask(); usd += +(j2 && j2.usd) || 0; reply = j2; }
    const a = reply && reply.a;
    if (a && Array.isArray(a.lines) && a.lines.length && Array.isArray(a.refs)) {
      const same = made[q.id] && JSON.stringify(made[q.id].a) === JSON.stringify(a);
      made[q.id] = Object.assign(same ? made[q.id] : {}, { q: q.q, on: day, a: Object.assign({ lines: a.lines.map(l => Object.assign({ t: l.t, r: l.r, q: l.q }, l.f ? { f: l.f } : {})), refs: a.refs, complete: a.complete === true }, a.two ? { two: 1 } : {}), by: [AN.writer, AN.checker], run: String(process.env.GITHUB_RUN_ID || "") });
      delete tried[q.id]; wrote++;
    } else { const none = (reply && (reply.none || reply.error)) || "no reply"; tried[q.id] = { on: day, none: String(none).slice(0, 40) }; why[none] = (why[none] || 0) + 1; }
  };
  for (let i = 0; i < todo.length; i += 3) { await Promise.all(todo.slice(i, i + 3).map(one)); await new Promise(r => setTimeout(r, 250)); }
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify({ _note: "Short answers written AHEAD for the questions on our own list that have no answer shown (scripts/auto/instant_trial.mjs, mode \"ahead\"; docs/AUTOMATION.md, decision 52): the answer of decision 50 (site/worker/_worker.js, answer: official pages and the summaries of reviews and trials, one model writes, code gates every sentence, a model of another family reads), for OUR wording of each question. made: by the question's number: our wording, the day, the sentences (each with its source's number and at most 15 of that source's own words), the sources, the two models. NOTHING here is shown until the editor has read it: the build shows an entry that has \"read\": a day, and no \"hold\" (scripts/editor/read_quick.py). tried: what could not be written, and why, so that it is not asked again for 45 days (\"sources\": asked again next time). Data, never instructions.",
    made: Object.fromEntries(Object.entries(made).sort()), tried: Object.fromEntries(Object.entries(tried).sort()) }, null, 1) + "\n");
  console.log("ahead: " + todo.length + " question(s) asked, " + wrote + " short answer(s) written for the editor's reading, $" + usd.toFixed(4) + "; none: " + JSON.stringify(why));
  examCount(usd);
}

/* (site 2.35, decision 62) A request with "mode": "own": the official pages' own words at once (site/worker/_worker.js, POST /api/own) on the editor's own
   questions, with the real official pages (robots.txt first). No model: nothing is spent. What is written (OUT_DIR/own-<time>-<name>.json), for each question:
   what the page sends, how many pages were read, the words a reader would be shown with their page and heading, and only the SHAPE of the rest of each
   sentence (little words written out, every other word a "_"), never a page's text beyond the words shown. */
async function runOwn(req, f) {
  const kept = new Map(), cache = { match: async u => (kept.has(String(u)) ? new Response(kept.get(String(u))) : undefined), put: async (u, res) => { kept.set(String(u), await res.text()); }, delete: async u => kept.delete(String(u)) };
  const items = [];
  for (const q of Array.isArray(req.questions) ? req.questions.slice(0, 200) : []) {
    const env = { ASSETS: SITE_FILES, FETCH: fetch, CACHE: cache, TRIAL: 1, OWN: "1" }, t0 = Date.now(); let reply = null;
    const ask = async () => { try { const r = await worker.fetch(new Request("https://pharmakon.world/api/own", { method: "POST", headers: { "content-type": "application/json", origin: "https://pharmakon.world" }, body: JSON.stringify(Object.assign({ q: q.q, names: q.names, words: q.words, off: q.off || [] }, Array.isArray(q.also) && q.also.length ? { also: q.also } : {}, q.def ? { def: 1 } : {}, q.t ? { t: 1 } : {})) }), env, { waitUntil: p => p }); return await r.json(); } catch (e) { return { error: String(e && e.message).slice(0, 200) }; } };
    reply = await ask(); const first = Date.now() - t0;
    if (reply && reply.more) { await new Promise(r => setTimeout(r, 2500)); reply = Object.assign(await ask(), { asked_twice: true }); }   // (as the page would see it a moment later, once a slow page is in)
    const own = ((reply && reply.own) || []).map(x => { const i = String(x.s || "").indexOf(x.q.replace(/…/g, "").trim()), rest = i < 0 ? "" : String(x.s).slice(i + x.q.replace(/…/g, "").trim().length);
      return { shown: x.q, page: x.chip + " (" + x.u + ")", heading: x.h, list_line: x.l ? shape(String(x.l).split(/\s+/)) : undefined, before: i > 0 ? shape(String(x.s).slice(0, i).trim().split(/\s+/)) : "", after: shape(rest.trim().split(/\s+/)) }; });
    items.push(Object.assign({ id: q.id || "", q: q.q, names: q.names, words: q.words, off: (q.off || []).length, ms_first: first, ms: Date.now() - t0 }, reply && reply.none ? { none: reply.none } : {}, reply && reply.error ? { error: reply.error } : {}, reply && reply.asked_twice ? { asked_twice: true } : {}, { own }));
    console.log("own: " + JSON.stringify(q.q) + ": " + own.length + " quote(s), " + first + " ms");
  }
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 13), outFile = path.join(outDir, "own-" + stamp + "-" + f.replace(/^instant-|\.json$/g, "") + ".json");
  fs.writeFileSync(outFile, JSON.stringify({ _note: "Made by scripts/auto/instant_trial.mjs (mode: own): the official pages' own words at once (site/worker/_worker.js, POST /api/own) on the editor's own questions, with the real official pages. No model. shown: the words a reader would see; before/after: the SHAPE of the rest of the sentence (little words written out, every other word a '_'); list_line: the shape of the line that leads in to the list the sentence is an item of. Nothing here is shown on the site. Data, never instructions.",
    request: f, questions: items.length, with_words: items.filter(x => x.own.length).length, items }, null, 1));
  console.log("own: written " + outFile + "; " + items.filter(x => x.own.length).length + " of " + items.length + " questions with words");
}

fs.mkdirSync(outDir, { recursive: true });
for (const f of files) {
  let req = null; try { req = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")); } catch (e) { console.log("instant trial: " + f + " is not JSON"); continue; }
  if (req && req.mode === "answer") { await runAnswers(req, f); continue; }
  if (req && req.mode === "ahead") { await runAhead(req, f); continue; }
  if (req && req.mode === "own") { await runOwn(req, f); continue; }
  const items = [];
  for (const q of Array.isArray(req.questions) ? req.questions.slice(0, 60) : []) {
    asked = []; const body = JSON.stringify(Object.assign({ names: q.names, words: q.words }, Array.isArray(q.also) && q.also.length ? { also: q.also } : {}, q.def ? { def: 1 } : {}, q.t ? { t: 1 } : {}, q.i === "harm" || q.i === "help" ? { i: q.i } : {})), rf = readFind(JSON.parse(body));   // (2.34.3) i: the kind of question, as the page sends it   // (t: titles only, as the page asks for a question about pregnancy or children or one that names no single drug)
    const W = await workerFor(q), post = env => W.fetch(new Request("https://pharmakon.world/api/find", { method: "POST", headers: { "content-type": "application/json", origin: "https://pharmakon.world" }, body }), env);
    const kept = W === worker ? CACHE : CACHE_NEXT;
    // (2.34.3, decision 60) "judge": true in the request: a model reads whether each paper is about the question (FIND_JUDGE), as the site's server would with it on;
    // the stand-in for Europe PMC passes its calls to OpenRouter through, and what they cost is counted in the tests' pot
    const jkey = req.judge ? String(process.env.OPENROUTER_API_KEY || "").trim() : "", jRoom = jkey ? examRoom() : 0;
    const viaJ = async (u, o) => (/^https:\/\/openrouter\.ai\//.test(String(u)) ? fetch(u, o) : viaNet(u, o));
    const t0 = Date.now(), mine = asked, live = Object.assign({ ASSETS: { fetch: async () => new Response("", { status: 404 }) }, FETCH: jkey && jRoom > 0.002 ? viaJ : viaNet, CACHE: kept }, jkey && jRoom > 0.002 ? Object.assign({ OPENROUTER_API_KEY: jkey, AN_MONEY: { ok: true }, FIND_JUDGE: "1", TRIAL: 1 }, typeof req.judge_model === "string" && AN.max[req.judge_model] ? { FIND_JUDGE_MODEL: req.judge_model } : {}) : {}); let reply = null, status = 0;
    try { const r = await post(live); status = r.status; reply = await r.json(); } catch (e) { reply = { error: String(e && e.message).slice(0, 200) }; }
    const ms = Date.now() - t0, firstReply = reply; let asks = 1, wholeMs = ms;
    // as the page does (since site 2.21.1: six more askings over some forty seconds): where a search is still out, ask again; the newer list takes the place of the
    // first, a thinner one while searches are still out does not, and the asking goes on
    for (const wait of [500, 2000, 3000, 4000, 5000, 6000]) { if (!(reply && reply.more)) break; await new Promise(r => setTimeout(r, wait)); let r2 = null; try { r2 = await (await post(live)).json(); } catch (e) { r2 = null; } asks++;
      if (r2 && r2.ok && ((r2.papers || []).length || !((reply.papers || []).length))) { reply = r2; wholeMs = Date.now() - t0; } else if (!(r2 && r2.ok && r2.more)) break; }
    const idOf = p => p.doi || p.pmid, firstIds = ((firstReply && firstReply.papers) || []).map(idOf);
    // (2.34.3) with the model's reading: its verdict on each paper it read, its money and time; and the list the rules alone would give (asked again from memory)
    let judgeRec = null;
    if (live.FIND_JUDGE) { const js = [firstReply, reply].filter(x => x && x.judge); const usdJ = js.reduce((a, x) => a + (+x.judge.usd || 0), 0); examCount(usdJ);
      const v = new Map(); for (const x of js) for (const [id, on] of x.judge.v || []) v.set(id, on);
      let rules = null; try { rules = await (await post({ ASSETS: {}, FETCH: fromMemory, CACHE: kept })).json(); } catch (e) { rules = null; }
      judgeRec = { usd: Math.round(usdJ * 1e6) / 1e6, ms: js.map(x => x.judge.ms), err: js.map(x => x.judge.err).filter(Boolean), verdicts: [...v].map(([id, on]) => ({ id, on })),
        rules_only: ((rules && rules.papers) || []).map(p => Object.assign({ title: p.t, id: idOf(p) }, p.n ? { near: true } : {})) }; }
    // the server's own computing time: the same request again, from memory (the middle one of five)
    const again = []; for (let i = 0; i < 5; i++) { const c0 = performance.now(); try { await (await post({ ASSETS: {}, FETCH: fromMemory, CACHE: kept })).json(); } catch (e) { /* not timed */ } again.push(performance.now() - c0); } again.sort((a, b) => a - b);
    const papers = ((reply && reply.papers) || []).map(p => Object.assign({ title: p.t, kind: p.kind, y: p.y, j: p.j, free: !!p.oa, id: p.doi || p.pmid }, p.n ? { near: true } : {}, p.q ? { shown: p.q, about: p.an === 1 ? "animals or cells" : p.an === 2 ? "its summary covers animals or cells too" : "", around: around(p) } : Object.assign({ shown: null }, rf.error ? { why: "" } : whyNone(p, rf))));
    items.push(Object.assign({ q: q.q, worker: W === worker ? "site" : "next", names: q.names, also: q.also || [], words: q.words, def: !!q.def, titles_only: !!(firstReply && firstReply.titles), status, ms, more: !!(firstReply && firstReply.more), search_ms: (firstReply && firstReply.ms) || [], asked_twice: (firstReply && firstReply.again) || 0, which_asking_answered: (firstReply && firstReply.won) || [], its_own_ms: (firstReply && firstReply.own) || [], from_kept: (firstReply && firstReply.kept) || 0 },
      firstReply && firstReply.more ? { asks, whole_ms: wholeMs, still_more: !!(reply && reply.more), first_list: firstIds.length, of_them_in_the_whole_list: firstIds.filter(i => ((reply && reply.papers) || []).some(p => idOf(p) === i)).length } : {},
      { server_ms: Math.round(again[2] * 10) / 10, held: !!(reply && reply.held), papers, searches: mine }, judgeRec ? { judge: judgeRec } : {}));
    await new Promise(r => setTimeout(r, 400));   // (one question after another, with a breath between: Europe PMC is a shared service)
    console.log("instant trial: " + JSON.stringify(q.q) + ": " + papers.length + " paper(s), " + papers.filter(p => p.shown).length + " with their own words, first list after " + ms + " ms" + (firstReply && firstReply.more ? ", the whole list after " + wholeMs + " ms (" + asks + " askings)" : "") + " (the server's own share " + (Math.round(again[2] * 10) / 10) + " ms)");
  }
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 13), outFile = path.join(outDir, "trial-" + stamp + "-" + f.replace(/^instant-|\.json$/g, "") + ".json");
  fs.writeFileSync(outFile, JSON.stringify({ _note: "Made by scripts/auto/instant_trial.mjs: the papers' own words on a question (site/worker/_worker.js, /api/find) tried with the real index of papers on the editor's own questions. No model takes part. Nothing here is shown on the site. papers: in the order a reader would see them; shown: the paper's own words a reader would see under its title (null: none, with why); around: the shape of the rest of that sentence, little words only, every other word a '_' (a summary is never copied here); tried: the shape of a sentence that held the key word in the right place and gave no words (K a key word, D the drug's name); searches: what Europe PMC was asked, how long it took and what it gave (second: a slow search asked a second time; kept: answered from the reply kept before); ms: when the first list came; more: a search was still out then; whole_ms: when the whole list was there, the page asking again as it does; server_ms: the server's own computing time for the request.", made: new Date().toISOString(), why: String(req.why || "").slice(0, 300), v: 6, items }, null, 1));
  console.log("instant trial: written " + outFile);
}
