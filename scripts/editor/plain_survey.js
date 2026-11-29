/* plain_survey.js: every sentence of the answers the system shows, before and after site/plain.js, so that the editor can read each
   changed line before a rule is trusted (29 November 2026).
   node scripts/editor/plain_survey.js [--all] [--tries] [--same] [--named]
   --all: every record with parts, not only the published ones; --tries: the drafts of every try too (a wider test of the rules);
   --same: also print the lines the rules left as written; --named: only the lines left as written that still name a source. */
"use strict";
const fs = require("fs"), path = require("path");
const ROOT = path.resolve(__dirname, "../..");
const { plainText, plainSentence, bodyNames } = require(path.join(ROOT, "site/plain.js"));
const dir = path.join(ROOT, "data/auto/answers");
const arg = a => process.argv.includes(a);
let changed = 0, kept = 0, n = 0, named = 0;
const seen = new Set();
for (const f of fs.readdirSync(dir).filter(x => /^au_.*\.json$/.test(x)).sort()) {
  const d = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
  if (!arg("--all") && !arg("--tries") && d.status !== "published") continue;
  const sets = [];
  if (Array.isArray(d.parts) && d.parts.length) sets.push(d.parts);
  if (arg("--tries")) for (const t of d.tries || []) if (Array.isArray(t.parts)) sets.push(t.parts);
  if (!sets.length) continue;
  n++;
  const src = (d.sources || []).map(s => ({ short: s.short, name: s.name, kind: s.kind, year: s.year, id: s.ref && s.ref.id }));
  const of = id => src.find(x => x.id === id) || {};
  for (const parts of sets) for (const p of parts) {
    if (!p || !p.text || seen.has(d.id + p.text)) continue; seen.add(d.id + p.text);
    const refs = [...new Set((p.rests_on || []).map(r => r.ref))];
    const one = refs.length === 1 ? { kind: of(refs[0]).kind, year: of(refs[0]).kind === "official" ? null : of(refs[0]).year } : null;
    const out = plainText(p.text, src, one);
    const tag = `${d.id} ${p.part} [${refs.map(r => r + ":" + (of(r).kind || "?")).join(", ")}]`;
    if (out !== p.text) { changed++; if (!arg("--named")) console.log(`${tag}\n  - ${p.text}\n  + ${out}\n`); }
    else {
      kept++;
      const names = bodyNames(src);
      const isNamed = p.text.split(/(?<=[.!?])\s+(?=[A-Z])/).some(x => plainSentence(x, names, one, "body").named);
      if (isNamed) named++;
      if (arg("--same") || (arg("--named") && isNamed)) console.log(`${tag}\n  = ${p.text}\n`);
    }
  }
}
console.log(`${n} answers; ${changed} lines changed, ${kept} left as written (${named} of them still name a source)`);
