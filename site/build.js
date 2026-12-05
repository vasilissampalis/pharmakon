// Builds the single-file prototype from the data/ JSON files (source of truth) + src/ (template, styles, app code).
// Also injects evidence-map counts parsed from search-logs/*_DOI-LIST.md.
const fs = require("fs"); const path = require("path");
// Every author–year citation in prose must resolve to a reference (scripts/check_citations.js); a failure is reported, not fatal.
try { require("child_process").execFileSync("node", [path.join(__dirname, "..", "scripts", "check_citations.js")], { stdio: "inherit" }); } catch (e) { console.error("WARNING: unresolved in-text citations (see above)"); }
const ROOT = path.join(__dirname, "..");
const { trimQuotes } = require(path.join(__dirname, "..", "scripts", "quote_limits.js"));
const PLAIN = require(path.join(__dirname, "plain.js"));   // (2.29) a system-written sentence without its source named in it, by fixed rules
PLAIN.selftest();                                          // the rules' own test, before every build: a build with a broken rule stops here
const src = p => fs.readFileSync(path.join(__dirname, "src", p), "utf8");
const loadAll = dir => fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => f.endsWith(".json")).sort().flatMap(f => { const j = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")); return Array.isArray(j) ? j : [j]; }) : [];
const refs = loadAll(path.join(ROOT, "data/references"));
// Drug-checking services cite web pages read on a date: each source becomes an auxiliary reference (APA popover and link), kept out of the site's reference counts
const drugCheck = JSON.parse(fs.readFileSync(path.join(ROOT, "data/site/drug-checking.json"), "utf8")); delete drugCheck._note;
const dcRef = (src, id) => { src.ref = id;
  refs.push({ id, type: "webpage", title: src.title || src.url, author: [{ literal: src.publisher || "Unknown publisher", short: src.publisher || "Source" }], issued: { "date-parts": [[]] }, URL: src.url,
    accessed: { "date-parts": [String(src.read_on || "").split("-").map(Number)] }, _aux: true,
    verification: { status: "metadata-verified", metadata_source: "publisher", verified_on: src.read_on, retraction_check: { status: "not-checked", note: "Web page" } } }); };
drugCheck.services.forEach((sv, i) => (sv.sources || []).forEach((src, j) => dcRef(src, "dc-" + i + "_s" + j)));
// countries where only a report mentions drug checking or kit handouts: a sourced line, not a service
(drugCheck.countries_reported || []).forEach((cr, i) => (cr.sources || []).forEach((src, j) => dcRef(src, "dcr-" + i + "_s" + j)));
const cards = Object.fromEntries(loadAll(path.join(ROOT, "data/study-cards")).map(c => { const { id, ...rest } = c; return [id, rest]; }));
const claimsAll = loadAll(path.join(ROOT, "data/claims"));
// Publication rule: a claim is shown only in a version whose anchors a second reader has checked. While a first reader's new
// anchors wait, the last checked version (data/claims/_published/, kept by scripts/snapshot_published.py) is shown instead.
const publishedClaims = Object.fromEntries(loadAll(path.join(ROOT, "data/claims/_published")).map(c => [c.id, c]));
const held = [];
const unseen = [];
let claims = claimsAll.map(c => { const waiting = c.evidence.filter(e => e.anchor_status === "ai-located" || e.anchor_status === "unchecked").length;
  if (waiting && publishedClaims[c.id]) { held.push(c.id + " (" + waiting + " anchors wait; showing " + publishedClaims[c.id].version + " instead of " + c.version + ")"); return publishedClaims[c.id]; }
  // a new claim with no checked version yet is not shown at all until a second reader has checked its anchors
  if (waiting) { unseen.push(c.id); return null; }
  return c; }).filter(Boolean);
// Senior gate (decision p-ways-of-taking): a claim in section 7 (ways of taking a drug: forms and routes compared) goes on the site only in a
// version the senior author has approved, recorded in data/verification/senior-gate.json as {claim_id: {version, decision, date, note}}.
// Until then it is left out of the page entirely (not hidden in it), with the study cards that only it cites.
const gatePath = path.join(ROOT, "data/verification/senior-gate.json");
const gate = fs.existsSync(gatePath) ? JSON.parse(fs.readFileSync(gatePath, "utf8")) : {}; delete gate._note;
const gated = [];
for (let i = 0; i < claims.length; i++) { const c = claims[i]; if (c.section !== 7) continue;
  const g = gate[c.id], ok = g && /^approved/.test(g.decision || "");
  if (ok && g.version === c.version) continue;
  if (ok && publishedClaims[c.id] && publishedClaims[c.id].version === g.version) { claims[i] = publishedClaims[c.id]; continue; }
  gated.push(c.id + " v" + c.version); claims[i] = null; }
for (let i = claims.length - 1; i >= 0; i--) if (!claims[i]) claims.splice(i, 1);
if (gated.length) console.error("NOTE: " + gated.length + " section 7 claims left out until the senior author approves them: " + gated.join(", "));
{ const shown = new Set(claims.flatMap(c => c.evidence.map(e => e.reference))), gatedRefs = new Set(claimsAll.filter(c => c.section === 7 && !claims.some(x => x.id === c.id)).flatMap(c => c.evidence.map(e => e.reference)));
  const out = Object.keys(cards).filter(k => gatedRefs.has(cards[k].reference) && !shown.has(cards[k].reference)); out.forEach(k => delete cards[k]);
  if (out.length) console.error("NOTE: " + out.length + " study cards left out with their section 7 claims: " + out.join(", ")); }
if (held.length) console.error("NOTE: " + held.length + " claims shown at their last checked version: " + held.join("; "));
if (unseen.length) console.error("NOTE: " + unseen.length + " new claims not shown until their anchors are second-read: " + unseen.join(", "));
const monos = loadAll(path.join(ROOT, "data/monographs"));
const site = f => JSON.parse(fs.readFileSync(path.join(ROOT, "data/site", f), "utf8"));
const epiAll = ["europe", "global", "greece", "us"].flatMap(n => { const p = path.join(ROOT, "data/epidemiology", n + ".json"); return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, "utf8")).map(r => Object.assign({ _file: n }, r)) : []; });
const mapsPath = path.join(ROOT, "data/evidence-maps.json");
const maps = fs.existsSync(mapsPath) ? JSON.parse(fs.readFileSync(mapsPath, "utf8")) : {};
/* Speed (13 November 2026; the senior author: "every time I open the website… a few seconds pass"). The page was 12.6 MB of
   script, most of it read only on the answer sheet and the research pages. It now carries a light index of everything the start
   page, the drug pages, search and the quiz read; the rest is published next to it and fetched when a view needs it (see "What
   loads when" in app.core.js): data/full-<substance>.json (each claim's full text and grading, what each source says and where,
   the drug's law rows, the sources of its names and its study cards' notes), data/refs.json (every reference in full) and
   data/figures.json (the official figures). */
// the page leaves out what it never shows (each claim's changelog, and who located or checked each anchor and when); the data files keep it
const shownClaims = claims.map(c => { const { changelog, ...rest } = c; return Object.assign(rest, { evidence: c.evidence.map(e => { const { located_by, located_on, checked_by, checked_on, check_note, locate, ...ee } = e; return ee; }) }); });
const SECONDHAND = /\b(second-hand|as summari[sz]ed|as relayed)\b/i;   // the test draftWhy() in app.views.js makes on the statement
const LIGHT_CLAIM = ["id", "substance", "section", "plain", "status", "version", "relation", "pair", "documents_retraction"];
// a claim in the page: what lists, cards, flags and search read; each anchor as [reference, study card, role, anchor status]
const lightClaim = c => { const o = {};
  LIGHT_CLAIM.forEach(k => { if (c[k] != null) o[k] = c[k]; });
  o.grade = { certainty: c.grade.certainty, starting_level: c.grade.starting_level }; o.verification = { status: c.verification.status };
  o.ev = c.evidence.map(e => [e.reference, e.study_card || 0, e.role, e.anchor_status]);
  if (!c.plain) o.title = String(c.statement || "").split(/(?<=[.;])\s/)[0].slice(0, 200);   // search finds a claim without a plain line by its opening words
  if (c.debate) o.debate = 1;                                      // "Researchers disagree" shows before the debate itself is fetched
  if (SECONDHAND.test(c.statement || "")) o.secondhand = 1;        // the reason an early draft gives, before its statement is fetched
  return o; };
// the rest of a claim, in its substance's file: every other field, the grading's domains and reasoning, and each anchor's text and place
const heavyClaim = c => { const o = {};
  Object.entries(c).forEach(([k, v]) => { if (!LIGHT_CLAIM.includes(k) && !["grade", "verification", "evidence"].includes(k)) o[k] = v; });
  const { certainty, starting_level, ...g } = c.grade, { status, ...v } = c.verification;
  o.grade = g; o.verification = v;
  o.evidence = c.evidence.map(e => { const { reference, study_card, role, anchor_status, ...rest } = e; return rest; });
  return o; };
const legalDocs = loadAll(path.join(ROOT, "data/legal")).map(d => Object.assign({}, d, { entries: d.entries.map(e => { const { source_title, history, ...ee } = e; return ee; }) }));
const identityDocs = loadAll(path.join(ROOT, "data/identity"));
// what search and the drug pages read of a drug's names (all names, street names and members' names); the sources and forms are in its file
const lightIdentity = d => ({ substance: d.substance, names: d.names, street_names: d.street_names, verification: d.verification,
  members: (d.members || []).map(m => ({ name: m.name, inn: m.inn, synonyms: m.synonyms, cas: m.cas })) });
// a reference in the page: what in-text labels, links and source lists need (every author's surname, the year, the title); the full record is in data/refs.json
const lightRef = r => { const o = { id: r.id, author: (r.author || []).map(a => { const x = a.literal != null ? { literal: a.literal } : { family: a.family }; if (a.short) x.short = a.short; return x; }), issued: r.issued, title: r.title };
  ["year_suffix", "no_author", "short_title", "DOI", "_aux"].forEach(k => { if (r[k] != null) o[k] = r[k]; });
  if (!r.DOI && r.URL) o.URL = r.URL;
  return o; };
const epiRows = epiAll.map(r => ({ id: r.id, value: r.value, unit: r.unit, interval: r.interval || null, measure: r.measure, def: trimQuotes(r.measure_definition, r.value), substance: r.substance, population: r.population, geography: r.geography, data_year: r.data_year, source: r.source, edition: r.source_edition_year, where: trimQuotes(r.page_or_table, r.value), url: r.url, status: r.verification.status, verified_on: r.verification.verified_on || null, label: r.display && r.display.label || null, file: r._file }));
const epiMap = (() => { const q = site("epi-substance-map.json"); delete q._note; return q; })();
// how many checked figures each drug page has (the drug list and the research page's contents read it before the figures are fetched)
const figureCount = {}; epiRows.filter(r => r.status === "verified").forEach(r => (epiMap[r.substance] || []).forEach(s => { figureCount[s] = (figureCount[s] || 0) + 1; }));
// each substance's file: its claims' full text, its law rows, its names' sources and its study cards' notes
const full = {}, fullOf = s => (full[s] = full[s] || { claims: {} });
shownClaims.forEach(c => { fullOf(c.substance).claims[c.id] = heavyClaim(c); });
legalDocs.forEach(d => { fullOf(d.substance).legal = d; });
identityDocs.forEach(d => { const { names, street_names, verification, ...rest } = d; fullOf(d.substance).identity = rest; });
Object.entries(cards).forEach(([id, c]) => { if (!c.substance || !(c.what_would_settle_it || c.verification.source_read)) return; const f = fullOf(c.substance); (f.cards = f.cards || {})[id] = { what_would_settle_it: c.what_would_settle_it || null, source_read: c.verification.source_read || "" }; });
let simpleShown = null;
/* Sourced lines (first aid, test kits, each drug's description): a line goes on the page with the anchors a second reader has
   checked at the source ("confirmed", or "partly" / "corrected" where the line was then rewritten to what the source says).
   A line whose anchors all still wait for that check is left out and listed here (CLAUDE.md: nothing unverified). */
const ANCHOR_OK = new Set(["confirmed", "partly", "corrected"]);
/* (29 November 2026, the senior author's rule for the whole site: "we only want valid sources like academic peer reviewed papers and official websites which are
   100% validated on drug researches and official trustworthy organizations") An anchor counts only where it is a paper of data/references or a page of an official
   body (data/site/official-bodies.json: governments, their health services and agencies, UN and EU bodies, public health authorities, and the few bodies governments
   fund to inform the public). An anchor of any other site is not shown, and a line left with none is left out, and named here, until a reader finds it an official
   source or a paper. directory: the lines that say where a service or a shop is (who sells or gives out test kits): they name services, they are not evidence. */
const OFFICIAL_BODIES = JSON.parse(fs.readFileSync(path.join(ROOT, "data/site/official-bodies.json"), "utf8"));
const officialUrl = u => { let h; try { h = new URL(String(u)).hostname.toLowerCase().replace(/^www\d?\./, ""); } catch (e) { return false; }
  return Object.keys(OFFICIAL_BODIES.hosts).some(k => h === k || h.endsWith("." + k)) || OFFICIAL_BODIES.suffixes.some(s => h.endsWith(s)); };
let notOfficial = 0;
const slimLine = (l, directory) => Object.assign({ line: l.line, anchors: (l.anchors || []).filter(a => ANCHOR_OK.has(a.check)).filter(a => { const ok = directory === true || !!a.reference || officialUrl(a.url); if (!ok) notOfficial++; return ok; })
  .map(a => a.reference ? { ref: a.reference } : { publisher: a.publisher, title: a.title, url: a.url }) }, l.kind ? { kind: l.kind } : {}, Array.isArray(l.only) ? { only: l.only } : {});   // only: the drug pages a "For you" line is shown on (written for those)
