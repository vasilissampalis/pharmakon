/* answer_exam_request.js: a request for the exam of the answer written at once (scripts/auto/instant_trial.mjs, mode "answer"), made from OUR OWN wording of
   the questions that still have no answer (data/site/wanted.json, data/auto/wanted-auto.json, data/auto/lane/state.json), never a visitor's words.
   For each question the page's own code says what it would send (the drug's names and key words: insFindTerms; the official pages about the drug: insQuickOff),
   so that the exam asks the server exactly what a reader's page would.
     node scripts/editor/answer_exam_request.js BASE OUT.json [HOW_MANY]     BASE: the address of a built site served on this machine (site/public) */
"use strict";
const fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const ROOT = path.resolve(__dirname, "../.."), [base, out, many] = process.argv.slice(2);
if (!base || !out) { console.log("usage: node scripts/editor/answer_exam_request.js BASE OUT.json [HOW_MANY]"); process.exit(2); }
const W = {}; for (const f of ["data/site/wanted.json", "data/auto/wanted-auto.json"]) { const d = JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8")); for (const x of d.items || d.wanted || d.questions || []) if (x && x.id) W[x.id] = x; }
const state = JSON.parse(fs.readFileSync(path.join(ROOT, "data/auto/lane/state.json"), "utf8")).items;
const pending = Object.keys(state).filter(k => state[k].status === "none" && W[k]), shown = Object.keys(state).filter(k => state[k].status === "published" && W[k]);
(async () => {
  const b = await chromium.launch({ args: ["--no-proxy-server"] }), p = await b.newPage();
  await p.goto(base, { waitUntil: "load" }); await p.evaluate(() => pkInsight.load()); await p.waitForFunction(() => pkInsight.state() === "ready", null, { timeout: 120000 });
  // (2.34, decision 59) c: the checked answers the page would send as the nearest in meaning (insNearIds), where the built page has that function
  const askQ = async q => p.evaluate(async q => { const res = await insRank(q, {}), terms = insFindTerms(res); return { terms, off: terms ? insQuickOff(res) : [], c: terms && typeof insNearIds === "function" ? insNearIds(res, 6) : [], note: res.note, open: insOpen(res), unsure: !!res.unsure, groups: res.groups || [] }; }, q);
  const qs = [], left = []; let held = 0;
  const take = async (id, q) => { const r = await askQ(q);
    if (!r.terms) { left.push(id + ": nothing is looked up for it"); return; }
    if (r.terms.t) { if (held < 4) { held++; qs.push({ id, q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off, t: 1 }); } return; }   // (by title only: the server must give nothing; four of them, to see that it does)
    qs.push(Object.assign({ id, q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off }, r.c && r.c.length ? { c: r.c } : {}, r.unsure ? { unsure: 1 } : {})); };
  // (2.34) "from:FILE[,FILE]": the questions of earlier requests (their id and our wording), asked again of the built page, so that an exam can be sat again on the
  // very questions of an earlier one, with what the page sends now
  if (String(many || "").startsWith("from:")) {
    for (const f of many.slice(5).split(",")) { const d = JSON.parse(fs.readFileSync(f, "utf8")); for (const x of d.questions || d.items || []) if (x && x.id && typeof x.q === "string" && !qs.some(y => y.id === x.id)) await take(x.id, x.q); }
    await b.close();
    fs.writeFileSync(out, JSON.stringify({ mode: "answer", _note: "The exam of the answer written at once (docs/AUTOMATION.md, decisions 50 and 59), sat again on the questions of earlier requests, with what a reader's page would send for each now.", arms: process.env.ARMS ? JSON.parse(process.env.ARMS) : [{ writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5", try2: true }], judge: "openai/gpt-oss-120b", max_usd: +(process.env.MAX_USD || 0.07), questions: qs }, null, 1));   // (the site's own settings unless ARMS says otherwise)
    console.log(qs.length + " questions written to " + out + " (" + qs.filter(q => q.c).length + " with checked answers the page found near; " + qs.filter(q => q.off.length).length + " with official pages); left out: " + left.length + (left.length ? " (" + left.slice(0, 8).join("; ") + ")" : ""));
    return;
  }
  // (decision 52) "ahead": every question on our list that the built page shows no answer for, in the list's own wording: for the short answers written ahead
  if (many === "ahead") {
    const have = new Set(await p.evaluate(() => (typeof AUTO === "object" && AUTO ? Object.keys(AUTO) : [])));
    // (decision 57: a part of a big question is answered within it)
    for (const id of Object.keys(W)) { if (have.has("au_" + id) || have.has(id) || W[id].of) continue; const r = await askQ(W[id].q); if (!r.terms || r.terms.t || !r.open) { left.push(id); continue; } qs.push(Object.assign({ id, q: W[id].q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off }, r.c && r.c.length ? { c: r.c } : {})); }
    await b.close();
    fs.writeFileSync(out, JSON.stringify({ mode: "ahead", _note: "Short answers written ahead for the questions on our own list that have no answer shown (docs/AUTOMATION.md, decision 52): our own wording, with what a reader's page would send for each. What is written is read by the editor before any of it is shown.", max_usd: 0.25, questions: qs }, null, 1));
    console.log(qs.length + " listed questions with no answer shown written to " + out + " (" + qs.filter(q => q.off.length).length + " with official pages); left out (nothing is looked up for them, by title only, or not open): " + left.length);
    return;
  }
  // the questions as the list words them; then, for every third one, the first of the ways people ask it (short, as people type)
  const n = +many || 44, ids = pending.concat(shown.slice(0, 8));
  for (const id of ids) { if (qs.length >= Math.ceil(n * 0.75)) break; await take(id, W[id].q); }
  for (let i = 0; i < ids.length && qs.length < n; i += 3) { const w = (W[ids[i]].ways || [])[0]; if (w && String(w).length >= 8) await take(ids[i] + "~way", String(w)); }
  await b.close();
  fs.writeFileSync(out, JSON.stringify({ mode: "answer", _note: "The exam of the answer written at once (docs/AUTOMATION.md, decision 50): our own wording of questions that still have no answer, with what a reader's page would send for each. Two arms: each model writes while the other reads.",
    arms: [{ writer: "anthropic/claude-haiku-5.5", checker: "openai/gpt-6-luna" }, { writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5" }], judge: "openai/gpt-oss-120b", max_usd: 0.5, questions: qs }, null, 1));
  console.log(qs.length + " questions written to " + out + " (" + qs.filter(q => q.off.length).length + " with official pages; " + qs.filter(q => q.t).length + " that must get nothing); left out: " + left.length);
})();
