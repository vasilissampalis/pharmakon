/* plain.js: a system-written sentence without its source named in it (29 November 2026).

   The senior author, 29 November 2026, 13:06: "in the instant answers we just want to give the answers with their sources easy to
   click on, like how the rest of the website's format works. for example nobody cares to read 'FRANK says...' we just want the source
   and the facts immediately like the rest of the website, the same applies for our instant ai answers too".

   The checked answers state a fact and show its source as a small link beside it. The machine lane wrote "FRANK says ...", "A 2019
   review says ...". Since this day the page shows each line's sources as links beside it (site/build.js, site/src/app.insight.js), the
   writer is told to write the fact itself (scripts/auto/lane.py), and for what was written before, and for whatever a writer still
   names, this file takes the naming words off a sentence BY FIXED RULES, never by a model.

   What a rule may do, and nothing else:
   - take off the words that name the source and its verb of reporting ("FRANK says", "A 2019 review found that", "It also notes"):
     what stays is, word for word, the rest of the sentence that the second reader accepted;
   - put in front, from the words taken off, WHO was studied ("A 2017 study of healthy subjects found X" -> "In healthy subjects, X";
     a case report with nobody named -> "In one reported case, X"; "a review of case reports" -> "In reported cases, X"), so the
     weight of the evidence stays in the sentence;
   - put "As of 2019, " in front where a PAPER's sentence speaks of what is known so far ("no study to date has shown ..."): the year
     was in the words taken off, and without it the sentence would speak for today.
   A rule fires only on a neutral verb of reporting (says, notes, found, reports, shows, states, observed, concluded): a hedge
   ("suggests", "indicates"), a description ("describes X as ..."), a list ("lists ...") stay as written. The rest must be a sentence
   of its own (a subject and a finite verb, by a word list: when in doubt it is not), or the sentence stays as written. And a part is
   changed whole or not at all: if one of its sentences names the source and cannot be changed ("It cites earlier work showing ..."),
   the whole part is shown as it was written, so that no "it" is left without the source it stood for.

   plainText(text, sources, one): sources = [{ short, name }] of the answer (how the lane names an official body in its text);
   one = { kind, year } of the ONE source a part rests on (nothing where it rests on several).
   node site/plain.js --selftest */
"use strict";

// verbs of reporting that carry no judgement of their own: only these are taken off
const REPORT = "says|said|notes|noted|found|finds|reports|reported|shows|showed|states|stated|observed|observes|warns|warned|explains|explained|confirms|confirmed|adds|added|concluded|concludes";
// verbs that show a sentence is ABOUT its source (a wider list): such a sentence either changes by a rule or keeps its part as written
const ABOUT = REPORT + "|suggests|suggested|indicates|indicated|describes|described|lists|listed|discusses|discussed|examined|examines|mentions|mentioned|links|linked|cites|cited|identified|identifies|estimated|estimates|highlights|highlighted|argues|argued|proposes|proposed|documents|documented|recommends|recommended|summarizes|summarised|summarises|summarized|reviewed|reviews|covers|covered|calls|called|defines|defined|compared|compares|looked|analyzed|analysed|studied|tested|measured|did|does|used|included|includes|was|is|cannot|could not|only";
const IT_ABOUT = "names|named|defines|defined|calls|called|recommends|recommended|advises|advised|urges|urged|tells|told|stresses|stressed|emphasizes|emphasises|emphasized|refers|referred|classifies|classified|groups|grouped|compares|compared|gives|gave|says|said|notes|noted|found|finds|reports|reported|states|stated|observed|observes|warns|warned|explains|explained|confirms|confirmed|adds|added|concluded|concludes|suggests|suggested|indicates|indicated|describes|described|lists|listed|discusses|discussed|examined|examines|mentions|mentioned|links|linked|cites|cited|identified|identifies|estimated|estimates|highlights|highlighted|argues|argued|proposes|proposed|documents|documented|recommends|recommended|summarizes|summarised|summarises|summarized|reviewed|reviews|covers|covered";
const NOUN = "meta-analysis|systematic review|scoping review|umbrella review|narrative review|literature review|mini-review|review article|review paper|review|case report|case series|case study|cohort study|pilot study|study|trial|survey|paper|report|analysis|synthesis|overview|article|experiment";
const DET = "a|an|the|one|another|this|that|the same|a second|a third|a further|a later|an earlier";
const PREP = "of|on|in|among|with|involving|from|using|about|into|comparing|examining|covering|exploring|evaluating|assessing|investigating|testing|summarizing|summarising|reviewing|analyzing|analysing|looking at";
const PREP_WHO = /^(?:of|on|in|among|with|involving|from|using)$/i;
// who was studied
const POP = "people|persons?|participants?|patients?|inpatients|outpatients|subjects|adults?|volunteers?|men|women|students?|children|adolescents?|teenagers?|teens|youths?|users|drinkers|smokers|veterans|workers|twins|respondents|individuals|humans|animals|rats|mice|rodents|monkeys|primates|zebrafish|flies|cells|man|woman|boy|girl|cases|soldiers|athletes|drivers|mothers|infants|babies|newborns";
const NOT_HUMAN = /\b(?:animals?|rats?|mice|mouse|rodents?|monkeys?|primates?|zebrafish|fl(?:y|ies)|cells?|invertebrates?|laboratory|lab|preclinical)\b/i;
const NUM = "a|an|the|some|several|many|few|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|(?:about|over|nearly|around|almost|more than|at least|fewer than)\\s+\\d[\\d,]*|\\d[\\d,]*";
const NO_ADJ = "in|of|on|for|with|to|by|at|from|about|into|between|and|or|that|which|who|use|effects?|impacts?|history|research|literature|evidence|data|treatments?|pharmacology|toxicology|studies|trials|reviews|papers|reports|methods?|properties|risks?|harms?|safety";
const WHO_RE = new RegExp("^(?:(?:" + NUM + ")\\s+)?(?:(?!(?:" + NO_ADJ + ")\\b)[\\w'’-]+,?\\s+){0,4}?(?:" + POP + ")\\b(?!['’]s)", "i");
const KINDS = "animal|human|rodent|rat|mouse|cell|laboratory|lab|fruit fly|invertebrate|preclinical|clinical";
const KIND_RE = new RegExp("^(?:" + KINDS + ")(?:,? (?:and )?(?:" + KINDS + "))* (?:studies|models|experiments|trials|research)$", "i");
const CASES_RE = /^(?:(?:\d+|several|many|published|reported)\s+)?case (?:reports|studies|series)\b/i;
const DANGLE = /\b(?:who|that|which|whom|whose|and|or|of|in|on|the|a|an|to|with|for|by)$/i;
// what a paper's sentence says is known SO FAR: it needs its year
const SO_FAR = /\b(?:to date|so far|currently|at present|not yet|as yet|yet to be|until now|in recent years|over the (?:past|last) (?:decade|few years|\w+ years)|remains? (?:unknown|unclear|limited|unstudied|poorly understood|to be)|(?:is|are) (?:not|poorly|not well|not fully|not yet) (?:known|understood|studied|established|clear)|(?:is|are) unclear|little is known|no (?:study|studies|trial|trials|research|data|evidence|reports?|cases?) (?:has|have|exists?|is|are|was|were|to date|checked|tested|looked|examined|measured|assessed|compared|investigated|reported|found|showed)|(?:has|have) (?:not|never|yet to|not yet) been|no\b[^.,;]{0,60}\b(?:has|have) (?:yet |ever )?been (?:reported|described|documented|observed|found|identified|shown|published|recorded|conducted|performed|done|seen)|there (?:is|are|was|were) (?:no|limited|little|few|insufficient|a lack of)|(?:limited|little|insufficient|scarce) (?:evidence|research|data|information)|few studies|more research is needed|only one|the only|the first)\b/i;