const leftOut = [];
const sourcedLines = (list, what, directory) => (list || []).map(l => slimLine(l, directory)).filter(l => { if (l.anchors.length) return true; leftOut.push(what + ": " + String(l.line).slice(0, 90)); console.error("NOTE: a line of " + what + " is left out until a reader has checked an official source or a paper for it: " + String(l.line).slice(0, 70)); return false; });
const data = [
  "const EVIDENCE_MAPS = " + JSON.stringify(maps) + ";",
  "const REFS = " + JSON.stringify(refs.map(lightRef)) + ";",
  // Study cards are read one at a time: the page carries a small index (what counts and labels need) and each substance's full
  // cards are published next to it as data/cards-<substance>.json, loaded when a card is opened; the research-gap lines come with the substance's file.
  "const STUDY_CARDS = " + JSON.stringify(Object.fromEntries(Object.entries(cards).map(([id, c]) => [id, { reference: c.reference, substance: c.substance, design: c.design, verification: { status: c.verification.status }, full: c.verification.source_read && !/^abstract/i.test(c.verification.source_read) ? 1 : 0 }]))) + ";",
  "const CLAIMS = " + JSON.stringify(shownClaims.map(lightClaim)) + ";",
  // the substances that have a file of their own (data/full-<substance>.json), and each drug page's number of checked figures
  "const FULL_FILES = " + JSON.stringify(Object.keys(full).sort()) + ";",
  "const FIGURE_COUNT = " + JSON.stringify(figureCount) + ";",
  "const MONO = " + JSON.stringify(monos.find(m => m.slug === "methamphetamine") || monos[0]) + ";",
  "const MONOS = " + JSON.stringify(monos) + ";",
  "const SUBSTANCES = " + JSON.stringify(site("substances.json")) + ";",
  "const EPI = " + JSON.stringify(site("landing-stats.json")) + ";",
  "const CLASSES = " + JSON.stringify(site("classes.json")) + ";",
  "const FAMILIES_PLAIN = " + JSON.stringify(site("families-plain.json")) + ";",
  // links to harm reduction groups and official leaflets, each fetched and checked (data/site/harm-links.json; decision p-no-doses)
  // Staying safer: home tests, where kits can be had, first aid by family; only lines a second reader checked (decision s-stay-safer).
  // (How these lines are checked is said once, on the Methods page, not under each list: site 2.3.)
  "const STAY_SAFER = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/stay-safer.json"); if (!fs.existsSync(f)) return { tests: {}, signs: {} };
    const d = JSON.parse(fs.readFileSync(f, "utf8")); // a paper is cited by its reference id; kind: where the drug page shows a first-aid line (calm, help, aid)
    const mapL = (o, directory) => Object.fromEntries(Object.entries(o || {}).map(([k, v]) => [k, sourcedLines(v, "stay-safer " + k, directory)]));
    return { tests: { common: sourcedLines(d.tests.common, "stay-safer, every home test"), drugs: mapL(d.tests.drugs), more: mapL(d.tests.more), where: mapL(d.tests.where, true), none_found: d.tests.none_found || [], none_validated: d.tests.none_validated || [] },
      signs: Object.fromEntries(Object.entries(d.signs || {}).map(([k, v]) => [k, mapL(v)])) }; })()) + ";",
  // Where to get tests, country by country: only records a second reader confirmed (data/site/tests-world.json; decision p-kits-world)
  "const TESTS_WORLD = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/tests-world.json"); if (!fs.existsSync(f)) return { sellers: [], post: [], free: [], law: [] };
    const d = JSON.parse(fs.readFileSync(f, "utf8")), a = l => (l || []).map(x => ({ publisher: x.publisher, title: x.title, url: x.url }));
    const line = x => Object.assign({}, x, { anchors: a(x.anchors) });
    return { sellers: d.sellers.map(x => Object.assign({}, x, { anchors: a(x.anchors), pointers: a(x.pointers), warning: x.warning ? line(x.warning) : null })), post: d.post.map(line), free: d.free.map(line), law: d.law.map(line) }; })()) + ";",
  // Each drug's description under its name: two to four short sourced lines (data/site/descriptions.json, when it exists)
  "const DESCRIPTIONS = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/descriptions.json"); if (!fs.existsSync(f)) return {};
    const d = JSON.parse(fs.readFileSync(f, "utf8")).drugs || {};
    return Object.fromEntries(Object.entries(d).map(([slug, x]) => [slug, sourcedLines(x && x.lines, "the description of " + slug)]).filter(([, lines]) => lines.length)); })()) + ";",
  // A seller's own page for one drug's test kits (data/site/kit-links.json, when it exists): only links a second reader
  // confirmed, keyed by the seller's name as the drug page finds it (lower case, no accents)
  "const KIT_LINKS = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/kit-links.json"); if (!fs.existsSync(f)) return {};
    const d = JSON.parse(fs.readFileSync(f, "utf8")).sellers || {}, key = n => String(n == null ? "" : n).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘]/g, "'").replace(/\s+/g, " ").trim(), out = {};
    Object.values(d).forEach(x => { const links = Object.fromEntries(Object.entries((x && x.drugs) || {}).filter(([, l]) => l && /^https:\/\//.test(l.url || "") && ANCHOR_OK.has(l.check)).map(([slug, l]) => [slug, Object.assign({ url: l.url, label: l.label || "" }, x.lang ? { lang: x.lang } : {}, x.note ? { note: x.note } : {})]));
      if (x && x.name && Object.keys(links).length) out[key(x.name)] = links; });
    return out; })()) + ";",
  "const HARM_LINKS = " + JSON.stringify(fs.existsSync(path.join(ROOT, "data/site/harm-links.json")) ? site("harm-links.json") : { drugs: {} }) + ";",
  // what each study's funding or authors' ties were, flagged where they bear on the finding (data/site/funding-flags.json, keyed by study card)
  "const FUNDING_FLAGS = " + JSON.stringify(fs.existsSync(path.join(ROOT, "data/site/funding-flags.json")) ? site("funding-flags.json") : {}) + ";",
  // how much people ask about each answer's question (data/site/demand.json, from real questions; used to put the most-asked answers first)
  "const DEMAND = " + JSON.stringify(fs.existsSync(path.join(ROOT, "data/site/demand.json")) ? (() => { const q = site("demand.json"); return q.claims || {}; })() : {}) + ";",
  "const MIX_DRUGS = " + JSON.stringify((() => { const q = site("mix-drugs.json"); delete q._note; return q; })()) + ";",
  // which drug pages each answer on test kits belongs to (navigation only; data/site/kits-for.json)
  "const KITS_FOR = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/kits-for.json"); if (!fs.existsSync(f)) return {}; const q = JSON.parse(fs.readFileSync(f, "utf8")); delete q._note; return q; })()) + ";",
  // how the pages that are not one drug's page are cut into sections (data/site/pages.json; site 2.4)
  "const PAGES = " + JSON.stringify((() => { const f = path.join(ROOT, "data/site/pages.json"); if (!fs.existsSync(f)) return {}; const q = JSON.parse(fs.readFileSync(f, "utf8")); delete q._note; return q; })()) + ";",
  "const ALIASES = " + JSON.stringify(site("aliases.json")) + ";",
  "const ALIASES_EL = " + JSON.stringify(site("aliases-el.json")) + ";",
  "const GLOSSARY = " + JSON.stringify(site("glossary.json")) + ";",
  // the senior author's open decisions are read only on the review page: they arrive from data/decisions.json when it opens
  "const DECISIONS = {};",
  "const FEEL_LITTLE = " + JSON.stringify((() => { const q = site("feel-little.json"); delete q._note; return q; })()) + ";",
  "const INTERACTION_TOPICS = " + JSON.stringify((() => { const q = site("interaction-topics.json"); delete q._note; return q; })()) + ";",
  // the official figures arrive from data/figures.json when the statistics page or a research page needs them
  "const EPI_ALL = [];",
  "const EPI_MAP = " + JSON.stringify(epiMap) + ";",
  "const IDENTITY = " + JSON.stringify(identityDocs.map(lightIdentity)) + ";",
  // which drugs have law rows, and how many; the rows come with the drug's file
  "const LEGAL = " + JSON.stringify(legalDocs.map(d => ({ substance: d.substance, n: d.entries.length }))) + ";",
  "const QUESTIONS = " + JSON.stringify((() => { const q = site("questions.json"); delete q._note; for (const [slug, groups] of Object.entries(q)) { const m = monos.find(x => x.slug === slug); if (!m) continue; const inMono = new Set(m.sections.flatMap(x => x.claims)); const asked = groups.flatMap(g => g.items.map(i => i[0])); const missing = [...inMono].filter(id => !asked.includes(id)), extra = asked.filter(id => !inMono.has(id)), dup = asked.filter((id, i) => asked.indexOf(id) !== i); if (missing.length || extra.length || dup.length) console.error("WARNING: questions.json for " + slug + ": missing " + missing.join(", ") + "; not in the monograph " + extra.join(", ") + "; twice " + dup.join(", ")); } return q; })()) + ";",
  "const SIMPLE = " + JSON.stringify((() => { const q = site("simple.json"); delete q._note;
    // reading level of the simplest layer (Flesch-Kincaid grade, rough syllable count): warn above grade 7
    const syl = w => { w = w.toLowerCase().replace(/[^a-z]/g, ""); if (!w) return 0; if (w.length <= 3) return 1; w = w.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/, "").replace(/^y/, ""); const m = w.match(/[aeiouy]{1,2}/g); return m ? m.length : 1; };
    const grade = t => { const words = t.split(/\s+/).filter(Boolean); const sents = Math.max(1, (t.match(/[.!?]+/g) || []).length); const sy = words.reduce((a, w) => a + syl(w), 0); return 0.39 * words.length / sents + 11.8 * sy / words.length - 15.59; };
    // targets (docs/WRITING-RULES.md): short and But lines and True-or-false statements about grade 6 or below; How-we-know points about grade 8 or below.
    // Drug and medicine names push the score up; a line kept above target for that reason is listed in the build log, not changed.
    const over = [];
    for (const [id, c] of Object.entries(q.claims || {})) { for (const k of ["short", "but"]) { const g = grade(c[k] || ""); if (g > 6) over.push(id + "." + k + " " + g.toFixed(1)); } (c.how || []).forEach((t, i) => { const g = grade(t); if (g > 8) over.push(id + ".how[" + i + "] " + g.toFixed(1)); }); }
    for (const [slug, list] of Object.entries(q.tf || {})) list.forEach((x, i) => { const g = grade(x.statement); if (g > 6) over.push("tf." + slug + "[" + i + "] " + g.toFixed(1)); });
    if (over.length) console.error("NOTE: " + over.length + " plain-language lines read above their target grade (most because of drug or medicine names): " + over.join("; "));
    // a simple line written from an older version of its claim is left out until it is rewritten (the site then shows the claim's own plain text)
    const ver = Object.fromEntries(claims.map(c => [c.id, c.version])); const stale = [];
    for (const [id, c] of Object.entries(q.claims || {})) if (c.v && ver[id] && c.v !== ver[id]) { stale.push(id + " (" + c.v + " → " + ver[id] + ")"); delete q.claims[id]; }
    for (const id of Object.keys(q.claims || {})) if (!ver[id]) delete q.claims[id]; // a claim not on the page (waiting for a second reader or the senior gate) takes its simple lines with it
    // the sources named after each "How we know" point must match the points and the claim's own evidence
    const evOf = Object.fromEntries(claims.map(c => [c.id, new Set(c.evidence.map(e => e.reference))])); const badSrc = [];
    for (const [id, c] of Object.entries(q.claims || {})) if (c.how_src) {
      if (!Array.isArray(c.how_src) || c.how_src.length !== (c.how || []).length || c.how_src.some(l => !Array.isArray(l) || l.some(r => !evOf[id] || !evOf[id].has(r)))) { badSrc.push(id); delete c.how_src; }
    }
    if (badSrc.length) console.error("WARNING: sources of 'How we know' points left out (they no longer match the points or the evidence): " + badSrc.join(", "));
    if (stale.length) console.error("NOTE: " + stale.length + " simple lines left out until rewritten for the claim's new version: " + stale.join(", "));
    for (const [slug, list] of Object.entries(q.tf || {})) q.tf[slug] = list.filter(x => { const ok = x.v && ver[x.claim] && x.v === ver[x.claim] && q.claims[x.claim]; if (!ok) console.error("NOTE: True-or-false statement on " + x.claim + " left out until rewritten for the claim's new version"); return ok; });
    // quick questions follow the same rule: written from one version of a claim, shown only while that version stands
    for (const [slug, list] of Object.entries(q.quiz || {})) q.quiz[slug] = list.filter(x => { const ok = x.v && ver[x.claim] && x.v === ver[x.claim] && q.claims[x.claim] && Array.isArray(x.options) && x.options.length === 3 && [0, 1, 2].includes(x.answer); if (!ok) console.error("NOTE: Quick question on " + x.claim + " left out until rewritten for the claim's new version"); return ok; });
    /* Myth or fact: only the interesting cards, best first (senior author, 15 November: "less than half of them are interesting
       for most users. they feel a lot like an academic test"). data/site/tf-interest.json, when it exists, scores each statement
       (keyed by the first 12 hex characters of the SHA-1 of its words): a card under the cut for interest or for clarity is left
       out of every deck; the others carry their interest (i) and each deck lists them highest first (the page deals them in
       that order; equal scores as before). A card with no entry is shown as before. Until the file exists nothing changes. */
    { const tfi = path.join(ROOT, "data/site/tf-interest.json");
      if (fs.existsSync(tfi)) { const T = JSON.parse(fs.readFileSync(tfi, "utf8")), cut = T.cut || {}, items = T.items || {}; let out = 0, kept = 0, plain = 0;
        const key = t => require("crypto").createHash("sha1").update(String(t), "utf8").digest("hex").slice(0, 12), under = (v, c) => typeof c === "number" && typeof v === "number" && v < c;
        const iOf = x => typeof x.i === "number" ? x.i : -1;
        for (const [slug, list] of Object.entries(q.tf || {})) q.tf[slug] = list.filter(x => { const e = items[key(x.statement)]; if (!e) { plain++; return true; }
            if (under(e.interest, cut.interest) || under(e.clear, cut.clear)) { out++; return false; } if (typeof e.interest === "number") x.i = e.interest; kept++; return true; })
          .map((x, n) => [x, n]).sort((a, b) => iOf(b[0]) - iOf(a[0]) || a[1] - b[1]).map(p => p[0]);
        console.log("Myth or fact: " + out + " cards left out (under the cut in data/site/tf-interest.json: interest " + cut.interest + ", clear " + cut.clear + "); " + kept + " scored cards kept, " + plain + " without a score shown as before"); } }
    // "Why this rating" in plain words is read only on the answer sheet and the research pages: it travels with the claim's file (speed)
    const subOf = Object.fromEntries(shownClaims.map(c => [c.id, c.substance]));
    for (const [id, c] of Object.entries(q.claims || {})) if (c.rate && subOf[id]) { fullOf(subOf[id]).claims[id].rate = c.rate; delete c.rate; }
    simpleShown = q;   // the answers Insight indexes are exactly the ones with plain lines on the page (below)
    return q; })()) + ";",
  "const WORLD_LAW = " + JSON.stringify((() => { const q = site("world-law.json"); delete q._note; return q; })()) + ";",
  "const DRUGCHECK = " + JSON.stringify(drugCheck) + ";",
  "const EMERGENCY = " + JSON.stringify((() => { const q = site("emergency.json"); delete q._note; return q; })()) + ";",
  "const CURRENCY = " + JSON.stringify((() => { const q = site("currency.json"); delete q._note;
    // a newer study a first reader has read, but that is not yet in the version shown, is 'being checked'
    const cited = Object.fromEntries(claims.map(c => [c.id, new Set(c.evidence.map(e => e.reference))]));
    for (const [id, k] of Object.entries(q.claims || {})) for (const x of k.yes || []) if (x.read && !(cited[id] && cited[id].has(x.ref))) { x.checking = x.read; delete x.read; }
    return q; })()) + ";",
  "const PLANNED_QUESTIONS = " + JSON.stringify((() => { const q = site("planned-questions.json"); delete q._note; return q; })()) + ";",
  "const FORMS = " + JSON.stringify((() => { const q = site("forms.json"); delete q._note; return q; })()) + ";",
  // Photos of what each drug looks like: records from data/site/photos.json, sizes from the web copies made by scripts/build_photos.py
  "const PHOTOS = " + JSON.stringify((() => { const man = path.join(__dirname, "photos", "manifest.json"); const sizes = fs.existsSync(man) ? JSON.parse(fs.readFileSync(man, "utf8")) : {};
    const out = site("photos.json").photos.filter(p => sizes[p.id] && !p.hold).map(p => ({ id: p.id, drug: p.drug, form: p.form, detail: p.detail, alt: p.alt, header: p.header, medicine_example: p.medicine_example, credit: p.credit, changes: p.changes, m: sizes[p.id].m.slice(0, 2), t: sizes[p.id].t.slice(0, 2) }));
    const left = site("photos.json").photos.filter(p => !sizes[p.id]).map(p => p.id); if (left.length) console.error("WARNING: photos without web copies (run scripts/build_photos.py): " + left.join(", "));
    return out; })()) + ";"
].join("\n");
/* (2.34, decision 59; the senior author, 1 December 2026, 22:24: "instant accurate and complete responses: how ... we waste our ai tokens and fail and give no
   answers") The checked answers the site's server may write a short answer from at once (site/worker/_worker.js, anChecked): every answer shown with its plain
   lines (simpleShown: the same answers Insight indexes), each with its question in people's words, its short answer, its But line and its How-we-know points,
   every point with the papers or official pages it rests on (only sources with an address: a DOI, a PubMed number or an official page). dist/data/checked.json.
   The names that lead to a drug's answers: its page's own name and the names the site reads as that drug (data/site/aliases.json), less those that name another
   compound or no drug at all: a question on MDA is never answered from MDMA's checked answers. "node site/build.js --checked DIR" writes only this file (the
   exam on GitHub's machines: scripts/auto/instant_trial.mjs). */
