/* fixword_eval.js: what the page's reading of slips in search words (site/src/app.insight.js, insFixWord, insFixName; 2.33.1) changes in what is looked up,
   on the gold set's 400 forum questions (data/verification/insight/gold-sample.json) and on a few slips of our own. Every changed line is printed, to be read.
     node scripts/editor/fixword_eval.js BASE      BASE: the address of a built site served on this machine (site/public) */
"use strict";
const fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const base = process.argv[2]; if (!base) { console.log("usage: node scripts/editor/fixword_eval.js BASE"); process.exit(2); }
const G = JSON.parse(fs.readFileSync(path.join(__dirname, "../../data/verification/insight/gold-sample.json"), "utf8")).questions.map(x => x.question);
const OURS = ["can cannabis cause permanent brain damaeg", "does ketamine damge the bladder", "is kratum addictive", "is anhedonia common after quitting cannabis", "does mdma cause memroy loss", "can lsd cause flashbakcs"];
(async () => {
  const b = await chromium.launch({ args: ["--no-proxy-server"] }), p = await b.newPage();
  await p.goto(base, { waitUntil: "load" }); await p.evaluate(() => pkInsight.load()); await p.waitForFunction(() => pkInsight.state() === "ready", null, { timeout: 120000 });
  const run = async (qs, off) => p.evaluate(async ([qs, off]) => { const keep = [insFixWord, insFixName]; if (off) { insFixWord = w => w; insFixName = () => ""; }
    const out = []; for (const q of qs) { const t = insFindTerms(await insRank(q, {})); out.push(t ? JSON.stringify({ n: t.names, w: t.words }) : "null"); }
    insFixWord = keep[0]; insFixName = keep[1]; return out; }, [qs, off]);
  const all = G.concat(OURS), before = await run(all, true), after = await run(all, false); await b.close();
  let n = 0; all.forEach((q, i) => { if (before[i] !== after[i]) { n++; console.log((i >= G.length ? "OURS " : "GOLD ") + JSON.stringify(q).slice(0, 110) + "\n   before " + before[i] + "\n   after  " + after[i]); } });
  console.log(n + " of " + all.length + " questions look up something else (" + G.length + " forum questions of the gold set, " + OURS.length + " slips of our own)");
})();