// a finite verb, by word list. The helpers of English never double as nouns; the full verbs do ("increases", "reports", "use"),
// so a full verb counts only where a subject can stand before it and no "of" follows.
const AUX = new Set("is are was were can could may might must will would should has have had does do did cannot isn't aren't wasn't weren't doesn't don't didn't won't hasn't haven't can't".split(" "));
// full verbs that are not also nouns or describing words in these texts
const VERBS = ("produce affect activate inhibit stimulate appear seem remain occur happen develop vary depend differ include involve contain carry pose require protect impair "
  + "improve worsen relieve induce promote prevent alter enhance suppress relax dilate constrict widen reach enter stay metabolize metabolise eliminate excrete absorb convert "
  + "mimic resemble interact combine associate relate tend offer provide allow enable restrict exceed accumulate persist continue resolve disappear subside recover heal "
  + "respond react tolerate crave inject swallow survive suffer perform detect identify contribute serve represent underlie mediate modulate regulate hijack amplify dampen "
  + "disrupt disintegrate connect deplete restore maintain exist fail outweigh potentiate strengthen weaken intensify diminish lessen extend shorten prolong accelerate elevate "
  + "heighten sharpen distort believe consider prescribe manage receive exhibit complain remember weigh apply emerge originate derive fluctuate stabilize normalize correlate "
  + "predict precede follow accompany coincide wane dissipate abate die describe propose bind become get begin wear come go give let grow keep hold put sit think know sell "
  + "buy lose arise eat bring spend tell meet exert elicit penetrate evoke interfere compete replace add ensure arrive attenuate antagonize antagonise reduce make take see "
  + "find feel say depress sedate attach withdraw outlast kill raise cause lead").split(/\s+/);
// full verbs that are just as often nouns or describing words ("an increase", "liver damage", "the last dose"): each form counts only
// where the words around it show a verb (base form: after a plural subject; -s form: not before "in", "of", "were" ...; -ed form: not after "dose-related" ...)
const NOUNY = ("increase decrease release act work last use report result start stop end peak range need help damage harm ease trigger slow speed change shift boost calm narrow "
  + "cross pass clear share mix link experience limit double triple return fade relapse smoke snort chew struggle rate score screen measure support play account control signal "
  + "travel target fit open close switch lack match equal overlap delay dull numb blur call display gain view stem kick pick feed fall rise drop build break leave set stand drink "
  + "sleep wake quit shrink pay cut hit run impact influence substitute aid block treat move live recall show mean").split(/\s+/);
const IRREG = { lead: "led", bind: "bound", become: "became", get: "got", begin: "began", wear: "wore", make: "made", take: "took", feel: "felt", find: "found", see: "saw", come: "came",
  go: "went", give: "gave", let: "let", fall: "fell", rise: "rose", grow: "grew", build: "built", break: "broke", leave: "left", keep: "kept", hold: "held", put: "put", set: "set",
  sit: "sat", feed: "fed", mean: "meant", think: "thought", know: "knew", sell: "sold", buy: "bought", lose: "lost", stand: "stood", arise: "arose", eat: "ate", drink: "drank",
  sleep: "slept", wake: "woke", quit: "quit", shrink: "shrank", withdraw: "withdrew", say: "said", show: "showed", bring: "brought", pay: "paid", spend: "spent", cut: "cut",
  hit: "hit", run: "ran", tell: "told", meet: "met", underlie: "underlay", stop: "stopped", drop: "dropped", occur: "occurred", control: "controlled", fit: "fitted",
  die: "died", kick: "kicked", snort: "snorted" };