function checkedData() {
  const NOT_SAME = new Set(["mda", "4-aco-dmt", "1p-lsd", "3-meo-pcp", "2-fdck", "7-oh", "xylazine", "nitazenes", "esketamine", "microdosing", "pills", "tabs", "brown", "lean", "oat", "opioid agonist treatment", "balloons", "cough syrup", "solvents", "glue", "toluene", "butane", "eutylone", "1,4-butanediol", "drink"]);
  const ali = site("aliases.json"), byId = Object.fromEntries(shownClaims.map(c => [c.id, c])), refOf = Object.fromEntries(refs.map(r => [r.id, r]));
  const asked = {}; { const qs = site("questions.json"); delete qs._note; for (const groups of Object.values(qs)) for (const g of groups || []) for (const [id, q] of g.items || []) if (!asked[id]) asked[id] = q; }   // (an answer's question as its page asks it, where its plain lines carry none)
  const lab = r => { const a = (r.author || [])[0] || {}; return String(a.family || a.short || a.literal || "Source").slice(0, 40); };
  const yearOf = r => { const y = +((((r.issued || {})["date-parts"] || [[]])[0] || [])[0]); return Number.isInteger(y) && y > 1800 ? y : 0; };
  const urlOf = r => (r.DOI ? "https://doi.org/" + r.DOI : r.PMID ? "https://pubmed.ncbi.nlm.nih.gov/" + r.PMID + "/" : /^https:\/\/[^\s"'<>]+$/.test(String(r.URL || "")) ? String(r.URL) : "");
  const usable = k => !!(refOf[k] && urlOf(refOf[k]));
  const out = { _note: "The checked answers the site's server may write a short answer from at once (site/build.js, checkedData; site/worker/_worker.js, anChecked). by: each drug's answers: [id, question, short answer, But, How-we-know points [text, sources], every source]; refs: [first author, year, title, address]; names: the names that lead to a drug's answers; v: a fingerprint of the answers (the server's kept answers change with it).", v: "", names: {}, refs: {}, by: {} };
  for (const [id, sp] of Object.entries((simpleShown || {}).claims || {})) {
    const c = byId[id], q = (sp && sp.q) || asked[id]; if (!c || !sp || !q || !sp.short) continue;
    const how = (sp.how || []).map((t, i) => [String(t), (((sp.how_src || [])[i]) || []).filter(usable)]);
    // every source the answer rests on: its points' own, or, where its points name none, the claim's evidence
    const all = [...new Set(how.some(h => h[1].length) ? how.flatMap(h => h[1]) : c.evidence.map(e => e.reference).filter(usable))];
    if (!all.length) continue;
    for (const k of all) if (!out.refs[k]) out.refs[k] = [lab(refOf[k]), yearOf(refOf[k]), String(refOf[k].title || "").replace(/\s+/g, " ").slice(0, 200), urlOf(refOf[k])];
    (out.by[c.substance] = out.by[c.substance] || []).push([id, String(q), String(sp.short), String(sp.but || ""), how, all]);
  }
  for (const slug of Object.keys(out.by).sort()) for (const n of [slug, slug.replace(/-/g, " ")].concat((ali[slug] || []).map(x => String(x).toLowerCase().trim())))
    if (n.length >= 3 && !NOT_SAME.has(n) && !out.names[n]) out.names[n] = slug;
  out.v = require("crypto").createHash("sha1").update(JSON.stringify([out.by, out.refs, out.names])).digest("hex").slice(0, 12);
  return out;
}
if (process.argv[2] === "--checked") {
  const dir = path.resolve(process.argv[3] || path.join(__dirname, "dist", "data")), d = checkedData(); fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, "checked.json"), JSON.stringify(d));
  console.log("checked.json: " + Object.values(d.by).reduce((n, l) => n + l.length, 0) + " checked answers of " + Object.keys(d.by).length + " drugs, " + Object.keys(d.refs).length + " sources, in " + dir);
  process.exit(0);
}
const VERSION = site("version.json");
// (site 2.6) the build's own stamp: the site now publishes itself, so the version number no longer tells one publishing from the
// next; the page asks its kept questions again once per stamp, and a small file beside the page (data/build.json) lets an open
// page learn that a newer one exists
const SITE_BUILD = new Date().toISOString().slice(0, 16).replace(/[-:T]/g, "");
/* The machine lane (site 2.6; docs/AUTOMATION.md; scripts/auto/lane.py): answers the system wrote by itself from papers it found
   and read, published before a person has checked them, each with its label. Only "published" records are shown, never one
   the senior author has taken down (data/auto/held.json), and each is looked at once more here, by code: a record that lacks a
   part or a source, or holds an amount of a drug, advice or a quotation, is left out and named. PK_AUTO_FIXTURE: the folder of
   pretend answers that scripts/ux/auto_check.js builds with (site/build_public.py refuses to publish such a build). */
