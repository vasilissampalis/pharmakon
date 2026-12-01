/* parts_exam_request.js: the exam of the answer written at once by its parts (docs/AUTOMATION.md, decision 57): broad questions in OUR OWN wording (what a drug
   is, what it does, how two differ), each with what a reader's page would send for it (the page's own code: insFindTerms, insQuickOff), asked of two arms:
   the writer as on the site, and the same writer asked for the parts (AN_FACETS). Never a visitor's words.
     node scripts/editor/parts_exam_request.js BASE OUT.json      BASE: the address of a built site served on this machine (site/public) */
"use strict";
const fs = require("fs"), { chromium } = require("playwright");
const [base, out] = process.argv.slice(2);
if (!base || !out) { console.log("usage: node scripts/editor/parts_exam_request.js BASE OUT.json"); process.exit(2); }
// our own wording: the four broad questions people sent (data/auto/wanted-auto.json, in our words) and broad questions of the same three kinds about drugs the site covers
const QS = ["What is the difference between harmine and harmaline?", "What are the effects of kanna?", "What is Amanita muscaria?", "What is Mitragyna javanica?",
  "What is kratom?", "What is kava?", "What does ketamine do?", "What is LSD?", "What does cannabis do?", "What is GHB?", "What are the effects of nitrous oxide?", "What is 2C-B?",
  "What does cocaine do?", "What is salvia?", "What is the difference between MDMA and MDA?", "Is ketamine the same as PCP?", "What is the difference between psilocybin and LSD?",
  "What is the difference between heroin and fentanyl?", "What is the difference between cocaine and crack?", "What is DMT?"];
(async () => {
  const b = await chromium.launch({ args: ["--no-proxy-server"] }), p = await b.newPage();
  await p.goto(base, { waitUntil: "load" }); await p.evaluate(() => pkInsight.load()); await p.waitForFunction(() => pkInsight.state() === "ready", null, { timeout: 120000 });
  const qs = [], left = [];
  for (const q of QS) {
    const r = await p.evaluate(async q => { const res = await insRank(q, {}), terms = insFindTerms(res); return { terms, off: terms ? insQuickOff(res) : [] }; }, q);
    if (!r.terms || r.terms.t) { left.push(q + (r.terms && r.terms.t ? " (by title only)" : " (nothing is looked up)")); continue; }
    qs.push({ id: "parts-" + (qs.length + 1), q, names: r.terms.names, words: r.terms.words, also: r.terms.also || [], off: r.off });
  }
  await b.close();
  fs.writeFileSync(out, JSON.stringify({ mode: "answer", _note: "The exam of the answer written at once by its parts (docs/AUTOMATION.md, decision 57): broad questions in our own wording, with what a reader's page would send for each. Two arms: the writer as on the site, and the same writer asked for the parts. Every sentence given is read by the editor before the parts are turned on.",
    arms: [{ writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5" }, { writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5", parts: true }], judge: "openai/gpt-oss-120b", max_usd: 0.3, questions: qs }, null, 1));
  console.log(qs.length + " questions written to " + out + " (" + qs.filter(q => q.off.length).length + " with official pages); left out: " + (left.join("; ") || "none"));
})();