const sForm = v => /(?:s|x|z|ch|sh|o)$/.test(v) ? v + "es" : /[^aeiou]y$/.test(v) ? v.slice(0, -1) + "ies" : v + "s";
const edForm = v => IRREG[v] || (/e$/.test(v) ? v + "d" : /[^aeiou]y$/.test(v) ? v.slice(0, -1) + "ied" : v + "ed");
const FINITE = new Set(), N_BASE = new Set(), N_S = new Set(), N_ED = new Set();
for (const v of VERBS) { FINITE.add(v); FINITE.add(sForm(v)); FINITE.add(edForm(v)); }
for (const v of NOUNY) { N_BASE.add(v); N_S.add(sForm(v)); N_ED.add(edForm(v)); }
const NOUN_NEXT = new Set("in of for at from among between across per were are have was is that which such like including and or".split(" "));
const ADVERB = new Set("often also still usually generally typically commonly rarely sometimes never always only even just already further then both".split(" "));
const PLURAL = new Set("people they we you men women children mice others".split(" "));
const plural = w => PLURAL.has(w) || (/s$/.test(w) && !/(?:ss|us|is|'s)$/.test(w) && w.length > 3);
// before a noun, never before a verb: a full verb that follows one of these is a noun here ("significant increases", "the use")
const PRE = new Set(("the a an this that these those its their his her our your no some any each every either neither both all few several many much more most less least little other another "
  + "such same further additional significant substantial marked slight small large great high higher low lower increased decreased reduced elevated adverse serious severe mild "
  + "moderate common rare frequent similar different various certain specific general overall total main major minor key potential possible likely apparent clear strong weak good "
  + "poor long-term short-term acute chronic regular heavy daily repeated prolonged recreational medical clinical physical psychological mental harmful toxic positive negative direct "
  + "indirect initial early late first second new old recent current previous earlier later typical usual normal abnormal average single multiple numerous limited extensive broad wide "
  + "narrow full partial complete of in on for with by to from at about after before during through without than as per and or but not very").split(/\s+/));
// past forms that are never a noun or a describing word in these texts: they count as a verb after any word ("most slept worse")
const SURE = new Set("slept became felt took made went came gave fell grew built broke kept held sat meant thought knew sold bought stood arose ate drank woke shrank withdrew said brought paid ran told met led got began wore saw".split(" "));
const SUB = new Set("that which who whom whose because when if while although though since until unless whether where how why".split(" "));

const esc = s => String(s).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const toks = s => (String(s).toLowerCase().match(/[a-z0-9µμ][a-z0-9'’µμ-]*/g) || []).map(w => w.replace(/’/g, "'"));
const words = s => toks(s).length;

// does the rest stand as a sentence of its own? A finite verb that belongs to the main clause: not to a "that/who/when" clause, not a
// describing word ("anxiety linked to ...", "people treated with ..."), and not in a later part of the sentence while the first part is
// only a thing named ("an elimination half-life of 3 hours, with less than 2% excreted unchanged").
const REL = new Set(["who", "that", "which"]);
const PREPS = new Set("of in for with on at from by to into among between during after before over under through without within across per despite unlike like as since".split(" "));
// a past form before one of these is mostly a describing word ("linked to", "treated with", "made from"), unless the verb takes no object
const PART_PREP = new Set("to by with in as for from at on into among during".split(" "));
const INTRANS = new Set(("improved resolved eased lasted occurred persisted subsided disappeared recovered returned peaked varied differed ranged appeared emerged died survived suffered "
  + "responded relapsed faded worsened remained continued happened existed failed fell rose grew went came began started stopped ended slept woke dropped increased decreased developed "
  + "changed worked acted lived stayed arose waned dissipated abated fluctuated shrank sat stood struggled reacted depended tended resulted contributed interacted competed interfered "
  + "coincided stemmed originated accounted became got ran took gave ate drank broke wore saw knew withdrew").split(/\s+/));
const PAST = new Set([...SURE]);
for (const v of VERBS.concat(NOUNY)) PAST.add(edForm(v));
// a noun that takes "that ...": "evidence that it helps" is a thing named, not a sentence
const ABSTRACT = new Set("evidence sign signs indication indications suggestion suggestions concern concerns report reports data proof finding findings result results support doubt possibility chance risk belief idea view fact hypothesis claim claims warning warnings reason conclusion".split(" "));
// -s forms that are a noun far more often than a verb ("quit rates with ...", "results for ..."): a verb only before a plain object
const NOUN_MOSTLY = new Set("rates results reports uses needs signals scores measures limits changes shifts peaks experiences links views displays gains impacts influences harms controls targets matches relapses ranges screens tests calls stems accounts".split(" "));
const OBJ_START = new Set("the a an it them its their his her people users patients some many most all both more less no any each how what dopamine serotonin".split(" "));
const PAIR = /^(?:results in|ranges from|peaks (?:in|at|within|after|around|about)|(?:lasts|accounts|works|calls|screens|tests) for|leads to|stems from)$/;
function scan(rest) {                                                 // the words, each with the number of its comma-part
  const out = []; let seg = 0;
  for (const m of String(rest).toLowerCase().matchAll(/[a-z0-9µμ][a-z0-9'’µμ-]*|[,;:]/g)) { if (/^[,;:]$/.test(m[0])) seg++; else out.push({ w: m[0].replace(/’/g, "'"), seg }); }
  return out;
}
// is the word at i a finite verb, by the words around it?
function verbAt(t, i, relPlural, light) {
  const w = t[i].w, prev = t[i - 1].w, next = t[i + 1] ? t[i + 1].w : "";
  let before = prev, j = i - 1;
  while (j > 0 && (ADVERB.has(before) || /ly$/.test(before))) before = t[--j].w;           // "people often use": the word before the adverb counts
  const afterRel = REL.has(before);                                                        // "who use", "that hijack": the verb of that clause
  const free = (!PRE.has(prev) || afterRel) && !/'s$/.test(prev) && next !== "of";
  let isVerb = AUX.has(w) || SURE.has(w) || (free && (FINITE.has(w)
    || (N_BASE.has(w) && (afterRel || relPlural || (plural(before) && !PRE.has(before))))
    || (N_S.has(w) && (afterRel || ((PAIR.test(w + " " + next) || (NOUN_MOSTLY.has(w) ? OBJ_START.has(next) : (next && !NOUN_NEXT.has(next)))) && (!plural(before) || (light && !NOUN_MOSTLY.has(w))))))
    || (N_ED.has(w) && !(/-/.test(prev) && !/\d/.test(prev)))));
  if (isVerb && PAST.has(w) && PART_PREP.has(next) && !INTRANS.has(w) && !(w === "led" && next === "to")) isVerb = false;
  return isVerb ? (afterRel ? 2 : 1) : 0;
}
function clause(rest) {
  let t = scan(rest); if (t.length < 3 || SUB.has(t[0].w) || NO_START.has(t[0].w)) return false;
  if (PREPS.has(t[0].w)) {                                            // "In animals, X": the sentence begins after the comma
    const c = t.findIndex(x => x.seg > 0); if (c < 0 || c > 12) return false;
    const s0 = t[c].seg; t = t.slice(c).map(x => ({ w: x.w, seg: x.seg - s0 }));
    if (t.length < 3 || SUB.has(t[0].w)) return false;
  }
  let pending = 0, relPlural = false, swallow = -1;
  for (let i = 1; i < t.length; i++) {
    const w = t[i].w, prev = t[i - 1].w;
    if (SUB.has(w)) { pending++; if (REL.has(w)) relPlural = plural(prev); if (w === "that" && ABSTRACT.has(prev)) swallow = t[i].seg; continue; }
    const v = verbAt(t, i, relPlural);
    if (!v) continue;
    if (v === 1) relPlural = false;
    if (pending) { pending--; continue; }
    if (t[i].seg === swallow) continue;                                                    // still inside "evidence that ..."
    // the verb of the main clause. If it stands after a comma, what stands before must be a short list ("dizziness, sedation, and sleepiness were ...")
    for (let g = 0; g < t[i].seg; g++) { const part = t.filter(x => x.seg === g); if (part.length > 4 || part.some(x => PREPS.has(x.w) || SUB.has(x.w))) return false; }
    return true;
  }
  return false;
}
// after "says", "states", "explains", or after "that", what follows is a sentence by grammar: it only has to hold a finite verb somewhere
// ("people who use ketamine long-term report abdominal pain"), and not begin as no sentence does ("to call an ambulance", "not known if")
const NO_START = new Set("to of from into than per not nor so".split(" "));
function hasVerb(rest) {
  const t = scan(rest); if (t.length < 3 || SUB.has(t[0].w) || NO_START.has(t[0].w)) return false;
  let relPlural = false;
  for (let i = 1; i < t.length; i++) { if (REL.has(t[i].w)) { relPlural = plural(t[i - 1].w); continue; } if (verbAt(t, i, relPlural, true)) return true; }
  return false;
}
const SAYS = /^(?:says|said|states|stated|explains|explained|warns|warned|adds|added|concluded|concludes|confirms|confirmed)$/i;
const stands = (rest, verb, that) => words(rest) >= 3 && ((that || SAYS.test(verb)) ? hasVerb(rest) : clause(rest));

// a rest that begins with a verb is no sentence ("case reports says ...": the place was a noun). Words that are also nouns
// ("reports over the past decade ...") do not count here.
const ALSO_NOUN = new Set("notes reports shows states lists links documents reviews estimates highlights covers calls only".split(" "));
const ABOUT_SET = new Set(ABOUT.split("|").filter(w => !ALSO_NOUN.has(w)));
const verbFirst = rest => { const w = toks(rest)[0] || ""; return AUX.has(w) || ABOUT_SET.has(w); };

function bodyNames(sources) {
  const out = new Set();
  for (const s of sources || []) for (const n of [s && s.short, s && s.name]) {
    const t = String(n || "").trim(); if (t.length < 2) continue;
    const forms = [t, t.replace(/\s*\([^)]*\)/g, "").trim(), t.replace(/,.*$/, "").trim()];
    const par = /\(([^)]+)\)/.exec(t); if (par && /^[A-Z][\w.]+$/.test(par[1])) forms.push(par[1]);
    for (const f of forms) if (f.length >= 2) { out.add(f); out.add(f.replace(/^the\s+/i, "")); }
  }
  return [...out].filter(x => x.length >= 2).sort((a, b) => b.length - a.length);
}

// a first word that keeps its capital after "In ..., ": the lane writes drugs in lower case, so the list is short
const PROPER = /^(?:I\b|[A-Z0-9-]*\d[A-Z0-9-]*|[A-Z]{2,}|[A-Z]-|[A-Z]\.|(?:Adderall|Ritalin|Xanax|Valium|Spice|Ecstasy|Molly|Europe|America|Australia|Canada|Britain|England|Scotland|Wales|Ireland|Greece|Germany|France|Spain|Italy|China|Japan|India|Africa|Asia|English|European|American|British|Australian|Canadian|Datura|Salvia)\b)/;
const lower = r => PROPER.test(r) ? r : r.replace(/^([A-Z])(?=[a-z])/, (x, c) => c.toLowerCase());
const cap = s => s.replace(/^([“"'(]*)([a-zµμ])/, (m, a, b) => a + b.toUpperCase());

// who was studied, from the words after "study of ...": a lead ("In healthy subjects") or nothing; whole = the words were nothing but who
const HUMAN_FIRST = /^(?:people|persons?|humans?|patients?|users?|participants?|men|women|adults?|individuals|volunteers|subjects|those|drinkers|smokers|most people|some people|many people)\b/i;
const GENERIC = /^(?:humans|people|(?:human|clinical) (?:studies|research|trials|experiments))$/i;
function whoLead(prep, phrase, noun, rest) {
  const p = String(phrase || "").trim(); if (!p || DANGLE.test(p) || !PREP_WHO.test(prep)) return { lead: "", whole: false };
  let who = "";
  if (CASES_RE.test(p)) return { lead: "In reported cases", whole: true };
  if (KIND_RE.test(p)) who = p;
  else if (WHO_RE.test(p)) who = p;
  else { const m = /^(.*)\s(?:in|among)\s+(.+)$/i.exec(p); if (m && WHO_RE.test(m[2]) && !DANGLE.test(m[2])) who = m[2]; }
  if (!who) return { lead: "", whole: false };
  const whole = who === p;
  // an animal study, a sentence about people: the words are the paper's own about people, so no "In rats, people ..."
  if (NOT_HUMAN.test(who) && !/\bhuman/i.test(who) && HUMAN_FIRST.test(rest)) return { lead: "", whole };
  if (GENERIC.test(who) && HUMAN_FIRST.test(rest)) return { lead: "", whole };              // "In humans, people who ...": said once is enough
  return { lead: (/survey|poll|questionnaire/.test(noun) && !KIND_RE.test(who) ? "In a survey of " : "In ") + who, whole };
}
// a case report tells what happened to one person: its lead fits a sentence in the past ("the pain improved"), not a general one
// ("can cause", "usually starts"), which is the report's own background and stays as written, with the report named
const GENERAL = /\b(?:can|may|might|will|is|are|do|does|has|have|usually|typically|often|generally|commonly|causes?|leads?|poses?|starts?|includes?)\b/i;
// the source still speaks inside the rest: ", and noted some were fatal", ", but did not report death rates"
const STILL_SOURCE = /[,;]?\s(?:and|but)\s+(?:also\s+)?(?:noted|found|reported|said|concluded|warned|added|observed|cites|cited|lists|listed|mentions|mentioned|says|warns|adds|concludes|that\s|notes\s+(?!of\b|from\b|on\b)|(?:reports|states|shows)\s+that|(?:did|does) not (?:report|find|say|study|look|observe|measure|test|discuss|mention|address|examine|include|give|state|cover|assess|evaluate|describe|specify|provide))/;
const PRONOUN_FIRST = /^(?:it|they|its|their|these|this|those)\b/i;

const IS_REPORT = new RegExp("^(?:" + REPORT + ")$", "i");

// one sentence. Gives { text, named, ok }: named = it names a source as its subject; ok = a rule changed it.
function plainSentence(sent, names, one, after) {
  const s = String(sent || "").trim(); if (!s) return { text: s, named: false, ok: true };
  let lead0 = "", body = s;
  const y = /^((?:Yes|No|Sometimes|Usually|Rarely|Probably|Possibly|It depends|Not known|Unknown)[,;:]\s+)(.+)$/.exec(s);
  if (y) { lead0 = y[1]; body = y[2]; }
  const no = { text: s, named: true, ok: false };
  const fin = (rest, verb, that, lead, year, paper) => {
    const r = String(rest || "").trim();
    if (!stands(r, verb, that) || STILL_SOURCE.test(r)) return no;
    if (paper && SO_FAR.test(r)) { const yr = year || (one && one.year); if (!yr) return no; lead = lead ? lead + " (as of " + yr + ")" : "As of " + yr; }
    const out = lead ? lead + ", " + lower(r) : r;
    return { text: lead0 ? lead0 + lower(out) : cap(out), named: true, ok: true };
  };
  // 1. an official body named first: "FRANK says X", "The NHS's page says that X"
  for (const n of names) {
    const m = new RegExp("^(?:the\\s+)?" + esc(n) + "(?:['’]s (?:page|website|site|leaflet|guidance|label))?(?:\\s+(?:for|on|about)\\s+[\\w -]{2,40}?)?\\s+(?:also\\s+)?(" + ABOUT + ")\\b\\s*(that\\s+)?(.*)$", "i").exec(body);
    if (m) return IS_REPORT.test(m[1]) ? fin(m[3], m[1], m[2]) : no;
  }
  // 2. a medicine's label named first: "The US label for ketamine says X"
  let m = new RegExp("^(?:the\\s+)?(?:[A-Z][A-Za-z]+\\s+){0,2}(?:label|leaflet|product information|prescribing information)(?:\\s+(?:for|of)\\s+[\\w -]{2,40}?)?\\s+(?:also\\s+)?(" + ABOUT + ")\\b\\s*(that\\s+)?(.*)$").exec(body);
  if (m) return IS_REPORT.test(m[1]) ? fin(m[3], m[1], m[2]) : no;
  // 3. a paper named first: "A 2019 review says X", "Another review found X", "A 2017 study of healthy subjects found X"
  const head = new RegExp("^(?:the summary of\\s+)?(?:" + DET + ")\\s+(?:((?:19|20)\\d\\d)\\s+)?((?:[A-Za-z][A-Za-z-]*,?\\s+){0,4}?)(" + NOUN + ")\\b(.*)$", "i").exec(body);
  if (head) {
    const year = head[1] || "", noun = head[3].toLowerCase(), tail = head[4];
    // every place where a verb of reporting could end the naming words, leftmost first
    const re = new RegExp("\\s+(?:also\\s+)?(" + REPORT + ")\\b\\s*(that\\s+)?", "g");
    let k;
    while ((k = re.exec(tail))) {
      re.lastIndex = k.index + 1;                                             // the next place may begin at this one's last space
      const before = tail.slice(0, k.index).trim(), rest = tail.slice(k.index + k[0].length);
      let prep = "", phrase = "";
      if (before) { const pm = new RegExp("^(" + PREP + ")\\s+(.+)$", "i").exec(before); if (!pm) continue; prep = pm[1]; phrase = pm[2]; if (DANGLE.test(phrase)) continue; }
      if (!stands(rest, k[1], k[2]) || verbFirst(rest)) continue;             // "case reports says ...": "reports" was a noun there
      if (STILL_SOURCE.test(rest)) return no;
      const w = whoLead(prep, phrase, noun, rest);
      let lead = w.lead;
      if (phrase && !w.whole && PRONOUN_FIRST.test(rest)) return no;          // "a review of khat chewing says it ...": "it" stood for words taken off
      const isCase = /^case (?:report|series)/.test(noun) || (one && one.kind === "case");
      if (isCase && lead !== "In reported cases") {
        if (GENERAL.test(rest)) return no;
        if (!lead) lead = /series/.test(noun) ? "In reported cases" : "In one reported case";
      }
      return fin(rest, k[1], k[2], lead, year, true);
    }
    return no;
  }
  // 4. "It also says X", "It notes X" after a sentence that named a source
  m = new RegExp("^It\\s+(?:also\\s+)?(" + IT_ABOUT + ")\\b\\s*(that\\s+)?(.*)$").exec(body);
  if (m && after) return IS_REPORT.test(m[1]) ? fin(m[3], m[1], m[2], "", "", after === "paper") : no;
  return { text: s, named: false, ok: true };
}

// sentences with what stands between them, so that a part is put together again exactly
function sentences(t) {
  const out = []; let from = 0; const re = /[.!?]+["”')]*\s+(?=[A-Z“"(])/g; let m;
  while ((m = re.exec(t))) {
    const sep = /\s+$/.exec(m[0])[0], end = m.index + m[0].length, one = t.slice(from, end - sep.length);
    if (/(?:\b[A-Z]|\b(?:e\.g|i\.e|vs|approx|Dr|St|Fig|et al|U\.S|U\.K))\.$/.test(one)) continue;
    out.push([one, sep]); from = end;
  }
  out.push([t.slice(from), ""]);
  return out;
}

const PAPER_FIRST = new RegExp("^(?:(?:Yes|No|Sometimes|Usually|It depends)[,;:]\\s+)?(?:the summary of\\s+)?(?:" + DET + ")\\s+(?:(?:19|20)\\d\\d\\s+)?(?:[A-Za-z][A-Za-z-]*,?\\s+){0,4}?(?:" + NOUN + ")\\b", "i");

function plainText(text, sources, one) {
  const names = bodyNames(sources), t = String(text || "").trim();
  if (!t) return t;
  let after = "", bad = false;
  const out = sentences(t).map(([x, sep]) => {
    const r = plainSentence(x, names, one, after);
    if (r.named && !r.ok) bad = true;
    if (r.named && !/^It\b/.test(x)) after = PAPER_FIRST.test(x) ? "paper" : "body";
    let y = r.text;
    // a second source named inside the sentence: ", and Health Canada says"; ", and it also notes"
    for (const n of names) y = y.replace(new RegExp("([,;] (?:and |but |while )?)(?:the\\s+)?" + esc(n) + "\\s+(?:also\\s+)?(?:" + REPORT + ")\\b\\s*(?:that\\s+)?", "gi"), "$1");
    if (after) {
      if (/[,;] (?:and |but |while )?it\s+(?:also\s+)?(?:cites|lists|links|describes|mentions|suggests|discusses|recommends|identifies|indicates)\b/.test(y)) bad = true;
      y = y.replace(/([,;] (?:and |but |while )?)it\s+(?:also\s+)?(?:says|notes|adds|states|reports|warns|explains)\b\s*(?:that\s+)?/g, "$1");
    }
    return y + sep;
  });
  return bad ? t : out.join("");
}

// the rules' own test: site/build.js runs it before every build (a rule that broke shows nothing), and so does --selftest
function selftest() {
  const assert = require("assert"), S = [{ short: "FRANK", name: "FRANK" }, { short: "Health Canada", name: "Health Canada" }, { short: "Australia's Alcohol and Drug Foundation", name: "Alcohol and Drug Foundation" },
    { short: "the NHS", name: "NHS" }, { short: "Ireland's health service (HSE)", name: "Health Service Executive" }, { short: "the US label", name: "DailyMed" }];
  const eq = (a, b, one) => assert.strictEqual(plainText(a, S, one), b);
  const same = (a, one) => eq(a, a, one);
  // an official body named first
  eq("FRANK says effects can be similar to cannabis but can also be stronger or more unpleasant.", "Effects can be similar to cannabis but can also be stronger or more unpleasant.");
  eq("Australia's Alcohol and Drug Foundation says they can be stronger, more dangerous, and cause unpredictable effects.", "They can be stronger, more dangerous, and cause unpredictable effects.");
  eq("The NHS says that it can take weeks to work.", "It can take weeks to work.");
  eq("Ireland's health service says physical dependence is when your body needs and craves alcohol.", "Physical dependence is when your body needs and craves alcohol.");
  eq("Yes. Health Canada says ketamine can be addictive. The US label for ketamine says people can develop physical dependence after prolonged use.", "Yes. Ketamine can be addictive. People can develop physical dependence after prolonged use.");
  eq("No, LSD does not cause physical dependence. FRANK says there is no evidence it is addictive, and Health Canada says people are not driven to use it.", "No, LSD does not cause physical dependence. There is no evidence it is addictive, and people are not driven to use it.");
  eq("Yes, FRANK says people can become tolerant to its effects.", "Yes, people can become tolerant to its effects.");
  eq("The US label for lorazepam says that in about 3500 people treated for anxiety, sedation, dizziness, weakness, and unsteadiness were most frequent.", "In about 3500 people treated for anxiety, sedation, dizziness, weakness, and unsteadiness were most frequent.");
  // "It also says": the source of the sentence before
  eq("FRANK says there is no evidence LSD is addictive. It also says people can become tolerant, needing more for the same effect.", "There is no evidence LSD is addictive. People can become tolerant, needing more for the same effect.");
  eq("Health Canada says LSD does not cause physical dependence. It notes people are not driven to use it, but can develop psychological dependence.", "LSD does not cause physical dependence. People are not driven to use it, but can develop psychological dependence.");
  eq("A 2014 review says phentermine potently releases norepinephrine, with weaker effects on dopamine and serotonin. It notes norepinephrine can act to diminish sympathetic activity.", "Phentermine potently releases norepinephrine, with weaker effects on dopamine and serotonin. Norepinephrine can act to diminish sympathetic activity.");
  // a paper named first
  eq("A 2019 review says LSD is rapidly and extensively metabolized into inactive metabolites.", "LSD is rapidly and extensively metabolized into inactive metabolites.");
  eq("Another review found physical dependence can develop after several days to weeks of steady use.", "Physical dependence can develop after several days to weeks of steady use.");
  eq("The same review says the two drugs have similar chemical structures.", "The two drugs have similar chemical structures.");
  eq("A 2020 review of trials on dependence treatments notes methamphetamine is considered more potent and lasts longer than amphetamine.", "Methamphetamine is considered more potent and lasts longer than amphetamine.");
  eq("A 2026 review reports that lab studies found DNA damage and oxidative stress after e-cigarette exposure.", "Lab studies found DNA damage and oxidative stress after e-cigarette exposure.");
  eq("The summary of a 2021 review says kanna is chewed by some people.", "Kanna is chewed by some people.");
  // who was studied stays in the sentence
  eq("A 2017 study of healthy subjects found the mean half-life of LSD is 2.6 hours.", "In healthy subjects, the mean half-life of LSD is 2.6 hours.");
  eq("A review of animal and human studies says meth may speed up the buildup of plaque in arteries.", "In animal and human studies, meth may speed up the buildup of plaque in arteries.");
  eq("A 2024 review of fruit fly studies says functional tolerance comes from neurophysiological changes and can be acute, rapid, or chronic.", "In fruit fly studies, functional tolerance comes from neurophysiological changes and can be acute, rapid, or chronic.");
  eq("A 2024 review of invertebrate models says people tend to consume larger amounts to achieve the same level of drunkenness.", "People tend to consume larger amounts to achieve the same level of drunkenness.");
  eq("A 2025 review of caffeine effects in older adults found the brain’s sensitivity to caffeine diminishes.", "In older adults, the brain’s sensitivity to caffeine diminishes.");
  eq("A 2024 review of human toxicity data says men have higher rates of dependence, while women are more susceptible to cravings.", "Men have higher rates of dependence, while women are more susceptible to cravings.");
  eq("A case report on a 25-year-old woman found K-cramps symptoms resolved with treatment", "In a 25-year-old woman, K-cramps symptoms resolved with treatment");
  eq("A case report found abdominal pain improved after stopping ketamine", "In one reported case, abdominal pain improved after stopping ketamine");
  eq("A 2024 review of case reports says ketamine can cause severe abdominal pain.", "In reported cases, ketamine can cause severe abdominal pain.");
  eq("A survey of 278 people found most slept worse than before.", "In a survey of 278 people, most slept worse than before.");
  eq("A study of people who said they used cannabis daily found sleep was worse.", "In people who said they used cannabis daily, sleep was worse.");
  eq("A study found the pain eased after a week.", "In one reported case, the pain eased after a week.", { kind: "case" });
  eq("A 2018 case series found magic mushrooms were self-reported but not analytically detected.", "In reported cases, magic mushrooms were self-reported but not analytically detected.");
  eq("A case report of a 35-year-old woman who ingested diphenhydramine with alcohol found she experienced seizures.", "In a 35-year-old woman who ingested diphenhydramine with alcohol, she experienced seizures.");
  eq("A 2020 review of abuse and misuse of gabapentinoids in humans found people who use gabapentin non-medically report a high.", "People who use gabapentin non-medically report a high.");
  eq("A 2025 review of children's opioid use says methadone delays the development of opioid tolerance by blocking NMDA receptors.", "Methadone delays the development of opioid tolerance by blocking NMDA receptors.");
  eq("A 2016 Georgia case study found punitive measures had little influence on individual decisions to stop or continue using drugs.", "Punitive measures had little influence on individual decisions to stop or continue using drugs.");
  // a case report's general sentence, a source that still speaks in the rest, an "it" that stood for the words taken off: as written
  same("A 2018 case report says serotonin syndrome usually starts within 13 hours of an SSRI overdose.");
  same("A case report noted routine opiate screens do not include loperamide.");
  same("A case report of one woman found that eating too much nutmeg can cause dry mouth, tremors, and nausea.");
  same("A 2019 review of case reports found main clinical findings were high blood pressure and rash, and noted some intoxications were fatal.");
  same("A 2019 review of women using heroin found 44.6% used it, but did not report death rates.");
  same("A 2021 review of pseudoephedrine in obese patients says it has addictive potential and can increase risks of heart and gut issues.");
  same("A 2023 review comparing oxycodone with other opioids says it has better brain penetration and longer dopamine release.");
  same("A 2025 case report of two young children found half-lives of 52.5 and 21.7 hours, compared to 20 to 30 hours in adults.");
  eq("A 2017 study of healthy subjects found it lasts 12 hours on average.", "In healthy subjects, it lasts 12 hours on average.");
  eq("A 2021 study of 40 patients found Xanax misuse was common.", "In 40 patients, Xanax misuse was common.");
  eq("A 2021 study of 40 patients found Most slept worse than before.", "In 40 patients, most slept worse than before.");
  eq("A 2025 review says in animals, opioid tolerance offers less protection against fentanyl's respiratory effects than for morphine or heroin.", "In animals, opioid tolerance offers less protection against fentanyl's respiratory effects than for morphine or heroin.");
  // what is known so far keeps its year
  eq("A 2019 critique paper found no study to date has shown statistically significant effects of microdosing on creativity.", "As of 2019, no study to date has shown statistically significant effects of microdosing on creativity.");
  eq("A 2024 review of treatments for ketamine use disorder says reports over the past decade consistently describe dependence.", "As of 2024, reports over the past decade consistently describe dependence.");
  eq("A review found no study to date has shown an effect.", "As of 2019, no study to date has shown an effect.", { kind: "review", year: 2019 });
  same("A review found no study to date has shown an effect.");
  eq("FRANK says there is no evidence it is addictive.", "There is no evidence it is addictive.");
  // left as written: a hedge, a description, a list, a rest that is no sentence, a sentence that names no source
  same("One small study of 11 healthy, active adults suggests caffeine's boost to exercise shrank over 20 days.");
  same("A 2024 historical review of ketamine describes the K-hole as a phenomenon with profound dissociation and hallucinations.");
  same("A 2017 review of forensic drug testing methods describes how these tests work for harm reduction.");
  same("The same review lists acute physical effects like high blood pressure, fast heart rate, lung fluid, and brain swelling.");
  same("A 2020 review of published literature found adverse effects of 5-MeO-DALT.");
  same("A 2015 review of scientific literature reported effects including euphoria and visual hallucinations.");
  same("A 2026 review found methoxphenidine relatively toxic, like ketamine.");
  same("A 2020 review of kava use and research found low liver damage risk.");
  same("A survey found little evidence of dependence on S. divinorum.");
  same("A study found significant increases in heart rate.");
  same("A study found evidence that it is addictive.");
  same("In a study of 107 people, meth raised the risk of heart muscle disease by 3.7 times in those under 45.");
  same("People who use 3-MeO-PCP report euphoria, empathy, dissociation, and hallucinations.");
  same("It shows up in urine for 1 to 3 days.");
  same("FRANK says so.");
  same("FRANK says to call an ambulance if symptoms occur.");
  same("A review says not known if some benzodiazepines carry more risk.");
  same("A review says ephedrine use linked to two-to-three times higher risk of heart and gut symptoms.");
  same("FRANK says mixing it with alcohol is dangerous. It also names new synthetic opioids and heroin as dangerous combinations.");
  eq("FRANK says people who use ketamine long-term report abdominal pain", "People who use ketamine long-term report abdominal pain");
  eq("FRANK says sniffing poppers increases blood flow, giving some people a head-rush and sense of euphoria.", "Sniffing poppers increases blood flow, giving some people a head-rush and sense of euphoria.");
  same("A case study found it.");
  same("This rests on 2 reviews and 1 official page.");
  // a part changes whole or not at all
  same("A 2024 review of khat's history and health impacts says chewing leaves gives stimulant effects. It notes risks like dental problems and dependence.");
  same("A 2022 narrative review of khat chewing says it increases blood pressure and heart rate. It also links chewing to dental caries and liver risks.");
  same("A 2022 review says oxycodone binds to mu receptors for pain relief. It cites earlier work showing it reaches the brain faster than morphine.");
  same("A 2023 narrative review of tianeptine's pharmacology says tolerance and dependence have been seen, and it cites an analysis of clinical trial data regarding potential for dependence at high doses.");
  same("The US label lists other effects like fatigue, amnesia, confusion, and euphoria. It says paradoxical reactions like aggression or hallucinations may occur.");
  // said twice changes nothing
  for (const t of ["Ketamine can be addictive.", "In healthy subjects, the mean half-life of LSD is 2.6 hours.", "In one reported case, abdominal pain improved after stopping ketamine", "As of 2019, no study to date has shown an effect."]) same(t);
  // the sentence test by itself
  for (const [t, want] of [["LSD is rapidly metabolized", true], ["kratom causes stimulant-like effects", true], ["adverse effects of 5-MeO-DALT", false], ["low liver damage risk", false],
    ["effects that are mild", false], ["people who use ketamine long-term report abdominal pain", false], ["people who use ketamine report abdominal pain", true], ["sleep was worse", true], ["most slept worse than before", true],
    ["LSD actions last 6 to 12 hours", true], ["alcohol tolerance means your body becomes used to it", true], ["reports over the past decade consistently describe dependence", true], ["dose-related increased risk", false], ["an anxiolytic effect in patients with anxiety linked to a life-threatening disease", false], ["side effects in people treated with MDMA", false],
    ["an elimination half-life of 2.9 to 5.5 hours in healthy patients, with less than 2% excreted unchanged", false], ["concerns for making it for trials, and other experts may find more limits", false],
    ["higher quit rates with a reduction plan, but the result was uncertain", false], ["similar quit rates for combination therapy and control groups", false],
    ["little to no evidence that any intervention helps people quit vaping", false], ["a survey where 34% of people who use synthetic cannabinoids met criteria for cannabis use disorder", false],
    ["from 2004 to 2024 found links to drug abuse, cardiac arrest, and respiratory arrest", false], ["of phenibut withdrawal patients found these effects", false],
    ["half-lives of 52.5 and 21.7 hours, compared to 20 to 30 hours in adults", false], ["preparations made from the seeds of plants", false],
    ["dizziness, sedation, and sleepiness were the most common adverse events", true], ["psychological interventions, including MET and CBT, lead to modest improvements", true],
    ["in animals, opioid tolerance offers less protection", true], ["K-cramps symptoms resolved with treatment", true], ["frequent exposure led to rapid tolerance in rats", true],
    ["patients rated themselves as more contented", true], ["inhalants lack a defined withdrawal syndrome", true], ["most urine assays do not screen for it", true], ["increased heart rate in users", false], ["the use of ketamine", false],
    ["euphoria when people use it", false], ["caffeine affects people differently based on size", true], ["a need to use more", false], ["heart muscle scarring increases as the time using meth gets longer", true]])
    assert.strictEqual(clause(t), want, t);
  return "plain selftest: ok (a body or a paper named first is taken off a sentence by rule; who was studied and the year of what is known so far stay; a hedge, a description, a list and a rest that is no sentence stay as written; a part changes whole or not at all)";
}

module.exports = { plainText, plainSentence, bodyNames, clause, selftest };

if (require.main === module && process.argv.includes("--selftest")) console.log(selftest());
