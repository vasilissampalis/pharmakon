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
  const ask = async id => p.evaluate(async q => { const res = await insRank(q, {}), terms = insFindTerms(res); return { terms, off: terms ? insQuickOff(res) : [], note: res.note, open: insOpen(res), groups: res.groups || [] }; }, W[id].q);
  const qs = [], left = []; let held = 0;
  for (const id of pending.concat(shown.slice(0, 8))) { if (qs.length >= (+many || 44)) break; const r = await ask(id);
    if (!r.terms) { left.push(id + ": nothing is looked up for it"); continue; }
    if (r.terms.t) { if (held < 4) { held++; qs.push({ id, q: W[id].q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off, t: 1 }); } continue; }   // (by title only: the server must give nothing; four of them, to see that it does)
    qs.push({ id, q: W[id].q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off }); }
  await b.close();
  fs.writeFileSync(out, JSON.stringify({ mode: "answer", _note: "The exam of the answer written at once (docs/AUTOMATION.md, decision 50): our own wording of questions that still have no answer, with what a reader's page would send for each. Two arms: each model writes while the other reads.",
    arms: [{ writer: "anthropic/claude-haiku-5.5", checker: "openai/gpt-6-luna" }, { writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5" }], judge: "openai/gpt-oss-120b", max_usd: 0.5, questions: qs }, null, 1));
  console.log(qs.length + " questions written to " + out + " (" + qs.filter(q => q.off.length).length + " with official pages; " + qs.filter(q => q.t).length + " that must get nothing); left out: " + left.length);
})();