const AUTO_DIR = process.env.PK_AUTO_FIXTURE ? path.resolve(process.env.PK_AUTO_FIXTURE) : path.join(ROOT, "data", "auto", "answers");
// what of the lane the site may show and say (data/auto/lane/policy.json). loop: true only once the half-hourly run is on and has
// been seen to answer questions visitors sent; until then the page does not promise it (PK_AUTO_LOOP=1: the checks' build)
const AUTO_POLICY = (() => { const f = path.join(ROOT, "data", "auto", "lane", "policy.json"); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : {}; })();
const AUTO_LOOP = process.env.PK_AUTO_LOOP ? process.env.PK_AUTO_LOOP === "1" : AUTO_POLICY.loop === true;
// amounts: answers about amounts are shown only once the editor has read the first real ones the lane wrote (the checks' build shows its pretend ones)
const AUTO_AMOUNTS = process.env.PK_AUTO_FIXTURE ? true : AUTO_POLICY.amounts === true;
const startedPages = {};   // (2.8) {slug: name} of the pages the system started that have an answer to show
// (2.15.2) what our system has done so far with each listed question, in one word, for the reader's own list of sent questions: "new"
// (not tried yet), "trying" (2.21, lane 19: a try gave no answer, or one that a reader could not yet read, and the system is trying again by itself today),
// "tried" (no answer has passed the checks; since 2.34 it is tried again only where something changed: new sources, other models, people asking again), "nosource" (nothing that can be read is published on it),
// "editor" (written; one of the few kinds an editor reads before it shows: an amount, suicide, what to do in an emergency, an answer that differs from a checked one)
const AUTO_STATE = (() => {
  const out = {}; let st = {}, held = {};
  try { st = JSON.parse(fs.readFileSync(path.join(ROOT, "data/auto/lane/state.json"), "utf8")).items || {}; } catch (e) { st = {}; }
  try { held = JSON.parse(fs.readFileSync(path.join(ROOT, "data/auto/held.json"), "utf8")); } catch (e) { held = {}; }
  const listed = [], todayUTC = new Date().toISOString().slice(0, 10), newestLane = +((fs.readFileSync(path.join(ROOT, "scripts", "auto", "lane.py"), "utf8").match(/^LANE = (\d+)/m) || [])[1]) || Math.max(1, ...Object.values(st).map(s => +(s && s.lane) || 1));   // the lane as it is now (scripts/auto/lane.py, LANE)
  // how many sources the finders hold for a question (the papers that can be read, the official pages)
  const sources = id => { let n = 0; for (const [f, k] of [["data/auto/papers/" + id + ".json", "can_read"], ["data/auto/official/found/" + id + ".json", "pages"]]) { try { n += (JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8"))[k] || []).length; } catch (e) { /* not searched yet */ } } return n; };
  for (const f of ["data/site/wanted.json", "data/auto/wanted-auto.json"]) { try { listed.push(...(JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8")).items || [])); } catch (e) { /* no such list yet */ } }
  // (2.25.2; his words of 19 November 2026, 20:22: "still the same ... problem": his question had been tried three times that day and would not be tried again
  // before the next, while the page said "Writing again") the word says what the lane WILL do, by the lane's own numbers (scripts/auto/lane.py, turn_of):
  // "trying" only where it writes again today, "rereading" where sources could not be read in time and are read again today, "nofind" where the sources
  // found so far say nothing on the question (looked at again as new ones come out, and on another day)
  const laneSrc = (() => { try { return fs.readFileSync(path.join(ROOT, "scripts", "auto", "lane.py"), "utf8"); } catch (e) { return ""; } })();
  const caps = (laneSrc.match(/^SOFT_FETCH_A_DAY, SOFT_FETCH_TRIES = (\d+), (\d+)/m) || [0, 3, 6]).slice(1).map(Number).concat((laneSrc.match(/^SOFT_A_DAY, HARD_A_DAY, HARD_SENT_A_DAY = (\d+), (\d+), (\d+)/m) || [0, 6, 2, 3]).slice(1).map(Number));
  const [FETCH_A_DAY, FETCH_TRIES, SOFT_DAY, HARD_DAY, HARD_SENT_DAY] = caps;
  for (const w of listed) { if (!w || !/^w_[a-z0-9_]{1,40}$/.test(String(w.id))) continue; const s = st[w.id];
    const nothing = s && s.status === "none" && !s.soft && /no source that can be read/.test(String(s.why || "")) && !sources(w.id);   // (not where a source or a search could not be fetched: "soft": that is tried again, and the page must not say that nothing is published)
    const n = s && s.last === todayUTC ? (+s.n || 1) : 0, fetch = s && s.soft === "a source could not be fetched";
    const soft = s && s.soft && !(fetch && (+s.tries || 1) > FETCH_TRIES) && n < (fetch ? FETCH_A_DAY : SOFT_DAY);     // a fault of the moment, tried again today
    const noFind = s && /no source that can be read gave a finding|not enough sources/.test(String(s.why || ""));
    const hard = s && n > 0 && !noFind && n < (w.from === "a question visitors sent" ? HARD_SENT_DAY : HARD_DAY);      // an answer that did not pass: once or twice more today, by another team
    const person = s && s.status === "waiting" && (s.for === "editor" || (s.for !== "again" && /waiting for a person|held until|disagrees with a checked claim/.test(String(s.why || ""))));   // (an older lane wrote no "for": its reason says it)
    out[w.id] = !s ? "new" : s.status === "published" ? "" : s.status === "waiting" ? (person ? "editor" : "trying") : nothing ? "nosource"
      : s.status !== "none" ? "new" : (+s.lane || 1) < newestLane ? "trying" : soft ? (fetch ? "rereading" : "trying") : noFind ? "nofind" : hard ? "trying" : "tried";
    if (!out[w.id]) delete out[w.id]; }
  return out;
})();
/* (2.34.2) Words that say nothing of their own in a sentence of an answer, and two helpers of the machine lane's answers (AUTO_SHOWN, below).
   sayOnce: a later sentence of a short answer whose other words all stood in the sentences before it says it again, and is not shown (the senior author,
   2 December 2026, 13:48, of "Yes. People who use ketamine may experience visual and auditory hallucinations. Ketamine can cause side effects including
   hallucinations."). Words of how many, how often, of no and not, and every number, always count: "Hallucinations are common" is news after "It can cause them".
   quoteOf: a source's own words, 15 at most and in one piece, from the longer passage an answer's sentence rests on: the 15 that hold most of that sentence's words. */
const SAY_EMPTY = new Set(("the a an and or of to in on for with from that this these those than then also can could may might will would should does did do has have had into over under about after before between during among per such any each other their there which who whom whose what when where how are was were been being is be its it it's they them yes person people use uses used using cause causes caused causing side effects effect including include includes included experience experiences experienced lead leads led result results known reported report reports like").split(" "));
function sayOnce(text) {
  const t = String(text || ""), sents = t.split(/(?<=[.!?])\s+(?=[A-Z0-9“"(])/); if (sents.length < 2) return t;
  const ws = x => (String(x).toLowerCase().match(/[a-z0-9]+(?:['’-][a-z0-9]+)*/g) || []).filter(w => !SAY_EMPTY.has(w)).map(w => w.replace(/(?:es|s)$/, ""));
  const seen = new Set(), keep = [];
  for (const sn of sents) { const mine = ws(sn); if (keep.length && mine.length && mine.every(w => seen.has(w))) continue; mine.forEach(w => seen.add(w)); keep.push(sn); }
  return keep.join(" ");
}
function quoteOf(said, long) {
  const ws = String(long || "").replace(/\s+/g, " ").trim().split(" ").filter(Boolean); if (!ws.length) return "";
  if (ws.length <= 15) return ws.join(" ");
  const want = new Set((String(said || "").toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => w.length > 3 && !SAY_EMPTY.has(w)));
  // the window that holds most of the sentence's words; of two that hold as many, the one that begins a sentence of the source, then the one with fewer words before its first match
  let best = -1, at = 0;
  const hit = w => want.has(w.toLowerCase().replace(/[^a-z0-9]/g, "")), lead = i => { let k = 0; while (k < 15 && i + k < ws.length && !hit(ws[i + k])) k++; return k; };
  const score = i => ws.slice(i, i + 15).filter(hit).length * 100 + (i === 0 || /[.!?;:]$/.test(ws[i - 1]) ? 50 : 0) - lead(i);
  for (let i = 0; i + 15 <= ws.length; i++) { const n = score(i); if (n > best) { best = n; at = i; } }
  return (at > 0 ? "…" : "") + ws.slice(at, at + 15).join(" ") + (at + 15 < ws.length ? "…" : "");
}
if (process.argv[2] === "--selftest-say") {   // (2.34.2) node site/build.js --selftest-say
  const a = sayOnce("Yes. People who use ketamine may experience visual and auditory hallucinations. Ketamine can cause side effects including hallucinations.");
  const b = sayOnce("Ketamine can cause hallucinations. Hallucinations are common."), c = sayOnce("Ketamine can cause hallucinations. It does not cause them in everyone."), d = sayOnce("It can cause hallucinations. In 2 of 10 people.");
  const q = quoteOf("Ketamine alters sight and sound", "Ketamine is a dissociative anaesthetic used in medicine and it also alters how you experience sight and sound and can make you feel detached from your body");
  const ok = a === "Yes. People who use ketamine may experience visual and auditory hallucinations." && b.split(". ").length === 2 && c.split(". ").length === 2 && d.split(". ").length === 2 && /alters how you experience sight and sound/.test(q) && q.split(" ").length <= 16;
  console.log(ok ? "say once: ok" : "say once: FAILED " + JSON.stringify([a, b, c, d, q])); process.exit(ok ? 0 : 1);
}
const AUTO_SHOWN = (() => {
  // (2.21) a hold is of the version the editor read ("lane"): an answer written again by a newer lane is judged afresh by the gates and is not held by that entry
  const heldFile = path.join(ROOT, "data", "auto", "held.json"), heldOf = new Map((fs.existsSync(heldFile) ? (JSON.parse(fs.readFileSync(heldFile, "utf8")).held || []) : []).map(x => [x && x.id || x, x]));
  // (2.21.1) "run": the hold is of the one version that run wrote (made.run): an answer of the SAME lane written again with what the editor found is judged afresh and shown
  const held = { has: (id, lane, run) => { const h = heldOf.get(id); if (!h) return false; if (typeof h === "object" && h.run != null) return String(run || "") === String(h.run); return typeof h !== "object" || h.lane == null || (+lane || 1) <= +h.lane; } };
  const drugSlugs = new Set(site("substances.json").map(s => s.slug)), out = [], left = [];
  // an answer written by an older lane than data/auto/lane/policy.json allows is not shown (the lane writes it again)
  const minLane = +AUTO_POLICY.show_from_lane || 1; let older = 0, held_amounts = 0;
  const bad = /\b\d+(?:[.,]\d+)?\s?(?:mg|milligrams?|µg|ug|mcg|micrograms?|g|grams?|ml|pills?|tablets?|tabs?|capsules?|lines?|hits?|drops?)\b|\byou\s+(?:should|must|need to)\b|["“”]|\bre-?dos\w*/i;
  // (site 2.7, lane 3) an answer about amounts (docs/AUTOMATION.md, decision 11): its three lines are the code's own (data/auto/lane/lines.json),
  // and each amount stands in its source's own words, 15 at most, found in the longer quote the record keeps
  const LINES = (() => { const f = path.join(ROOT, "data", "auto", "lane", "lines.json"); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : null; })();
  // (2.8) the pages the system may start, by name, and the general pages an answer can belong to (the page's own keys for them)
  const readJson = (...p) => { const f = path.join(ROOT, ...p); try { return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : null; } catch (e) { return null; } };
  const START_PAGES = new Set([].concat(((readJson("data", "auto", "filing.json") || {}).pages) || [], Object.keys(((readJson("data", "auto", "pages.json") || {}).pages) || {})));
  const GEN_HOMES = { facts: "general", numbers: "numbers", checking: "drug-checking", law: "law", interactions: "interactions" };
  const pageSlug = n => String(n).toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);
  // (2.7.2) a count of drinks or units may be written as a word ("two drinks or less in a day"): the same pattern as scripts/auto/lane.py (AMT)
  const NUM = "(?:\\d+(?:[.,]\\d+)?|(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|twenty-one)(?=(?:\\s*(?:to|-|or)\\s*[\\w-]+)?\\s+(?:or\\s+(?:more|less|fewer)\\s+)?(?:standard\\s+)?(?:drinks?|units?)\\b))";
  const AMT = new RegExp("(?<![\\w.,\\/])" + NUM + "(?:\\s*(?:to|-|or)\\s*" + NUM + ")?(?:\\s+or\\s+(?:more|less|fewer))?\\s?(?:mg|milligrams?|µg|μg|ug|mcg|micrograms?|g|grams?|ml|millilit(?:re|er)s?|units?|standard drinks?|drinks?)\\b", "i");
  const flat = t => String(t || "").normalize("NFKC").replace(/[‘’‚′`]/g, "'").replace(/[“”„″]/g, '"').replace(/[‐‑‒–—−]/g, "-").replace(/\s+/g, " ").trim();
  // (2.8.1) the lane's own rules for what an amount's shown words never hold, kept here too: the build is the last gate. An amount for each
  // kilogram of body weight, however written ("3 mg/kg", "3 mg per kilogram", "6 mg kg(-1)"), and a summary's flattened signs ("mg day(-1)", "</=300 mg")
  const perKg = /\d\s?(?:mg|milligrams?|µg|μg|ug|mcg|micrograms?|g|grams?|ml)\s*(?:\/\s*(?:kg\b|kilo)|[·.]?\s*kg\b|\s+(?:of\s+[\w-]+\s+)?(?:per|for\s+each|for\s+every|a|each)\s+(?:kg\b|kilo))/i, oddSigns = /\(-?\d\)|[<>]\s?\/?\s?=|\^\s?-?\d|=\s?\/?[<>]/;
  const timing = /\bre-?dos\w*|\bevery\s+\d+(?:\s*(?:to|-|or)\s*\d+)?\s+(?:minutes?|hours?)\b|\b\d+\s+(?:minutes?|hours?)\s+(?:before|after|apart|later)\b|\bsupplement\w*|\byou\s+(?:should|must|need to)\b/i;
  // (2.27) the editor's word on where an answer stands on its page: [page, topic] (data/auto/topics.json); kept only where it names the page the answer is on
  const TOPICS = ((readJson("data", "auto", "topics.json") || {}).topics) || {};
  // a case report, as scripts/auto/lane.py knows one (CASES)
  const CASES_RE = /\bcase (?:reports?|series)\b|\b(?:describes?|reports?|reported|presents?|presented) (?:a|an|one|two|three|four|five|[1-5]) (?:\w+ )?(?:cases?|patients?)\b/i;
  let plainN = 0, plainAll = 0, howAgain = 0;
  // the short name of an official body on the small link beside a sentence (data/auto/official/sources.json, chip)
  const CHIPS = Object.fromEntries((((readJson("data", "auto", "official", "sources.json") || {}).sources) || []).map(x => [x.id, x.chip || ""]));
  const chipOf = r => r.type === "webpage" ? (r.genre === "Drug label" ? CHIPS.fda : CHIPS[String(r.id).split("_")[0]]) || "" : "";
  for (const f of (fs.existsSync(AUTO_DIR) ? fs.readdirSync(AUTO_DIR) : []).filter(f => /^au_[a-z0-9_]+\.json$/.test(f)).sort()) {
    const a = JSON.parse(fs.readFileSync(path.join(AUTO_DIR, f), "utf8"));
    if (a.status !== "published" || held.has(a.id, a.lane, a.made && a.made.run)) continue;
    if ((+a.lane || 1) < minLane) { older++; continue; }
    if (a.kind === "amounts" && !AUTO_AMOUNTS) { held_amounts++; continue; }
    let hadHow = 0;   // (2.33) how many lines of How the record holds: an answer needs one, even where none of them is shown (below)
    // (29 November 2026; the senior author, of an answer that said the same clause twice: a line must teach something new) A line of How that repeats eight
    // words or more of the short answer in a row is not shown: the lane now drops such a line itself (scripts/auto/lane.py, rules: SAME_HOW), and this holds
    // the answers it wrote before. The But is not touched here: an answer whose But repeats its short answer is held for the lane to write again.
    { const bareW = t => String(t || "").toLowerCase().split(/\s+/).map(w => w.replace(/^[.,;:()\[\]%"'“”‘’]+|[.,;:()\[\]%"'“”‘’]+$/g, "")).filter(Boolean);
      const run = (x, y) => { const A = bareW(x), B = bareW(y); let best = 0, prev = new Array(B.length + 1).fill(0);
        for (let i = 1; i <= A.length; i++) { const cur = new Array(B.length + 1).fill(0); for (let j = 1; j <= B.length; j++) if (A[i - 1] === B[j - 1]) { cur[j] = prev[j - 1] + 1; if (cur[j] > best) best = cur[j]; } prev = cur; } return best; };
      // (each line is judged as it is SHOWN: with its source's name taken off by site/plain.js, as the reader sees it)
      const nm = (a.sources || []).map(x => ({ short: x.short, name: x.name })), pl = t => { const w = String(t || "").trim(); try { return PLAIN.plainText(w, nm, null) || w; } catch (e) { return w; } };
      const sh = pl(((a.parts || []).find(p => p.part === "short") || {}).text || "");
      // (and a line that rests on nothing but what kind of source it is, a D item: "A review of ... research examined its properties" taught nothing)
      // (2.33.2) and a line the lane marked as saying only what the short answer says (scripts/auto/lane.py, "hidden"): never shown
      const again = (a.parts || []).filter(p => /^how\d+$/.test(p.part) && (!!p.hidden || (sh && run(pl(p.text), sh) >= 8) || ((p.uses || []).length && p.uses.every(u => /^D[A-Z]$/.test(String(u))))));
      // (the same evening, after his "never be repeated again") the lane's own rules for what it writes now (scripts/auto/lane.py: JARGON, adds_nothing), applied to
      // what it wrote before: a line with a technical word not explained in brackets, or whose words are four fifths the short answer's or an earlier line's
      const JARGON = /\b(?:attenuat\w*|circuitry|subjective(?:ly)?|statistically\s+significant\w*|placebo-controlled|efficac\w*|anxiolytic\w*|anticonvuls\w*|lipophilic\w*|pharmacokinetic\w*|pharmacodynamic\w*|non-?competitive|agonis\w*|antagonis\w*|metabolites?|neurophysiolog\w*|sympathetic\s+activity|vasoconstrict\w*|hepatotox\w*|nephrotox\w*|cardiotox\w*|dopaminergic|serotonergic|noradrenergic|glutamatergic|gabaergic|mesolimbic|catecholamin\w*|reuptake|hyperactivation|autobiographical|micromolar|in\s+vitro|in\s+vivo|comorbid\w*|a?etiolog\w*|sequelae|incentive\s+motivation|hedonic|psychotomimetic|sympathomimetic|analgesic\w*)\b/gi;
      const jarg = t => { const x = String(t || ""); for (const m of x.matchAll(JARGON)) if (!x.slice(m.index + m[0].length, m.index + m[0].length + 40).includes("(")) return true; return false; };
      const STOPW = new Set("the and for with from that this these those than then also can could may might will would should does did has have had not nor but into over under about after before between during among per more most less least very such some any each other their there which who whom whose what when where how are was were been being its it's they them many much often".split(" "));
      // (2.32.3, decision 56) the words that only say who reported it ("a 2024 review found", "earlier work says") are no news: "Earlier work found harmine relaxes
      // blood vessels more than harmaline" said again what the short answer said (scripts/auto/lane.py, ADDS_FILLER, the same words)
      const FILLER = new Set("found find finds finding findings earlier later work works study studies review reviews research researchers says said say report reports reported reporting shows showed shown show suggests suggested suggest according paper papers authors author trial trials data evidence results result also newer older recent recently narrative systematic meta-analysis analysis people".split(" "));
      const cw = t => new Set(bareW(t).filter(w => ((w.length > 2 && !STOPW.has(w)) || /\d/.test(w)) && !FILLER.has(w) && !/^(?:19|20)\d\d$/.test(w)));
      const hows = (a.parts || []).filter(p => /^how\d+$/.test(p.part) && String(p.text || "").trim()), shownH = [];
      for (const p of hows) { if (again.includes(p)) continue;
        const t = pl(p.text), mine = cw(t), have = new Set([sh].concat(shownH.map(q => pl(q.text))).flatMap(x => [...cw(x)])), old = [...mine].filter(w => have.has(w)).length;
        const newNumber = [...mine].some(w => /\d/.test(w) && !have.has(w));   // (a number not said before is news)
        if (jarg(t) || (mine.size >= 2 && old >= 0.8 * mine.size && !newNumber)) again.push(p); else shownH.push(p); }
      // (2.33; the senior author, 1 December 2026, of the answer on harmine and harmaline, whose one line of How said again what its short answer said: "this and
      // future instant answers should be fixed") a line that says nothing new is not shown, even where it is the answer's only one: until 2.33 the last line was
      // always kept. The answer still needs one in its record (the check below), and its sources stand beside its short answer and in its list of sources
      hadHow = hows.length;
      if (again.length) { a.parts = a.parts.filter(p => !again.includes(p)); howAgain += again.length; } }
    const part = k => (a.parts || []).filter(p => p.part === k || (k === "how" && /^how\d+$/.test(p.part))).map(p => String(p.text || "").trim()).filter(Boolean);
    // a source's reference: a paper's Crossref record (it has a DOI), or an official page's own (a web page with its body's name and its https address)
    const short = part("short")[0], but = part("but")[0], how = part("how"), first = part("first")[0] || "", amounts = a.kind === "amounts";
    const refs = (a.sources || []).map(s => s.ref).filter(r => r && r.id && r.title && Array.isArray(r.author) && r.author.length && (r.DOI || (r.type === "webpage" && /^https:\/\/[^\s"<>]+$/.test(r.URL || "") && r.author[0].literal)));
    const mf = (a.made || {}).from, from = mf && typeof mf === "object" ? { papers: +mf.papers || 0, summaries: +mf.summaries || 0, official: +mf.official || 0 } : { papers: refs.length, summaries: 0, official: 0 };
    const rows = amounts ? (a.parts || []).filter(p => /^row\d+$/.test(p.part)).map(p => ({ who: String(p.who || "").trim(), what: String(p.what || "").trim(), quote: String(p.quote || "").trim(), ref: p.source, read: p.read === "summary" ? "summary" : p.read === "page" ? "page" : "full", on: ((p.rests_on || [])[0] || {}).quote || "" })) : [];
    // (2.7.2) every amount an official body's guidance (a web page that is not a medicine's label): the answer may carry the But written for that
    const guidance = rows.length > 0 && !!(LINES && LINES.amounts_but_guidance) && rows.every(r => { const x = refs.find(y => y.id === r.ref); return !!x && x.type === "webpage" && x.genre !== "Drug label"; });
    const classLine = LINES ? ((Object.values(LINES.first).find(v => v.drugs.some(d => (a.drugs || []).includes(d))) || {}).text || "") : "";
    let why = !/^au_[a-z0-9_]+$/.test(a.id || "") || a.id + ".json" !== f ? "its name" : !a.question || !short || !but ? "a part is missing" : !refs.length || refs.length !== (a.sources || []).length ? "a source without its reference"
      : from.papers + from.summaries + from.official !== refs.length ? "its count of sources" : "";
    if (!why && !amounts) why = !hadHow ? "a part is missing" : first ? "a line only an answer about amounts may carry" : [short, but].concat(how).some(t => bad.test(t)) ? "an amount, advice or a quotation in its text" : (a.parts || []).some(p => !(p.rests_on || []).length) ? "a sentence that rests on nothing" : "";
    if (!why && amounts) why = !LINES ? "the lines the code writes are missing" : short !== LINES.amounts || !(but === LINES.amounts_but || (guidance && but === LINES.amounts_but_guidance)) || first !== classLine ? "a line that is not the code's own" : !rows.length ? "no amount"
      : rows.some(r => !r.who || !r.what || !r.quote || r.quote.split(/\s+/).length > 15 || !AMT.test(r.quote) || !flat(r.on).includes(flat(r.quote)) || !refs.some(x => x.id === r.ref) || /["“”]/.test(r.who + r.what + r.quote) || AMT.test(r.who + " " + r.what) || timing.test(r.who + " " + r.what + " " + r.quote)) ? "an amount that is not in its source's own words, or too long, or with a time between uses"
      : rows.some(r => perKg.test(r.quote) || oddSigns.test(r.quote)) ? "an amount for each kilogram of body weight, or a notation that is not plain words" : "";
    if (why) { left.push(a.id + " (" + why + ")"); continue; }
    // (2.7.1) under a How-do-we-know line: its source's own words, 15 at most, so that a reader can compare. Shown only when they stand in
    // the longer quote the record keeps for that line and hold nothing the site never shows; otherwise the line stands without them
    const howq = amounts ? [] : (a.parts || []).filter(p => /^how\d+$/.test(p.part) && String(p.text || "").trim()).map(p => { const q = String(p.quote || "").trim();
      return q && q.split(/\s+/).length <= 15 && !/["“”]/.test(q) && !bad.test(q) && !timing.test(q) && (p.rests_on || []).some(r => flat(r.quote).includes(flat(q))) && refs.some(x => x.id === p.quote_ref) ? { q, ref: p.quote_ref } : null; });
    /* (2.29, 29 November 2026; the senior author: "nobody cares to read 'FRANK says...' we just want the source and the facts immediately like the rest of the
       website") The plain form: each sentence without its source named in it (site/plain.js: fixed rules, never a model; what stays is the checked sentence's
       own words, with who was studied and the year of what is known so far put in front from the words taken off), and beside it the sources it rests on, as
       links (src: for the short answer, the But and each line; [which reference, marks]: s = only its summary was read, c = a case report, h = the source
       reports this from an earlier work). The last gate holds for the plain form too: where it would not pass, the sentence stands as written. */
    let src = null, pShort = short, pBut = but, pHow = how, srcq = null;
    if (!amounts) {
      const names = (a.sources || []).map(s => ({ short: s.short, name: s.name })), srcOf = id => (a.sources || []).find(s => s.ref && s.ref.id === id);
      const hand = new Map(); (a.sources || []).forEach(s => (s.findings || []).concat(s.limits || []).forEach(f => { if (f && f.id) hand.set(f.id, f.second_hand); }));
      const isCase = s => s.kind === "case" || (s.kind === "other" && s.read !== "page" && CASES_RE.test([s.title, (s.design || {}).text, (s.design || {}).quote].join(" ")));
      const idsOf = p => [...new Set((p.rests_on || []).map(r => r.ref))];
      const one = p => { const ids = idsOf(p), x = ids.length === 1 ? srcOf(ids[0]) : null; return x ? { kind: isCase(x) ? "case" : x.kind, year: x.read === "page" ? null : x.year } : null; };
      const plain = p => { const was = String(p.text || "").trim(), t = PLAIN.plainText(was, names, one(p)); plainAll++; if (t === was) return was; if (bad.test(t) || timing.test(t)) return was; plainN++; return t; };
      const chips = p => /^This rests on \d/.test(String(p.text || "")) ? [] : idsOf(p).map(id => { const x = srcOf(id), i = refs.findIndex(r => r.id === id); if (!x || i < 0) return null;
        const cited = (p.rests_on || []).some(r => { const h = hand.get(r.label); return r.ref === id && !!h && !(typeof h === "string" && /^\(the paper's methods/.test(h)); });
        return [i, (x.read === "summary" ? "s" : "") + (isCase(x) ? "c" : "") + (cited ? "h" : "")]; }).filter(Boolean);
      const P = k => (a.parts || []).filter(p => (p.part === k || (k === "how" && /^how\d+$/.test(p.part))) && String(p.text || "").trim());
      pShort = plain(P("short")[0]); pBut = plain(P("but")[0]); pHow = P("how").map(plain);
      src = { s: chips(P("short")[0]), b: chips(P("but")[0]), h: P("how").map(chips) };
      // (2.34.2; the senior author, 2 December 2026, 13:48, of "Yes. People who use ketamine may experience visual and auditory hallucinations. Ketamine can
      // cause side effects including hallucinations.") a later sentence of the short answer that holds no word the sentences before it lack, but for words that
      // say nothing ("cause", "side effects", "including"), is not shown: it says again what was said. Its sources stay beside the short answer.
      pShort = sayOnce(pShort);
      // (2.34.2; his words of 13:48: "either give exact quotes from all sources which would be better or don't give exact quotes at all if it's not all the
      // sources", of a quote under "The sources' own words" that said again the line above it and came from one source of four) each source's own words, once,
      // in the list of sources: 15 at most, from the passage the answer's sentence rests on (the record's rests_on quote), the 15 nearest that sentence; for every
      // source, or for none. They no longer stand as a block of their own under the answer.
      const parts4 = ["short", "but", "how"].flatMap(k => P(k).map(p => [p, k === "short" ? pShort : k === "but" ? pBut : pHow[P("how").indexOf(p)]]));
      srcq = refs.map(r => { for (const [p, said] of parts4) for (const ro of (p.rests_on || []).filter(x => x.ref === r.id)) { const q = quoteOf(said, ro.quote); if (q && !/["“”]/.test(q) && !bad.test(q) && !timing.test(q)) return q; } return null; });
      if (srcq.some(x => !x)) srcq = null;
    }
    const drugs = (a.drugs || []).filter(d => drugSlugs.has(d));
    // (2.8) where the answer belongs (scripts/auto/place.py wrote it into the record; no model had a say): a drug's page; a page the system
    // starts for a drug that has none (its name must be one the filing knows: data/auto/filing.json, data/auto/pages.json); or one of the
    // general pages. Nothing the system writes belongs on the emergency page: that page is the senior author's.
    const home = String((a.place || {}).home || "");
    if (home === "emergency") { left.push(a.id + " (the emergency page is not written by the system)"); continue; }
    let page = drugs[0] || "general";
    if (!drugs.length && /^new:/.test(home)) { const name = home.slice(4);
      if (!START_PAGES.has(name)) { left.push(a.id + " (a page to start that the filing does not know)"); continue; }
      page = "new:" + pageSlug(name); startedPages[pageSlug(name)] = name; }
    else if (!drugs.length && drugSlugs.has(home)) page = home;
    else if (!drugs.length && GEN_HOMES[home]) page = GEN_HOMES[home];
    const et = TOPICS[a.id], topic = et && et.page === page && typeof et.topic === "string" && /^[A-Za-z][A-Za-z0-9 ,'’()-]{1,58}$/.test(et.topic) && !amounts ? et.topic : "";
    if (et && !topic) console.error("WARNING: data/auto/topics.json: " + a.id + " names " + et.page + " / " + et.topic + ", but the answer is on " + page + (amounts ? " (and is about amounts)" : ""));
    out.push(Object.assign({ id: a.id, q: a.question, ways: a.ways || [], short: pShort, but: pBut, how: amounts ? [] : pHow, howq, src, srcq, refs: refs.map(r => { const c = chipOf(r); return c ? Object.assign({}, r, { chip: c }) : r; }), from, made: (a.made || {}).on || "", complete: a.complete === true, wanted: (a.wanted || []).length, drugs, page, risk: typeof a.stakes === "string" && /^[a-z ,-]{3,40}$/.test(a.stakes) ? a.stakes : "",   // (2.21, lane 19) risk: the answer is about dying, overdose, mixing, pregnancy or children: the page puts the way to the emergency numbers under it
        reads: Object.fromEntries((a.sources || []).filter(x => x.ref && x.ref.id).map(x => [x.ref.id, x.read === "page" ? "p" : x.read === "summary" ? "s" : "f"])) },   // (2.33) how each source was read: for an answer put together from parts (AUTO_FACETS); not given to the page
      amounts ? { kind: "amounts", first, rows: rows.map(r => ({ who: r.who, what: r.what, quote: r.quote, ref: r.ref, read: r.read })) } : {}, topic ? { topic } : {}));
  }
  if (left.length) console.error("WARNING: machine-lane answers left out of the site: " + left.join("; "));
  if (older) console.log("machine lane: " + older + " answers written by an older lane are not shown (they will be written again)");
  if (held_amounts) console.log("machine lane: " + held_amounts + " answers about amounts are not shown yet (data/auto/lane/policy.json, amounts: the editor reads the first real ones first)");
  if (out.length) console.log("machine lane: " + out.length + " answers written by the system are shown, each with its label");
  if (plainAll) console.log("machine lane: " + plainN + " of " + plainAll + " of their sentences are shown without their source named in the text" + (howAgain ? "; " + howAgain + " line(s) of How not shown (they repeat the short answer, add nothing to it, rest only on what kind of source it is, or carry a technical word not explained)" : "") + " (site/plain.js); every line has its sources as links beside it");
  if (Object.keys(startedPages).length) console.log("machine lane: " + Object.keys(startedPages).length + " pages started by the system are shown: " + Object.values(startedPages).join("; "));
  return out;
})();
/* AUTO_FACETS (2.33, 1 December 2026; docs/AUTOMATION.md, decision 57). The senior author, 18:48, of the answer on harmine and harmaline: "people also want to
   first know how the drugs feel/what their effects are in such cases, what the drugs are and of course some info about their physiological effects ... it's like
   all these are sub-answers into a big answer". A broad question people sent (what a drug is, what it does, how two differ) is split by fixed rules into its
   parts (scripts/auto/facets.py): how it feels, what it is, what it does to the body, its risks. The lane answers each part as a question of its own, with every
   gate, and the build above passes each as it passes every answer. Here the parts that are shown are put together under the big question, always in that
   order, each under its heading, with every source once in one list (secs: [{f, h, short, but, how, src, howq}]). Nothing is written here. A part is never
   shown on its own; an answer people could already read for the big question gives way only once two parts (or all, where there are fewer) can stand in its
   place. The word for a big question with no part shown yet is its furthest part's (AUTO_STATE). */
const AUTO_FACETS = (() => {
  const rj = f => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8")); } catch (e) { return null; } };
  const listed = [].concat(((rj("data/site/wanted.json") || {}).items) || [], ((rj("data/auto/wanted-auto.json") || {}).items) || []).filter(w => w && /^w_[a-z0-9_]{1,40}$/.test(String(w.id)));
  const byId = Object.fromEntries(listed.map(w => [w.id, w])), ORDER = ["feel", "what", "body", "risk"], BIG = ["trying", "rereading", "new", "editor", "tried", "nofind", "nosource"];
  const HEAD = { feel: "How it feels", what: "What it is", body: "What it does to the body", risk: "Risks" }, HEAD_TWO = { feel: "How they feel different", what: "What they are", body: "How their effects on the body differ", risk: "How their risks differ" };
  const parts = new Set(), made = [], waits = [];
  for (const big of listed) {
    const ps = (Array.isArray(big.parts) ? big.parts : []).map(id => byId[id]).filter(x => x && x.of === big.id && ORDER.includes(x.facet)).sort((x, y) => ORDER.indexOf(x.facet) - ORDER.indexOf(y.facet));
    if (!ps.length) continue; ps.forEach(x => parts.add(x.id));
    const shown = ps.map(x => [x, AUTO_SHOWN.find(a => a.id === "au_" + x.id)]).filter(([, a]) => a && a.kind !== "amounts" && a.src);
    const own = AUTO_SHOWN.find(a => a.id === "au_" + big.id);
    if (!shown.length || (own && shown.length < Math.min(2, ps.length))) {
      if (shown.length) waits.push(big.id);
      if (!own) { const words = ps.map(x => AUTO_STATE[x.id]).filter(Boolean), w = BIG.find(k => words.includes(k)); if (w) AUTO_STATE[big.id] = w; }
      continue; }
    const refs = [], at = new Map(), reads = {};
    for (const [, a] of shown) a.refs.forEach(r => { if (!at.has(r.id)) { at.set(r.id, refs.length); refs.push(r); reads[r.id] = (a.reads || {})[r.id] || (r.type === "webpage" ? "p" : "f"); } });
    const re = (a, l) => (Array.isArray(l) ? l : []).map(e => [at.get((a.refs[e[0]] || {}).id), e[1]]).filter(e => Number.isInteger(e[0]));
    const secs = shown.map(([x, a]) => Object.assign({ f: x.facet, h: (x.split === "two" ? HEAD_TWO : HEAD)[x.facet], short: a.short, but: a.but, how: a.how, src: { s: re(a, a.src.s), b: re(a, a.src.b), h: (a.src.h || []).map(l => re(a, l)) } },
      (a.howq || []).some(Boolean) ? { howq: a.howq } : {}));
    const n = k => Object.values(reads).filter(x => x === k).length, home = own || shown[0][1];
    const qOf = new Map(); for (const [, a] of shown) (a.refs || []).forEach((r, i) => { if (Array.isArray(a.srcq) && a.srcq[i] && !qOf.has(r.id)) qOf.set(r.id, a.srcq[i]); });   // (2.34.2) each source's own words, from the part that has them
    const srcq = refs.every(r => qOf.has(r.id)) ? refs.map(r => qOf.get(r.id)) : null;
    const whole = { id: "au_" + big.id, q: String(big.q), ways: [...new Set((big.ways || []).concat(shown.map(([x]) => x.q)))], short: secs[0].short, but: secs[0].but, how: [], howq: [], src: { s: secs[0].src.s, b: secs[0].src.b, h: [] },
      refs, from: { papers: n("f"), summaries: n("s"), official: n("p") }, made: shown.map(([, a]) => a.made).sort().pop() || "", complete: shown.length === ps.length && shown.every(([, a]) => a.complete),
      wanted: shown.reduce((x, [, a]) => x + (a.wanted || 0), 0), drugs: [...new Set(shown.flatMap(([, a]) => a.drugs))], page: home.page, risk: ((shown.find(([, a]) => a.risk) || [])[1] || {}).risk || "", secs, srcq };
    if (own && own.topic) whole.topic = own.topic;
    for (let i = AUTO_SHOWN.length - 1; i >= 0; i--) if (AUTO_SHOWN[i] === own || shown.some(([, a]) => a === AUTO_SHOWN[i])) AUTO_SHOWN.splice(i, 1);
    AUTO_SHOWN.push(whole); delete AUTO_STATE[big.id]; made.push(big.id + " (" + secs.map(x => x.f).join(", ") + ")");
  }
  for (let i = AUTO_SHOWN.length - 1; i >= 0; i--) if (parts.has(AUTO_SHOWN[i].id.replace(/^au_/, ""))) AUTO_SHOWN.splice(i, 1);   // (a part is never shown on its own)
  if (made.length) console.log("machine lane: " + made.length + " big questions put together from their parts, how it feels first: " + made.join("; "));
  if (waits.length) console.log("machine lane: " + waits.length + " big questions keep the answer people could read until two of their parts can stand in its place: " + waits.join(", "));
  return { parts, heads: { one: HEAD, two: HEAD_TWO } };
})();
// (2.12; the senior author, 17 November 2026, of kanna and Mitragyna javanica: "our ai has to create this pages in a perfect coherent
// format to the rest of the website (and find pictures for them ... if the pictures have not been verified and the ai is uncertain
// then we could have a small disclaimer") A page the system should start is shown as soon as people have asked about it, before
// there is an answer to show: its name, what the open list of species says it is, its pictures and what was asked.
// AUTO_SHELL: {slug: {name, science: [{name, kind, gbif}], asked: [{id, q, answer}]}}. The class a page is filed under is not
// shown (data/auto/filing.json: a filing says where an answer is listed; it is not a checked claim). science: the species that
// GBIF matched exactly for the page (scripts/auto/pictures.py) or for a name the system learned (scripts/auto/names_open.py).
// AUTO_PICS: the pictures the system found and fetched (data/auto/pictures.json, site/photos-auto): only CC0 and CC BY, each with
// its maker, licence and record; none was checked by a person, and the page says so. A picture is shown only once the editor has
// looked at it ("looked_by_editor") against the site's rules for photos (docs/WRITING-RULES.md, "Photos": never people or hands,
// the thing itself, nothing else that takes the eye); one the editor holds ("hold") is not shown. No program can judge that yet.
// AUTO_NAMES: the names that lead to such a page ({name: slug}): the page's own, the filing's, the learned ones, the species'.
// AUTO_FORMS (2.23.1, decision 35): for a form of a checked drug page that has no photo of its own, the first picture the system found
// for it (data/auto/pictures.json, "forms"; Wikimedia Commons) that the editor looked at, under the same rules; a checked photo always wins.
const AUTO_SHELL = {}, AUTO_PICS = {}, AUTO_NAMES = {}, AUTO_FORMS = {};
{ const rj = (...p) => { const f = path.join(ROOT, ...p); try { return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : null; } catch (e) { return null; } };
  const pageSlug = n => String(n).toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);
  const web = u => (/^https:\/\/[^\s"'<>]+$/.test(String(u || "")) ? String(u) : ""), kindOf = k => (k === "fungus" ? "fungus" : "plant");
  const wq = {}; [rj("data", "site", "wanted.json"), rj("data", "auto", "wanted-auto.json")].forEach(d => ((d || {}).items || []).forEach(w => { wq[w.id] = w.q; }));
  const shown = new Set(AUTO_SHOWN.map(a => a.id)), picDir = path.join(__dirname, "photos-auto"), pics = {}, science = {};
  // a picture a page may show: its web copies made, looked at by the editor (or, since decision 51 and only once its exam was passed, by two models that can see: scripts/auto/see.py, "looked_by_model"), not held, public domain, CC0, CC BY or (where nothing more open exists:
  // scripts/auto/pictures.py, RULE; his word of 19 November, 17:44) CC BY-SA, a maker named for CC BY and CC BY-SA
  const okPic = p => !!p && !!p.file && /^[a-z0-9-]+$/.test(p.file) && !!p.sizes && !p.hold && /^\d{4}-\d{2}-\d{2}$/.test(p.looked_by_editor || p.looked_by_model || "") && /^(?:CC0 1\.0|CC BY(?:-SA)? (?:[1-4]\.0|2\.5)(?: [A-Z]{2})?|Public domain)$/.test(p.licence || "") &&
    (!/^CC BY/.test(p.licence) || !!p.maker) && fs.existsSync(path.join(picDir, p.file + "-m.webp")) && fs.existsSync(path.join(picDir, p.file + "-t.webp"));
  const picOf = (p, more) => Object.assign({ file: p.file, m: p.sizes.m.slice(0, 2), t: p.sizes.t.slice(0, 2), maker: String(p.maker || ""), licence: p.licence,
    licence_url: web(String(p.licence_url || "").replace(/^http:\/\//, "https://")), page: web(p.page) || web(p.record), src: p.source === "commons" ? "commons" : "gbif" }, more);
  const picDoc = rj("data", "auto", "pictures.json") || {};
  for (const [slug, e] of Object.entries(picDoc.pages || {})) {
    const list = [];
    for (const s of Object.values((e || {}).species || {})) {
      if (!s || !s.name) continue;
      if (s.gbif) (science[slug] = science[slug] || []).push({ name: String(s.name), kind: kindOf(s.kind), gbif: +s.gbif });
      // (a picture from a Commons category that is not a species is "an example" of what the category names: "Piracetam" on the page of nootropics)
      for (const p of s.pictures || []) if (okPic(p)) list.push(picOf(p, { species: String(s.name || e.name || slug), kind: s.kind === "thing" ? "thing" : kindOf(s.kind), country: String(p.country || "") }));
    }
    if (list.length) pics[slug] = list; }
  { const forms = site("forms.json"), have = new Set(site("photos.json").photos.filter(p => !p.hold).map(p => p.id));
    for (const e of Object.values(picDoc.forms || {})) {
      const f = e && Array.isArray(forms[e.drug]) ? forms[e.drug].find(x => x && x.id === e.form) : null;
      if (!f || (f.photos || []).some(id => have.has(id))) continue;
      const p = (e.pictures || []).find(okPic); if (p) (AUTO_FORMS[e.drug] = AUTO_FORMS[e.drug] || {})[e.form] = picOf(p, {}); }
    const nf = Object.values(AUTO_FORMS).reduce((n, x) => n + Object.keys(x).length, 0); if (nf) console.log("forms with a picture the system found (looked at by the editor): " + nf); }
  const learned = ((rj("data", "auto", "names", "learned.json") || {}).names) || {};
  for (const e of Object.values(learned)) { const slug = e && e.drug === true && e.source === "gbif" && /^\d+$/.test(String(e.id || "")) && (e.kind === "plant" || e.kind === "fungus") ? pageSlug(e.name) : "";
    if (slug && !science[slug]) science[slug] = [{ name: String(e.name), kind: e.kind, gbif: +e.id }]; }
  for (const [name, v] of Object.entries(((rj("data", "auto", "pages.json") || {}).pages) || {})) {
    const slug = pageSlug(name), asked = ((v || {}).listed || []).filter(id => wq[id] && !AUTO_FACETS.parts.has(id)).map(id => ({ id, q: wq[id], answer: shown.has("au_" + id) ? "au_" + id : null }));   // (2.33) a part of a big question is asked with it
    if (!asked.length && !startedPages[slug]) continue;                    // a page is started because people ask
    AUTO_SHELL[slug] = { name, science: science[slug] || [], asked }; if (!startedPages[slug]) startedPages[slug] = name; if (pics[slug]) AUTO_PICS[slug] = pics[slug]; }
  const filing = rj("data", "auto", "filing.json") || {}, lead = (n, slug) => { const k = String(n).toLowerCase().replace(/\s+/g, " ").trim(); if (k.length >= 3 && slug && startedPages[slug] && !AUTO_NAMES[k]) AUTO_NAMES[k] = slug; };
  for (const [slug, name] of Object.entries(startedPages)) { if (!/[(),]/.test(name)) lead(name, slug); ((AUTO_SHELL[slug] || {}).science || []).forEach(s => lead(s.name, slug)); }
  for (const [n, v] of Object.entries(filing.names || {})) if (v && v.new) lead(n, pageSlug(v.new));
  for (const [k, e] of Object.entries(learned)) if (e && e.drug === true) lead(k, pageSlug(e.name || k));
  const fresh = Object.keys(AUTO_SHELL).filter(k => !AUTO_SHOWN.some(a => a.page === "new:" + k));
  if (fresh.length) console.log("machine lane: " + fresh.length + " pages people asked about are shown as started, with no answer yet (" + Object.keys(AUTO_PICS).length + " pages have pictures the system found): " + fresh.map(k => AUTO_SHELL[k].name).join("; "));
}
/* (2.22, 18 November 2026; the senior author: "the site should include all valid drug websites worldwide for every site ... to give instant answers when it
   does not have the answer ready".) OFFICIAL: for every drug of the site (and every page the system started), the pages of official bodies about it, from
   the list the machine lane reads for its own answers (data/auto/official/index.json: addresses and titles only, made by scripts/auto/official.py where a
   body's robots.txt allows it; sources.json names each body). The page shows them, as links, under a question it has no answer to (app.insight.js,
   insOfficialHtml). Nothing here is our text: a body's own page about the drug (main: 1; the page says "<body> on <drug>") or a page of the body whose
   address names the drug, under the body's own title for it.
   { made, src: {body: [its name, its country]}, by: {slug | "new:" + slug: [[body, address, title or "", main]]} }: a drug's own pages first, one a body
   (health services and agencies before information services, in the list's order), then up to thirty pages on a part of the subject. */
const OFFICIAL = (() => {
  const rj = (...p) => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, ...p), "utf8")); } catch (e) { return null; } };
  const idx = rj("data", "auto", "official", "index.json"), srcs = rj("data", "auto", "official", "sources.json"); if (!idx || !srcs) return null;
  const meta = {}; (srcs.sources || []).forEach((s, n) => { meta[s.id] = Object.assign({ n }, s); });
  const flat = s => String(s).toLowerCase().normalize("NFKD").replace(/\.(?:html?|aspx)$/, "").replace(/[^a-z0-9]+/g, " ").trim();
  const JUNK = /^(?:skip\b|cookie|here'?s how you know|search$|menu$|home$|visit the\b|section on\b)/i;   // what a page's navigation says, where the reader took it for the title
  const title = x => { const parts = String(x || "").split(" / ").map(s => s.replace(/[\u200b-\u200f\ufeff]/g, "").replace(/\s+/g, " ").trim()).filter(s => s && !JUNK.test(s)); let s = parts[0] || "";
    if (s.length > 90) s = s.slice(0, 88).replace(/\s+\S*$/, "") + "\u2026"; return s && s === s.toLowerCase() ? s.charAt(0).toUpperCase() + s.slice(1) : s; };
  const pages = [];
  for (const [id, v] of Object.entries(idx.sources || {})) { const m = meta[id]; if (!m || !v || !Array.isArray(v.pages)) continue;
    for (const pg of v.pages) { if (!pg || !/^https:\/\/[^\s"'<>]+$/.test(String(pg.u || ""))) continue; let seg = "", way = "";
      try { const parts = new URL(pg.u).pathname.replace(/\/+$/, "").split("/"); way = flat(decodeURIComponent(parts.join(" "))); seg = parts.pop() || ""; if (/^index\b/i.test(seg)) seg = parts.pop() || ""; seg = flat(decodeURIComponent(seg)); } catch (e) { seg = ""; }
      pages.push({ id, u: pg.u, seg, way, t: title(pg.t) }); } }
  // everyday words that are also street names name nothing in an address; a few names bodies use that the site's own lists do not hold
  const WEAK = new Set("drink pills crystal ice speed tabs brown lean glue toad robo balloons spice oat microdosing vaping pouches solvents butane acid coffee hash dabs edibles tina bufo salvia crack".split(" "));
  const MORE = { psilocybin: ["magic mushrooms"], "prescription-opioids": ["opioids", "opioid painkillers", "prescription opioids"], nicotine: ["smoking", "vaping", "e cigarettes"], "alkyl-nitrites-and-inhalants": ["poppers", "inhalants", "volatile substances"],
    "synthetic-cannabinoids": ["synthetic cannabis", "synthetic cannabinoids"], "nitrous-oxide": ["nitrous oxide"], "dmt-ayahuasca": ["dmt", "ayahuasca"], "salvia-divinorum": ["salvia divinorum"], cocaine: ["cocaine crack", "crack cocaine"] };
  const FILL = new Set("and or the of a drug drugs facts about information info".split(" "));
  const by = {}, used = new Set();
  const add = (key, names) => {
    names = [...new Set(names.map(flat).filter(n => n.length >= 3 && !WEAK.has(n)))]; if (!names.length) return;
    const isMain = seg => !!seg && (names.includes(seg) || names.some(a => names.some(b => a !== b && seg === a + b)) ||
      (names.some(n => seg === n || seg.startsWith(n + " ") || seg.endsWith(" " + n)) && seg.split(" ").every(w => FILL.has(w) || names.some(n => n.split(" ").includes(w)))));
    const has = s => names.some(n => (" " + s + " ").includes(" " + n + " "));
    const mains = {}, topics = [];
    for (const pg of pages) { if (isMain(pg.seg)) { if (!mains[pg.id] || pg.u.length < mains[pg.id].u.length) mains[pg.id] = pg; } else if (pg.t && has(pg.way)) topics.push(pg); }
    const order = (a, b) => (meta[a.id].tier || 9) - (meta[b.id].tier || 9) || meta[a.id].n - meta[b.id].n;
    const rows = Object.values(mains).sort(order).map(pg => [pg.id, pg.u, "", 1]).concat(topics.sort(order).slice(0, 30).map(pg => [pg.id, pg.u, pg.t, 0]));
    if (rows.length) { by[key] = rows; rows.forEach(r => used.add(r[0])); } };
  for (const s of site("substances.json")) add(s.slug, [s.slug.replace(/-/g, " ")].concat(String(s.name).split(/[()\/,;]| and /), site("aliases.json")[s.slug] || [], MORE[s.slug] || []));
  for (const [k, name] of Object.entries(startedPages)) add("new:" + k, [String(name).replace(/\s*\(.*\)$/, ""), k.replace(/-/g, " ")].concat(((AUTO_SHELL[k] || {}).science || []).map(x => x.name)));
  const src = {}; used.forEach(id => { const m = meta[id]; src[id] = [m.name || (m.site && !/^(?:Government of|GOV\.)/i.test(m.site) ? m.site : m.author), m.country === "international" ? "" : m.country || ""]; });
  const n = Object.keys(by).length; if (n) console.log("official pages: " + n + " drugs and started pages have pages of " + Object.keys(src).length + " official bodies to link to (" + Object.values(by).reduce((a, r) => a + r.length, 0) + " pages)");
  return n ? { made: idx.made || "", src, by } : null;
})();
// (2.34.4, decision 61) "node site/build.js --official FILE" writes only this list (addresses and titles) and stops: scripts/auto/warm.py asks the site's server
// to have each drug's official pages ready before a question comes
if (process.argv[2] === "--official") { fs.writeFileSync(process.argv[3], JSON.stringify(OFFICIAL || { by: {} })); process.exit(0); }
/* AUTO_QUICK (2.31, 29 November 2026; docs/AUTOMATION.md, decision 52): a short answer written AHEAD for a question on our list that has no answer shown.
   It is the answer of decision 50 (site/worker/_worker.js, answer: official pages and the summaries of reviews and trials; one model writes, code gates
   every sentence, a model of another family reads), made for OUR wording of the question on GitHub's machines (scripts/auto/instant_trial.mjs, "ahead";
   data/auto/quick/quick.json). Shown ONLY where the editor has read it ("read": a day) and not held it; only while the question is on the list and no answer of
   the lane is shown for it; only with sources the sources rule takes (an official body's page, or a paper by its DOI or PubMed number); and never where a
   sentence breaks what the site never says (amounts, advice, quotation marks, timing: the lane's own last gate). It stands under the question where the
   question is asked (Insight, the list's page, a started page), in the form of every such answer, with its own line and day. Not in data/claims, not a lane record. */
const AUTO_QUICK = {};
{ const rj = (...p) => { const f = path.join(ROOT, ...p); try { return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : null; } catch (e) { return null; } };
  const listed = new Set(); [rj("data", "site", "wanted.json"), rj("data", "auto", "wanted-auto.json")].forEach(d => ((d || {}).items || []).forEach(w => { if (w && w.id) listed.add(w.id); }));
  const shownIds = new Set(AUTO_SHOWN.map(a => a.id)), day = /^\d{4}-\d{2}-\d{2}$/, str = (x, n) => typeof x === "string" && x.length > 0 && x.length <= n;
  const never = /\b\d+(?:[.,]\d+)?\s?(?:mg|milligrams?|µg|ug|mcg|micrograms?|g|grams?|ml|pills?|tablets?|tabs?|capsules?|lines?|hits?|drops?)\b|\byou\s+(?:should|must|need to)\b|["“”]|\bre-?dos\w*|\bevery\s+\d+(?:\s*(?:to|-|or)\s*\d+)?\s+(?:minutes?|hours?)\b|\b\d+\s+(?:minutes?|hours?)\s+(?:before|after|apart|later)\b/i;
  let waits = 0, held = 0, left = 0;
  for (const [id, e] of Object.entries(((rj("data", "auto", "quick", "quick.json") || {}).made) || {})) {
    if (!e || typeof e !== "object" || !e.a) continue;
    if (e.hold) { held++; continue; } if (!day.test(e.read || "")) { waits++; continue; }
    if (!listed.has(id) || shownIds.has("au_" + id) || AUTO_FACETS.parts.has(id) || !day.test(e.on || "")) { left++; continue; }   // (2.33: a part of a big question is answered within it)
    const a = e.a, refs = Array.isArray(a.refs) ? a.refs : [], lines = Array.isArray(a.lines) ? a.lines : [];
    // (2.34, decision 59) a checked answer of ours as the source: only one the site shows now, with the papers (or official pages) under it by their addresses
    const okRef = r => r && (r.k === "page" ? str(r.chip, 40) && officialUrl(r.u) && /^https:\/\/[^\s"'<>]+$/.test(String(r.u)) : r.k === "checked" ? /^cl_[a-z0-9_]{1,60}$/.test(String(r.id || "")) && !!((simpleShown || {}).claims || {})[r.id] && str(r.q, 300) && Array.isArray(r.s) && r.s.length >= 1 && r.s.length <= 3 && r.s.every(x => x && str(x.a, 60) && /^https:\/\/[^\s"'<>]+$/.test(String(x.u || "")))
      : r.k === "paper" && str(r.t, 400) && (/^10\.\d{4,9}\/[^\s"<>]{1,200}$/.test(String(r.doi || "")) || /^\d{1,9}$/.test(String(r.pmid || ""))));
    const okLine = l => l && str(l.t, 400) && Number.isInteger(l.r) && l.r >= 0 && l.r < refs.length && !never.test(l.t) && (l.q === undefined || (typeof l.q === "string" && l.q.replace(/…$/, "").split(/\s+/).filter(Boolean).length <= 15));
    if (!lines.length || lines.length > 4 || !refs.length || refs.length > 6 || !refs.every(okRef) || !lines.every(okLine)) { left++; console.warn("a short answer written ahead is not shown (its shape, a source that is not official, or a word the site never says): " + id); continue; }
    AUTO_QUICK[id] = { on: e.on, a: { lines: lines.map(l => Object.assign({ t: l.t, r: l.r }, l.q ? { q: l.q } : {}, /^(?:feel|what|body|risk)$/.test(String(l.f || "")) ? { f: l.f } : {})), complete: a.complete === true, two: a.two === 1 || a.two === true ? 1 : undefined,
      refs: refs.map(r => (r.k === "page" ? { k: "page", chip: r.chip, u: r.u, t: String(r.t || "").slice(0, 200) } : r.k === "checked" ? { k: "checked", id: r.id, q: String(r.q).slice(0, 300), s: r.s.map(x => Object.assign({ a: String(x.a).slice(0, 60), u: String(x.u) }, Number.isInteger(x.y) ? { y: x.y } : {}, x.t ? { t: String(x.t).slice(0, 200) } : {})) } : Object.assign({ k: "paper", a: String(r.a || "").slice(0, 80), y: String(r.y || "").slice(0, 4), t: r.t }, r.doi ? { doi: r.doi } : {}, r.pmid ? { pmid: String(r.pmid) } : {}, /^(?:Review of studies|Review|Trial)$/.test(String(r.kind || "")) ? { kind: r.kind } : {}))) } }; }
  console.log("short answers written ahead: " + Object.keys(AUTO_QUICK).length + " shown (read by the editor); " + waits + " wait for the editor's reading; " + held + " held; " + left + " left out (answered since, off the list, or not in the form the site takes)");
}
/* QUICK_HELD (2.32, 1 December 2026; docs/AUTOMATION.md, decision 55): the answers written at once that the editor read and held (data/auto/instant/shown.json,
   "wrong", by scripts/editor/read_shown.py --wrong). Their fingerprints only (the key each was read under: an:<day>:<fingerprint>). The site's server reads
   them from data/quick-held.json and never gives such an answer again, kept or new; the page drops such an answer where a reader's device kept it under a
   question that waits (askedBox). The file is written even when no answer is held: a server that cannot read it writes nothing at once. */
const QUICK_HELD = [];
{ let d = null; try { d = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "auto", "instant", "shown.json"), "utf8")); } catch (e) { d = null; }
  for (const [k, v] of Object.entries((d && d.shown) || {})) { const m = /^an:\d{4}-\d{2}-\d{2}:([0-9a-f]{20})$/.exec(k); if (m && v && typeof v.wrong === "string" && v.wrong.trim()) QUICK_HELD.push(m[1]); }
  QUICK_HELD.sort(); console.log("answers written at once: " + Object.keys((d && d.shown) || {}).length + " kept for the editor's reading, " + QUICK_HELD.length + " held (never given again)"); }
const AUTO_OBJ = Object.fromEntries(AUTO_SHOWN.map(a => [a.id, Object.assign({ q: a.q, short: a.short, but: a.but, how: a.how, howq: a.howq.some(Boolean) ? a.howq : undefined, src: a.src || undefined, srcq: Array.isArray(a.srcq) && a.srcq.length === a.refs.length ? a.srcq : undefined, refs: a.refs, from: a.from, made: a.made, complete: a.complete, wanted: a.wanted, drugs: a.drugs, page: a.page }, a.risk ? { risk: a.risk } : {}, a.kind ? { kind: a.kind, first: a.first, rows: a.rows } : {}, a.topic ? { topic: a.topic } : {}, a.secs ? { secs: a.secs } : {})]));   // (2.33) secs: a big question's parts (AUTO_FACETS)
const data2 = data + "\nconst OFFICIAL = " + JSON.stringify(OFFICIAL) + ";\nconst AUTO = " + JSON.stringify(AUTO_OBJ) +
  ";\nconst AUTO_STATE = " + JSON.stringify(AUTO_STATE) + ";\nconst AUTO_PAGES = " + JSON.stringify(startedPages) + ";\nconst AUTO_SHELL = " + JSON.stringify(AUTO_SHELL) + ";\nconst AUTO_QUICK = " + JSON.stringify(AUTO_QUICK) + ";\nconst QUICK_HELD = " + JSON.stringify(QUICK_HELD) + ";\nconst FACET_HEADS = " + JSON.stringify(AUTO_FACETS.heads) + ";\nconst AUTO_PICS = " + JSON.stringify(AUTO_PICS) + ";\nconst AUTO_FORMS = " + JSON.stringify(AUTO_FORMS) + ";\nconst AUTO_NAMES = " + JSON.stringify(AUTO_NAMES) + ";\nconst AUTO_LOOP = " + JSON.stringify(AUTO_LOOP) + ";\nconst SITE_BUILD = " + JSON.stringify(SITE_BUILD) + ";\nconst SITE_VERSION = " + JSON.stringify(VERSION.site) + ";\nconst PROTOCOL_VERSION = " + JSON.stringify(VERSION.protocol) + ";";
const js = [data2, src("app.core.js"), src("app.simple.js"), src("app.views.js"), src("app.insight.js")].join("\n\n");
// Refuse to build a page whose script does not parse (a syntax error would blank the site at runtime).
try { new Function(js); } catch (e) { console.error("SYNTAX ERROR in the page script: " + e.message); process.exit(1); }
// (2.15) Old phones (Safari before 16.4) cannot read a look-behind in a pattern, and one written as a literal stops the whole page: refuse
// one anywhere but in insNb, which asks the browser first (site/src/app.insight.js).
{ const bad = [];
  ["app.core.js", "app.simple.js", "app.views.js", "app.insight.js"].forEach(f => src(f).split("\n").forEach((l, i) => { if (/\(\?<[!=]/.test(l) && !/^const INS_LB = |^function insNb\(/.test(l)) bad.push(f + ":" + (i + 1)); }));
  if (bad.length) { console.error("A LOOK-BEHIND in the page script (old phones cannot read it; use insNb): " + bad.join(", ")); process.exit(1); } }
// The three files share one scope, so a function declared twice silently replaces the first one everywhere: refuse it.
{ const seen = {}, dup = [];
  [["app.core.js", src("app.core.js")], ["app.simple.js", src("app.simple.js")], ["app.views.js", src("app.views.js")], ["app.insight.js", src("app.insight.js")]].forEach(([f, t]) => {
    for (const m of t.matchAll(/^(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(|^(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=/gm)) { const n = m[1] || m[2]; if (seen[n]) dup.push(n + " (" + seen[n] + ", " + f + ")"); else seen[n] = f; } });
  if (dup.length) { console.error("DUPLICATE top-level names in the page script: " + dup.join("; ")); process.exit(1); } }
const BUILD_DATE = new Date().toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "Europe/Athens" });
const BUILD_DATE_LONG = new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Athens" });
let html = src("index.template.html").replace("/*__CSS__*/", () => src("styles.css")).replace("/*__JS__*/", () => js).replace('<span id="build-date">16 Oct 2026</span>', () => '<span id="build-date">' + BUILD_DATE + "</span>")
  .replace(/\{\{SITE_VERSION\}\}/g, () => VERSION.site).replace(/\{\{PROTOCOL_VERSION\}\}/g, () => VERSION.protocol).replace(/\{\{BUILD_DATE_LONG\}\}/g, () => BUILD_DATE_LONG);
if (/\{\{[A-Z_]+\}\}/.test(html)) console.error("WARNING: unreplaced {{…}} placeholder in the template");
fs.mkdirSync(path.join(__dirname, "dist"), { recursive: true });
fs.writeFileSync(path.join(__dirname, "dist", "index.html"), html);
// (2.23) What the system's own state file is made from (scripts/auto/live.py; docs/AUTOMATION.md, decision 34): every answer written by the system
// that this build shows, in the very form the page holds it (it passed the build's own look, above: the last gate), and the word for what the system
// has done with each listed question. A run of the system reads this file right after it has written an answer, so that a reader who is waiting
// for that answer is shown it at once, before the site's next publishing. It is not a part of the published site (site/build_public.py copies
// folders it names, and this file is in none).
fs.writeFileSync(path.join(__dirname, "dist", "live-src.json"), JSON.stringify({ built: SITE_BUILD, site: VERSION.site, auto: AUTO_OBJ, state: AUTO_STATE }));
// the photo copies are published next to the page as supporting files (dist/img/<id>-m.webp, -t.webp)
const photoDir = path.join(__dirname, "photos"), imgDir = path.join(__dirname, "dist", "img");
{ const dataDir = path.join(__dirname, "dist", "data"); fs.mkdirSync(dataDir, { recursive: true });
  for (const f of fs.readdirSync(dataDir)) if (/^cards-.*\.json$/.test(f)) fs.unlinkSync(path.join(dataDir, f));
  const bySub = {}; for (const [id, c] of Object.entries(cards)) (bySub[c.substance || "other"] = bySub[c.substance || "other"] || {})[id] = c;
  for (const [sub, cs] of Object.entries(bySub)) fs.writeFileSync(path.join(dataDir, "cards-" + sub + ".json"), JSON.stringify(cs));
  console.log("wrote", Object.keys(bySub).length, "card files to dist/data:", Object.entries(bySub).map(([k, v]) => k + " " + Object.keys(v).length).join(", "));
  // the parts fetched when a view needs them (speed, above): each substance's file, every reference in full, the official figures
  for (const f of fs.readdirSync(dataDir)) if (/^full-.*\.json$/.test(f)) fs.unlinkSync(path.join(dataDir, f));
  for (const [sub, d] of Object.entries(full)) fs.writeFileSync(path.join(dataDir, "full-" + sub + ".json"), JSON.stringify(d));
  fs.writeFileSync(path.join(dataDir, "refs.json"), JSON.stringify(Object.fromEntries(refs.map(r => [r.id, r]))));
  fs.writeFileSync(path.join(dataDir, "figures.json"), JSON.stringify(epiRows));
  fs.writeFileSync(path.join(dataDir, "decisions.json"), JSON.stringify(site("decisions.json")));
  fs.writeFileSync(path.join(dataDir, "build.json"), JSON.stringify({ build: SITE_BUILD, site: VERSION.site }));
  fs.writeFileSync(path.join(dataDir, "quick-held.json"), JSON.stringify({ held: QUICK_HELD }));   // (2.32) the server's list of the answers the editor held (QUICK_HELD, above)
  { const ck = checkedData(); fs.writeFileSync(path.join(dataDir, "checked.json"), JSON.stringify(ck));   // (2.34, decision 59) the checked answers the server may write a short answer from at once
    console.log("checked answers for the server's short answers: " + Object.values(ck.by).reduce((n, l) => n + l.length, 0) + " of " + Object.keys(ck.by).length + " drugs, " + Object.keys(ck.refs).length + " sources"); }
  /* Insight (site 2.2.0, 14 November 2026): the search that understands a question, on the reader's own phone. The model
     and its runtime (site/insight/vendor: the model named in site/insight/model.json and ONNX Runtime Web, unmodified;
     where they came from and their hashes: scripts/insight/MODELS.md) are published next to the page in dist/insight/,
     fetched only when someone uses the search box; every answer's wordings, made into vectors by the same model, are in
     dist/data/insight.json (scripts/insight/build_index.py). */
  { const vend = path.join(__dirname, "insight", "vendor"), out = path.join(__dirname, "dist", "insight");
    // 2.3: the model's file name is written in one place (site/insight/model.json); every licence and notice in the folder travels with the files
    const model = JSON.parse(fs.readFileSync(path.join(__dirname, "insight", "model.json"), "utf8")).file;
    const runtime = ["ort.wasm.min.js", "ort-wasm-simd-threaded.mjs", "ort-wasm-simd-threaded.wasm", model, "vocab.txt"];
    const files = runtime.concat(fs.existsSync(vend) ? fs.readdirSync(vend).filter(f => /^(LICENSE|NOTICE)/.test(f)).sort() : []);
    if (fs.existsSync(out)) fs.rmSync(out, { recursive: true });
    if (runtime.every(f => fs.existsSync(path.join(vend, f)))) {
      fs.mkdirSync(out, { recursive: true }); files.forEach(f => fs.copyFileSync(path.join(vend, f), path.join(out, f)));
      const QS = site("questions.json"); delete QS._note;
      const pagesOf = {}, wordsOf = {};
      for (const [slug, groups] of Object.entries(QS)) (groups || []).forEach(g => (g.items || []).forEach(it => { if (!it[0]) return; (pagesOf[it[0]] = pagesOf[it[0]] || []).includes(slug) || pagesOf[it[0]].push(slug); if (it[1]) (wordsOf[it[0]] = wordsOf[it[0]] || []).push(it[1]); }));
      const byId = Object.fromEntries(shownClaims.map(c => [c.id, c]));
      // 2.3: the drugs each answer is about (a best match must be about the drug a question names; next questions keep to the
      // same drug): the drug pages that ask it, the drugs a mixing answer is shown for, the drugs whose tests a test-kit answer covers
      const drugSlugs = new Set(site("substances.json").map(s => s.slug)), aboutOf = {}, isAbout = (id, slug) => { if (drugSlugs.has(slug)) (aboutOf[id] = aboutOf[id] || new Set()).add(slug); };
      const fileOr = (f, d) => fs.existsSync(path.join(ROOT, "data/site", f)) ? site(f) : d;
      Object.entries(pagesOf).forEach(([id, ps]) => ps.forEach(p => isAbout(id, p)));
      Object.entries(fileOr("mix-drugs.json", {})).forEach(([id, ps]) => { if (Array.isArray(ps)) ps.forEach(p => isAbout(id, p)); });
      Object.entries(fileOr("kits-for.json", {})).forEach(([slug, ids]) => { if (Array.isArray(ids)) ids.forEach(id => isAbout(id, slug)); });
      const answers = Object.entries((simpleShown || {}).claims || {}).filter(([id]) => byId[id]).map(([id, sp]) => ({ id, substance: byId[id].substance, section: byId[id].section,
        pages: pagesOf[id] || [byId[id].substance], about: [...(aboutOf[id] || (drugSlugs.has(byId[id].substance) ? [byId[id].substance] : []))].sort(),
        wordings: [...new Set((sp.q ? [sp.q] : []).concat(wordsOf[id] || []))], short: sp.short }));
      // 2.6: the machine lane's answers are found by the search box as every answer is: by their question and its other wordings
      AUTO_SHOWN.forEach(a => answers.push({ id: a.id, substance: a.page, section: 0, pages: [a.page], about: a.drugs.slice().sort(), wordings: [...new Set([a.q].concat(a.ways))], short: a.short }));
      const input = path.join(__dirname, "insight", ".cache", "index-input.json"), nextFile = path.join(__dirname, "insight", ".cache", "next.json");
      // 2.5: the questions not answered yet (data/site/wanted.json), for the page's second look when no answer fits
      const wanted = (fileOr("wanted.json", { items: [] }).items || []).map(w => ({ id: w.id, q: w.q, ways: w.ways || [], drugs: w.drugs || [], terms: w.terms || [] }));   // (2.26.2) terms: the research words a listed question is looked up by
      // (2.31, decision 52) the system's own listed questions that have a short answer written ahead, read by the editor: they join the list a reader's question is
      // looked up in, so that a reader who asks one is given it (measured before it was done: scripts/editor/list_eval.py on the 400 real forum questions)
      { let more = []; try { more = (JSON.parse(fs.readFileSync(path.join(ROOT, "data", "auto", "wanted-auto.json"), "utf8")).items || []); } catch (e) { more = []; }
        more.filter(w => w && AUTO_QUICK[w.id] && !wanted.some(x => x.id === w.id)).forEach(w => wanted.push({ id: w.id, q: w.q, ways: w.ways || [], drugs: w.drugs || [], terms: w.terms || [] })); }
      fs.mkdirSync(path.dirname(input), { recursive: true }); fs.writeFileSync(input, JSON.stringify({ answers, wanted }));
      if (fs.existsSync(nextFile)) fs.unlinkSync(nextFile);
      const r = require("child_process").spawnSync("python3", ["-I", path.join(ROOT, "scripts", "insight", "build_index.py"), input, path.join(dataDir, "insight.json"), nextFile], { stdio: ["ignore", "inherit", "inherit"], env: Object.assign({}, process.env, { PK_NODE: process.execPath }) });
      if (r.status !== 0) { console.error("WARNING: Insight's index was not built (scripts/insight/build_index.py failed): the search box answers by words only"); if (fs.existsSync(path.join(dataDir, "insight.json"))) fs.unlinkSync(path.join(dataDir, "insight.json")); }
      // 2.3: what the page itself is told, at the head of its script: the model's file name (so its download starts at once;
      // the index names its model too, and the page goes by the index if the two ever differ), how many MB the reader's
      // browser fetches once, and each answer's next questions (the nearest by meaning, never from another drug), so that
      // "Read next" and the answer sheet's "People also ask" need none of Insight's files
      else if (fs.existsSync(nextFile)) {
        const pageFile = path.join(__dirname, "dist", "index.html"), mark = "\nconst SITE_VERSION = ", page = fs.readFileSync(pageFile, "utf8");
        const bytes = runtime.reduce((a, f) => a + fs.statSync(path.join(vend, f)).size, fs.statSync(path.join(dataDir, "insight.json")).size);
        // 2.5: the questions on our list, as the index kept them (an item the site answers by now is left out there): [id, question]
        const wl = JSON.parse(fs.readFileSync(path.join(dataDir, "insight.json"), "utf8")).wanted, listed = wl ? wl.ids.map((id, i) => [id, wl.q[i]]) : [];
        // (2.6: a machine-lane answer is never offered as a next question of a checked answer; it keeps its own next questions)
        // (2.21.2: but under another answer by the system it is: on a page the system started, kanna's two answers offered nothing, each being the other's only neighbour)
        const nx = JSON.parse(fs.readFileSync(nextFile, "utf8")); nx.next = nx.next.map((l, i) => (l || []).filter(j => !/^au_/.test(nx.ids[j]) || /^au_/.test(nx.ids[i])));
        // (2.27) where each answer the system wrote stands on its page: the nearest checked answer of the page, where the likeness reaches the index's own bar (scripts/insight/build_index.py, auto_place)
        const near = {}; Object.entries(nx.place || {}).forEach(([id, [c, v]]) => { if (c && v >= (nx.place_at || 1)) near[id] = c; }); delete nx.place; delete nx.place_at;
        const told = "\nconst INS_MODEL = " + JSON.stringify(model) + ";\nconst INS_MB = " + Math.round(bytes / 1e6) + ";\nconst INS_NEXT = " + JSON.stringify(nx) + ";\nconst WANTED = " + JSON.stringify(listed) + ";\nconst AUTO_NEAR = " + JSON.stringify(near) + ";";
        if (page.split(mark).length === 2) fs.writeFileSync(pageFile, page.replace(mark, () => told + mark));
        else console.error("WARNING: the page's script has no place for what Insight tells it (const SITE_VERSION not found once): the search box answers by words only, and Read next falls back to the next questions of the topic");
      }
    } else console.error("WARNING: site/insight/vendor is incomplete: Insight is left out and the search box answers by words only"); }
  const kb = f => (fs.statSync(path.join(dataDir, f)).size / 1024).toFixed(0) + " KB";
  console.log("wrote", Object.keys(full).length, "substance files to dist/data (largest " + Object.keys(full).map(s => "full-" + s + ".json").sort((a, b) => fs.statSync(path.join(dataDir, b)).size - fs.statSync(path.join(dataDir, a)).size).slice(0, 3).map(f => f + " " + kb(f)).join(", ") + "), refs.json " + kb("refs.json") + ", figures.json " + kb("figures.json")); }
// (2.12) the pictures the system found for the pages it started: only the ones a page shows are published (dist/img/auto/)
{ const from = path.join(__dirname, "photos-auto"), to = path.join(__dirname, "dist", "img", "auto"); if (fs.existsSync(to)) fs.rmSync(to, { recursive: true, force: true });
  const files = Object.values(AUTO_PICS).flat().concat(Object.values(AUTO_FORMS).flatMap(x => Object.values(x))).flatMap(p => [p.file + "-m.webp", p.file + "-t.webp"]);
  if (files.length) { fs.mkdirSync(to, { recursive: true }); files.forEach(f => fs.copyFileSync(path.join(from, f), path.join(to, f))); console.log("copied", files.length, "files of pictures the system found to dist/img/auto"); } }
if (fs.existsSync(photoDir)) { fs.mkdirSync(imgDir, { recursive: true }); const n = fs.readdirSync(photoDir).filter(f => f.endsWith(".webp")).map(f => fs.copyFileSync(path.join(photoDir, f), path.join(imgDir, f))).length; console.log("copied", n, "photo files to dist/img"); }
console.log("sources rule (only papers and official bodies): " + notOfficial + " anchors of other sites are not shown; " + leftOut.length + " lines are left out until a reader finds an official source or a paper for them");
console.log("built dist/index.html", (html.length / 1024).toFixed(1) + " KB;", refs.length, "refs,", Object.keys(cards).length, "cards,", claims.length, "claims; evidence maps:", Object.keys(maps).length);
