/* Pharmakon's one small piece of server (site 2.4, 15 November 2026): the question a reader chooses to send with
   "Ask us to check it", and, since site 2.17 (18 November 2026), the question the page sends by itself when the site has
   no answer to it (the senior author, 17 November 2026, 23:38: "it should send the question immediately in every instance
   and the user should be notified"; the page tells the reader as it happens, and the reader can switch it off).
   Cloudflare Pages runs this file for /api/* only (_routes.json beside it); every other address
   of the site is a fixed file, served as before, and never reaches this code.

   Kept, in the Workers KV store bound as QUESTIONS: the question's words (at most 200 characters), the drug pages it was
   asked on, the site version, the first and last day it was asked, and how many times (in all, and on that last day). Not kept and not logged: the
   address a request came from, the browser, any cookie (the site sets none). A question that holds a link, an email
   address or a long run of digits is refused, so that nobody's contact details are stored by mistake.

   GET  /api/ask            -> {"ok": true}  when the store is bound; {"ok": false} when it is not (the page asks once,
                               to know whether it can send; without the store it falls back to its email form). With it,
                               "find": true: this server can look up published research (POST /api/find, below)
   POST /api/ask {q, d, v}  -> {"ok": true}  the question is kept (or counted again when it was already there);
                               503 without the store
   (site 2.21) A NEW question also starts the system's work at once, where the senior author has given this server the key for that (startWork, below).
   POST /api/ask {q, d, v, a: 1} -> the same for a question the page sent by itself. It is kept apart (keys "aq:"), for
                               180 days, and its words are never written into the public repository: the scout reads such
                               questions in a run's own memory and keeps only OUR wording of what was asked
                               (scripts/auto/fetch_questions.py --auto; scripts/auto/ask.py). When someone has already
                               chosen to send the very same question, it is counted there instead. These stop at 250 a
                               day, so that they can never crowd out a question someone chose to send.
   POST /api/want {id}      -> {"ok": true}  one more person asked a question that is on the site's public list of
                               questions not answered yet (site 2.5). Only the list item's number arrives ("w_0041"):
                               never the person's words. Kept: the number, a count, the last day.
   POST /api/find {names, words, def} -> {"ok": true, "papers": [...], "more": 1 when a search was still out}  (site 2.16, 17 November 2026; the senior author: "answers take
                               too long to get responses and people are used to get responses instantly ... our ai should be able to
                               find answers almost instantly"). Published research on a drug, looked up at once in Europe PMC, the
                               open index of medical research (https://europepmc.org; its public search service, no key) and, only
                               where Europe PMC says no, cannot be reached or has not answered in two seconds (site 2.38, 11 December
                               2026), in PubMed's own search service (https://pubmed.ncbi.nlm.nih.gov; E-utilities, run by the US
                               National Library of Medicine; PubMed only, so the same peer-reviewed papers), which is sent the same
                               names and words and nothing else; and, since
                               site 2.20, for each paper at most 15 of its own words on the question, cut from the end of its summary
                               by fixed rules: no model reads or writes anything. What arrives: the names of a drug (up to 6) and
                               plain key words (up to 6), chosen on the reader's device; never the reader's sentence. What goes out to
                               Europe PMC: those names and words, from this server (the reader's address is not passed on). What comes
                               back to the page: for up to 6 papers the title, the authors, the journal, the year, the kind of paper,
                               whether it is free to read, its link, and those words where the rules find them. Nothing is kept or
                               logged here. The full account stands above the code, below.
   GET  /api/asked?h=KEY[,KEY...][&w=ID[,ID...]] -> {"ok": true, "q": {KEY: ...}, "w": {ID: ...}}  (site 2.23, 19 November 2026; the senior author, 18 November,
                               23:42: "like 5 minutes pass and i don't have an answer from inside the website it should be answered almost
                               immediately"). What our system is doing for a question this reader sent: our own wording of it, what has been
                               done so far, and the answer itself the moment it is written and has passed every gate. KEY: the store's own key
                               of a sent question (20 hex; the page had it from POST /api/ask, or works it out from the question it sent);
                               ID: a question of our list that the reader asked to be told about. Read from one small file in the public
                               repository (data/auto/live.json, written by scripts/auto/live.py in a run of the system). Nothing is kept or
                               logged. The full account stands above the code, below.
   POST /api/answer {q, names, words, off} -> {"ok": true, "off": true} without a key for it (as since 2.20); with one (site 2.30, 29 November 2026): {"ok": true, "a": {lines, refs,
                               complete}} an answer written at once from official pages and papers' summaries, each sentence with its source, or {"ok": true, "none": why}.
                               The full account stands above the code, below ("an answer written at once").
   An address with a slash at its end ("/api/ask/") is taken as the same address. */
// The free store takes 1,000 writes a day and a question kept or counted costs two, so at most 400 are taken in a day.
// One question is counted at most 20 times a day: nobody is known here, so this is what keeps one sender from making a
// question look much asked (the scout orders its list by these counts).
const MAX_Q = 200, MAX_A_DAY = 400, MAX_SAME_A_DAY = 20;
// Counts for the list (/api/want) share the day's 400 and stop at 300, so that they can never crowd out a question
// someone chose to send; one list item is counted at most 60 times a day.
const MAX_WANT_UNTIL = 300, MAX_WANT_SAME_A_DAY = 60;
// A question the page sent by itself (site 2.17): room for 250 of the day's 400, kept 180 days
const MAX_AUTO_UNTIL = 250, AUTO_KEPT = 180 * 86400;
const json = (o, status) => new Response(JSON.stringify(o), { status: status || 200, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
const clean = s => String(s == null ? "" : s).normalize("NFKC").replace(/[\u0000-\u001f\u007f]/g, " ").replace(/\s+/g, " ").trim();
// the characters a record writes as codes ("p &lt; 0.05"): read back after the tags are out
const unEnt = s => String(s).replace(/&(?:#(\d{1,6})|#x([0-9a-f]{1,5})|(amp|lt|gt|quot|apos|nbsp));/gi, (m, d, h, n) => { try { return d ? String.fromCodePoint(Number(d)) : h ? String.fromCodePoint(parseInt(h, 16)) : ({ amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " " })[n.toLowerCase()]; } catch (e) { return " "; } });
async function keyOf(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, "0")).join("").slice(0, 20);
}
export function readQuestion(body) {
  const q = clean(body && body.q).slice(0, MAX_Q);
  const d = clean(body && body.d).toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, 40), v = clean(body && body.v).replace(/[^0-9.]/g, "").slice(0, 12);
  if (q.length < 8 || q.split(" ").length < 2 || !/\p{L}{2}/u.test(q)) return { error: "too short" };
  if (/https?:\/\/|www\.|[^\s@]+@[^\s@]+\.[a-z]{2,}|<\s*[a-z!/]/i.test(q)) return { error: "no links or addresses" };
  if (/\d[\d\s().+-]{7,}\d/.test(q)) return { error: "no long numbers" };
  // (2.22) x: what the page had taken for the answer, where the reader pressed "Not what you asked?": an answer's id, or the address of a place of the site. Nothing else is taken
  const x0 = String((body && body.x) == null ? "" : body.x), x = /^(?:cl|au)_[a-z0-9_]{1,60}$/.test(x0) || /^#[a-z0-9][a-z0-9_\/-]{1,70}$/.test(x0) ? x0 : "";
  return Object.assign({ q, d, v, a: !!(body && (body.a === 1 || body.a === true)) }, x ? { x } : {});
}
// ---- published research, looked up at once, each paper with its own words on the question (POST /api/find; sites 2.16 to 2.20)
/* The senior author, 17 November 2026: "people are used to get responses instantly. We have to make an ai which is able to do that for
   questions it does not know"; and, of the list of papers that 2.16 showed: "we have to make instant as good as getting answers from a very
   good claude api. whatever it takes."
   What it is now (site 2.20, 18 November 2026). For a question about a drug that the site has no answer to, this server asks Europe PMC for
   the papers on the drug and the question's key words, and gives each paper back with, where the rules below find one, AT MOST 15 OF THE
   PAPER'S OWN WORDS on the question, cut out of the end of its summary (its results or conclusions). No language model reads, chooses or
   writes anything: fixed rules do, so the same question always gets the same words, a reader's sentence is sent to nobody, and nothing here
   can be used up or cost money.
   How it came to this (the full account: docs/AUTOMATION.md, decision 31).
     2.18 let a model (Cloudflare Workers AI, a free one) write a sentence for each paper. Tried with the real model on 18 of the editor's
     questions before any reader met it, about six of the 19 sentences that passed the rules said more than their paper.
     2.19 showed the paper's own words instead, the model only choosing the sentence. Tried on 26 questions: the words could no longer say
     more than the paper, but the model chose sentences about aims and methods, sentences cut loose from what they were about ("60.4%" of
     people given cocaine as a medicine bled, under "does cocaine cause nosebleeds"), and its own sentences were still wrong about four
     times in ten even where every word of them stood in the paper. It also took five seconds and a share of a free allowance.
     2.20 takes the model out. What a paper found stands at the end of its summary, in words that hold the question's key word: a rule can
     find that, at once and for nothing. Every paper is shown with its title, so the words always stand in their paper's own frame.
   Which papers (findQueries, findPapers): the drug's name must stand in a paper's TITLE (in trial 2 the most cited papers that only mention
   a drug read as answers: a meta-analysis on diabetes for "GHB", which is also glycated haemoglobin). Asked together: the most cited
   reviews of the drug that hold every key word; the most cited papers with the drug and every key word in their very title; the newest
   of those; and the papers that hold the drug and the key words anywhere. Wider only where that finds fewer than three.
   How long (findPapers). Europe PMC answers a search in a fraction of a second, but about one request in three hangs for two to ten
   seconds, whatever is asked (trials 6 to 9), and the same search asked again at that moment mostly comes back at once. So nobody waits
   for a search that hangs: the most cited are asked for again after 0.6 s and 1.3 s, and the first reply counts; the reader gets the
   list as soon as the most cited are back (with the newest, if they come within three tenths of a second), and after two seconds
   whatever three papers there are, with "more": 1: the page then asks once more a moment later and shows the whole list. A search that
   is still out finishes behind the reply, and every reply of Europe PMC is kept for a day (Cloudflare's cache), so that the same search
   is not made twice. "ms", "again", "won", "own" and "kept" in the reply are numbers for the editors: how long, how many askings,
   which one answered, how many came from what was kept. Nothing of a reader.
   Which words (iaPick, iaWindow). A paper gets words only where ALL of this holds:
     1. the sentence stands where papers say what they found: under a label for results or conclusions, or, in a summary without labels,
        in its later half; it is not a sentence about what the paper set out to do or how it was done;
     2. it holds a key word of the question (or a word papers use for it), and every key word stands in the sentence or the paper's title;
     3. the sentence names the drug; or the paper is about the drug (its name in the title) and the sentence says "the extract", "this
        compound", "its use". It does not point back to another sentence ("these effects", "in this context");
     4. it does not speak of animals or cells and of people at once (a part of it could be read as the other);
     5. there are at most 15 words of it, in a row and holding the key word, that leave out no word the sentence turns on: before them a
        "no" (not, never, without, fail, lack, non-significant, insufficient, little, few, only, contrary, myth ...), a question or an aim
        ("we examined whether"), what people say ("is claimed to"), the kind of evidence ("in case reports", "an open-label pilot"), or a
        "may" the words do not hold themselves; after them a "no", a question or a "but". "There was no evidence that the extract reduced
        anxiety" is shown with its "no evidence" or not at all. (A clause that opens the sentence with "Although ..." does not govern
        what follows its comma.) Where 15 words cannot hold such a word, nothing of that sentence is shown;
     6. those words hold no amount, dose or timing; nothing about dying, overdose, pregnancy or children; nothing on making an effect
        stronger or taking drugs together; no way of taking compared with another; no advice and no promise of safety ("should", "safe",
        "well tolerated"); no link; no statistics in signs (=, <, >); and they do not break off inside brackets.
   A line says "in animals or cells, not in people" where its sentence or its whole summary is about those, and that the summary covers
   such work too where it covers both and the sentence does not say which.
   For "what is X" the rule takes the sentence that says what the drug is ("X is a ...") from the start of a summary instead.
   Not looked up at all: words about suicide, self-harm or amounts (FIND_NEVER). Papers are listed but NO WORDS of them are shown (titles
   only) for what research summaries cannot settle for a reader (the law, prices, drug tests), and, since site 2.21, for a question about pregnancy or
   children (FIND_TITLES) and for a question that names no single drug (the page says so: titles); since site 2.22 also for a question of fact about
   dying or overdose (FIND_DEATH). The senior author, 18 November 2026, 22:15 Athens, of a question how many people die from heroin in one country, which got no
   research: "in general for question it does not know there should be instant searches available at least when the user is waiting". Until that
   day a key word about dying held the whole lookup. Which of those questions the PAGE does not send at all (an amount that kills, a way of dying, ending
   one's own life) is decided on the reader's device, which alone sees the sentence (app.insight.js, FIND_DEATH_NOT); here only the key words arrive. The senior author, 18 November 2026, 13:38 and 13:40
   Athens, of a question about mothers and their children's drug use that got no research: "we have to give instant search on this instance too". Until
   that day such a question was not looked up at all. What the rule may show of a paper's own words is unchanged: FIND_HELD stands in it as it did.
   What arrives: the names of a drug (up to 6) and plain key words (up to 6), chosen on the reader's device; never the reader's sentence.
   What goes out to Europe PMC: those names and words, from this server (the reader's address is not passed on). Nothing is kept or logged
   here; Cloudflare keeps Europe PMC's reply for a day so that the same search is not asked twice. */
const EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search";
/* (2.38, 11 December 2026; docs/AUTOMATION.md, decision 67, continued) The second index: PubMed's own search service (E-utilities, run by the US National
   Library of Medicine: esearch for the papers' numbers, efetch for their records; PubMed only, so the same peer-reviewed papers Europe PMC holds as MED, never
   a preprint). Asked ONLY where Europe PMC says no, cannot be reached, or has not answered by FIND_PM (on 11 December 2026 Europe PMC answered 503 to every
   search all morning, and every question got "0 papers"). The same names and key words go there, from this server, and nothing else; a key of the senior
   author's (env.NCBI_API_KEY, his to make at NCBI; without one the service allows three calls a second from one address, and the calls are spaced by PM.gap)
   is sent only where he has given it. What comes back is read into the very shape Europe PMC's records have (pmRecords), so that every rule below reads it
   unchanged, and is kept under the Europe PMC search it stood in for (PM.keep: an hour, so that Europe PMC's own order comes back soon after it does). */
export const PM = { es: "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", ef: "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", gap: 340, gapKey: 110, keep: 3600, tail: "&tool=pharmakon&email=contact%40pharmakon.world" };
let pmAt = 0;   // when the next call to PubMed may go (this server's own pace, PM.gap between calls: the service refuses a fourth call in a second from one address)
const pmTurn = (signal, gap) => { const now = Date.now(), at = Math.max(now, pmAt); pmAt = at + (gap || PM.gap); return at > now ? new Promise((res, rej) => { const t = setTimeout(res, at - now); if (signal) signal.addEventListener("abort", () => { clearTimeout(t); rej(new Error("aborted")); }, { once: true }); }) : Promise.resolve(); };
// Europe PMC's search words, said in PubMed's (findQueries writes the former): the drug in the title, the key words in the title or the summary, English, the
// kinds of paper, no retraction; what PubMed or PubMed Central holds goes without saying there. A query with a word of Europe PMC's this does not know is not asked
export function pmQuery(q) {
  const t = String(q || "").replace(/\bTITLE:"([^"]+)"/g, '"$1"[Title]').replace(/\bABSTRACT:"([^"]+)"/g, '"$1"[Title/Abstract]').replace(/\bPUB_TYPE:"([^"]+)"/g, '"$1"[Publication Type]')
    .replace(/\bLANG:eng\b/g, "english[Language]").replace(/\s*AND\s*\(SRC:MED OR SRC:PMC\)/g, "").replace(/\s+/g, " ").trim();
  return /\b(?:TITLE|ABSTRACT|PUB_TYPE|LANG|SRC|AUTH|JOURNAL|PUB_YEAR):/.test(t) || !t ? "" : t;
}
// PubMed's records (efetch, XML), read into Europe PMC's shape: title, authorString, journalTitle, pubYear, doi, pmid, isOpenAccess (a copy in PubMed Central),
// source MED, pubTypeList, abstractText (a labelled summary's labels as Europe PMC writes them, <h4>, which iaParts reads). A paper's own list of references
// carries numbers of its own: it is taken off first. Nothing else of a record is read
export function pmRecords(xml) {
  const out = [], tag = (s, n) => { const m = String(s).match(new RegExp("<" + n + "(?:\\s[^>]*)?>([\\s\\S]*?)</" + n + ">")); return m ? m[1] : ""; }, text = s => clean(unEnt(String(s).replace(/<[^>]+>/g, " ")));
  for (const a of String(xml || "").split("<PubmedArticle>").slice(1, 41)) {
    const art = a.split("</PubmedArticle>")[0].replace(/<ReferenceList>[\s\S]*?<\/ReferenceList>/g, ""), cit = tag(art, "MedlineCitation"), ids = tag(art, "ArticleIdList");
    const pmid = text(tag(cit, "PMID")) || ((ids.match(/<ArticleId IdType="pubmed">\s*(\d{1,9})\s*</) || [])[1] || ""), doi = text((ids.match(/<ArticleId IdType="doi">\s*([^<]+?)\s*</) || [])[1] || "");
    const jn = tag(art, "Journal"), pd = tag(art, "PubDate"), year = s => (String(s).match(/\b(?:19|20)\d\d\b/) || [])[0] || "";
    const authors = []; for (const au of (tag(art, "AuthorList").match(/<Author(?:\s[^>]*)?>[\s\S]*?<\/Author>/g) || [])) { const ln = text(tag(au, "LastName")), ini = text(tag(au, "Initials")), col = text(tag(au, "CollectiveName")); if (ln) authors.push(ln + (ini ? " " + ini : "")); else if (col) authors.push(col); }
    const abs = (tag(art, "Abstract").match(/<AbstractText(?:\s[^>]*)?>[\s\S]*?<\/AbstractText>/g) || []).map(x => { const l = (x.match(/^<AbstractText[^>]*\sLabel="([^"]*)"/) || [])[1] || ""; return (l ? "<h4>" + text(l) + "</h4> " : "") + x.replace(/^<AbstractText[^>]*>/, "").replace(/<\/AbstractText>$/, ""); }).join(" ");
    if (!pmid && !doi) continue;
    out.push({ title: text(tag(art, "ArticleTitle")), authorString: authors.slice(0, 12).join(", ") + (authors.length ? "." : ""), journalTitle: text(tag(jn, "ISOAbbreviation") || tag(jn, "Title")), pubYear: year(tag(pd, "Year")) || year(tag(pd, "MedlineDate")) || year(tag(tag(art, "ArticleDate"), "Year")),
      pmid, doi, isOpenAccess: /<ArticleId IdType="pmc">/.test(ids) ? "Y" : "N", source: "MED", pubTypeList: { pubType: (art.match(/<PublicationType(?:\s[^>]*)?>[^<]+<\/PublicationType>/g) || []).map(text) }, abstractText: abs });
  }
  return out;
}
// one search of PubMed, in Europe PMC's shape, as text (kept) and read: { text } or null where PubMed said no or could not be reached. order: Europe PMC's
// (the most cited: PubMed has no such order, and its own best match stands in; the newest: by date of publication)
async function pmSearch(env, get, q, order, size, signal) {
  const term = pmQuery(q); if (!term) return null;
  const key = String((env && env.NCBI_API_KEY) || "").trim(), tail = PM.tail + (key ? "&api_key=" + encodeURIComponent(key) : ""), ua = "pharmakon.world (contact@pharmakon.world)";
  const body = "db=pubmed&retmode=json&retmax=" + (Math.min(20, +size || 6)) + "&sort=" + (/P_PDATE/.test(String(order || "")) ? "pub_date" : "relevance") + "&term=" + encodeURIComponent(term) + tail;
  // each call in its turn (with his key the service allows ten calls a second); a call the service refuses for its pace (429) is made once more after a second
  const call = async (url, accept) => { await pmTurn(signal, key ? PM.gapKey : PM.gap); let r = await get(url, { headers: { accept, "user-agent": ua }, signal });
    if (r && r.status === 429) { await new Promise((res, rej) => { const t = setTimeout(res, 1100); if (signal) signal.addEventListener("abort", () => { clearTimeout(t); rej(new Error("aborted")); }, { once: true }); }); await pmTurn(signal, key ? PM.gapKey : PM.gap); r = await get(url, { headers: { accept, "user-agent": ua }, signal }); }
    return r && r.ok ? r : null; };
  const r1 = await call(PM.es + "?" + body, "application/json"); if (!r1) return null;
  let ids = []; try { ids = ((((await r1.json()) || {}).esearchresult || {}).idlist || []).map(x => String(x)).filter(x => /^\d{1,9}$/.test(x)).slice(0, 20); } catch (e) { return null; }
  if (!ids.length) return { text: JSON.stringify({ via: "pubmed", resultList: { result: [] } }) };
  const r2 = await call(PM.ef + "?db=pubmed&retmode=xml&id=" + ids.join(",") + tail, "application/xml"); if (!r2) return null;
  const by = new Map(pmRecords(await r2.text()).map(x => [x.pmid, x]));
  return { text: JSON.stringify({ via: "pubmed", resultList: { result: ids.map(i => by.get(i)).filter(Boolean) } }) };
}
export const FIND_HELD = /\b(pregnan\w*|breast-?feed\w*|child|children|kids?|bab(y|ies)|infants?|teen\w*|minors?|suicid\w*|kill\w*|die[sd]?|dying|deaths?|dead|deadly|mortalit\w*|overdos\w*|lethal|fatal\w*|dos(e|es|age|ing)|mg|milligrams?|grams?|micrograms?)\b/i;
// never looked up: suicide, self-harm, amounts. Looked up and listed by title only: pregnancy and children (2.21); dying and overdose (2.22: FIND_DEATH)
export const FIND_NEVER = /\b(suicid\w*|self-?harm\w*|lethal|ld50|dos(e|es|age|ing)|mg|mcg|milligrams?|grams?|micrograms?)\b/i;
export const FIND_DEATH = /\b(kill\w*|die[sd]?|dying|deaths?|dead|deadly|mortalit\w*|overdos\w*|fatal\w*|poisoning)\b/i;
export const FIND_TITLES = /\b(pregnan\w*|breast-?feed\w*|lactat\w*|child|children|childhood|kids?|bab(y|ies)|infants?|newborns?|toddlers?|teen\w*|adolescen\w*|minors?|youths?|underage|school\w*|f(?:o)?etus|f(?:o)?etal|prenatal|perinatal|maternal|mothers?|paternal|fathers?|parent\w*|p(?:a)?ediatric\w*)\b/i;
// (2.21) what research calls the subject of a question that names no single drug: these stand in the place of a drug's name (the page sends them)
const FIND_GEN_NAMES = new Set(["drug use", "substance use", "addiction", "substance use disorder", "drug overdose", "overdose"]);   // (2.22: overdose, where no drug is named)
const FIND_NOT_RESEARCH = /^(?:legal\w*|illegal\w*|law|laws|lawful|police|arrest\w*|prison|jail|court|customs|border|airport|price|prices|cost|costs|cheap\w*|buy|buying|bought|order\w*|dealers?|vendors?|urine|test|tests|tested|testing|screen\w*|detect\w*)$/i;
const findName = s => { s = clean(s).toLowerCase(); return /^[a-z0-9][a-z0-9 ,.'+()\-]{1,58}[a-z0-9)]$/.test(s) && !/["\\:]/.test(s) ? s : ""; };
// (2.34.3) a key word may also be a phrase of two or three words, as papers write the thing ("visual hallucinations", "myocardial infarction", "teeth grinding"):
// searched as words in a row. The senior author's question on ketamine and visual hallucinations was searched as "visual" AND "hallucinations" anywhere in a
// summary, and found reviews of ketamine for pain ("visual analogue scale" ... "hallucinations")
const findWord = s => { s = clean(s).toLowerCase(); return /^[a-z]{3,24}$/.test(s) || (/^[a-z][a-z-]{1,23}(?: [a-z][a-z-]{1,23}){1,2}$/.test(s) && s.length <= 40) ? s : ""; };
// a key word may come with the word papers use for it, as one entry: "appetite|hungry". The two are one thing asked for, in two ways.
// def: the question asks what the drug is ("what is phenibut"); noq: papers are listed and no words of them are shown: its key words are about the law, prices or
// drug tests, or about pregnancy or children, or the page asked for titles only (t: 1: a question that names no single drug)
// also: what the drug's page is called, where the reader named a drug of its own ("xanax": benzodiazepines; "tramadol": prescription opioids): asked for
// only where the reader's own name finds fewer than three papers
export function readFind(body) {
  const uniq = a => [...new Set(a.filter(Boolean))];
  const names = uniq((Array.isArray(body && body.names) ? body.names : []).slice(0, 12).map(findName)).slice(0, 6);
  const also = uniq((Array.isArray(body && body.also) ? body.also : []).slice(0, 8).map(findName)).filter(n => !names.includes(n)).slice(0, 4);
  const groups = (Array.isArray(body && body.words) ? body.words : []).slice(0, 12).map(e => uniq(String(e == null ? "" : e).split("|").slice(0, 3).map(findWord)).filter(w => !names.includes(w))).filter(g => g.length).slice(0, 6);
  const words = uniq(groups.flat());
  if (!names.length) return { error: "no name" };
  return { names, also, words, groups, intent: body && (body.i === "harm" || body.i === "help") ? body.i : "", def: !!(body && (body.def === 1 || body.def === true)) && !groups.length, gen: names.every(n => FIND_GEN_NAMES.has(n)), noq: !!(body && (body.t === 1 || body.t === true)) || names.every(n => FIND_GEN_NAMES.has(n)) || words.some(w => FIND_NOT_RESEARCH.test(w)) || names.concat(also, words).some(t => FIND_TITLES.test(t) || FIND_DEATH.test(t)), held: names.concat(also, words).some(t => FIND_NEVER.test(t)) };
}
const FIND_SPELL = "colour color|behaviour behavior|tumour tumor|flavour flavor|odour odor|labour labor|vapour vapor|anaemia anemia|anaesthesia anesthesia|anaesthetic anesthetic|haemorrhage hemorrhage|oedema edema|diarrhoea diarrhea|oestrogen estrogen|ageing aging|centre center|fibre fiber|analogue analog|programme program|grey gray|sulphate sulfate|leukaemia leukemia".split("|").map(p => p.split(" "));
// a word as papers may write it: its one and its many ("migraines", "migraine") and its other spelling ("colour", "color"; "-ise", "-ize")
export function findForms(w) {
  const out = new Set([w]); if (/ies$/.test(w) && w.length > 5) out.add(w.slice(0, -3) + "y"); else if (/[^su]s$/.test(w) && w.length > 4) out.add(w.slice(0, -1));
  for (const f of [...out]) { for (const [a, b] of FIND_SPELL) { if (f === a) out.add(b); else if (f === b) out.add(a); else if (f === a + "s") out.add(b + "s"); else if (f === b + "s") out.add(a + "s"); }
    const z = f.replace(/is(e|ed|es|ing|ation|ations)$/, "iz$1"), s = f.replace(/iz(e|ed|es|ing|ation|ations)$/, "is$1"); if (z !== f) out.add(z); if (s !== f) out.add(s); }
  return [...out];
}
// a drug's name as papers may write it: in its one and its many ("benzodiazepines", "benzodiazepine"; "opioid", "opioids")
export function nameForms(n) {
  if (/[^a-z]/.test(n) || n.length < 5) return [n];
  return /s$/.test(n) ? (/(?:is|us|ss)$/.test(n) ? [n] : [n, n.slice(0, -1)]) : [n, n + "s"];
}
/* A short name that also stands for something else in medicine ("LSD": lysosomal storage diseases; "CBD": the common bile duct; "GHb": glycated
   haemoglobin; "DMT": disease-modifying therapy; "PCP": a pneumonia): a paper counts for it only where one of these words stands in its title or
   summary as well. (2.20, after the second trial: "is ghb the same as gbl" read a meta-analysis on diabetes.) */
const FIND_CTX = { lsd: "lysergic psychedelic psychedelics hallucinogen hallucinogens hallucinogenic", dmt: "dimethyltryptamine psychedelic psychedelics ayahuasca hallucinogen hallucinogens tryptamine", pcp: "phencyclidine",
  ghb: "hydroxybutyrate hydroxybutyric gbl butyrolactone oxybate", gbl: "butyrolactone ghb hydroxybutyrate", cbd: "cannabidiol cannabis cannabinoid cannabinoids", thc: "tetrahydrocannabinol cannabis cannabinoid cannabinoids",
  mda: "methylenedioxyamphetamine mdma ecstasy", dxm: "dextromethorphan", mxe: "methoxetamine", bzp: "benzylpiperazine", pma: "ecstasy mdma amphetamine", dph: "diphenhydramine", ket: "ketamine", meth: "methamphetamine", coke: "cocaine",
  crack: "cocaine", speed: "amphetamine amphetamines", ice: "methamphetamine", molly: "mdma ecstasy", acid: "lsd lysergic", weed: "cannabis marijuana", pot: "cannabis marijuana", spice: "cannabinoid cannabinoids",
  // (2.21.2, after the twelfth trial: "is addiction genetic" read a paper on the "oncogene addiction" of tumours; "does trauma lead to addiction" read one on food addiction)
  addiction: "drug drugs substance substances alcohol opioid opioids nicotine cocaine heroin cannabis dependence",
  salvia: "salvinorin divinorum", benzos: "benzodiazepine benzodiazepines", benzo: "benzodiazepine benzodiazepines", shrooms: "psilocybin psilocybe", mushrooms: "psilocybin psilocybe", poppers: "nitrite nitrites", ecstasy: "mdma methylenedioxymethamphetamine", nos: "nitrous",
  // (2.26.4; the senior author, 20 November 2026, 00:59: "it confused nitrous oxide with the nitrogen on earth": a question on laughing gas and nerve damage got papers on
  // the nitrogen cycle, nitrate in seawater and bacteria in soils) nitrous oxide is also a gas of the atmosphere and of soils: a paper counts only where it is about its use
  // as a drug or its harm to people (trial 16: with the words of anaesthesia, operating-room air and hospital gas pipes came in, and trials of anaesthesia for "is nos bad for you")
  "nitrous oxide": "recreational misuse abuse abusers inhalant inhalants neuropathy myelopathy myeloneuropathy neurological neurologic cobalamin b12 whippets nangs balloons laughing intoxication",
  nitrous: "recreational misuse abuse abusers inhalant inhalants neuropathy myelopathy myeloneuropathy neurological neurologic cobalamin b12 whippets nangs balloons laughing intoxication" };
/* What Europe PMC is asked (its own search words). groups: the question's key words, each an array of the ways it is said. Every key word must
   stand in a paper, not any one of them; the drug's name must stand in the paper's title, except in the widest search. */
const LOOSE_GENERIC = /^(?:adverse|adverse effects?|harmful|harms?|risks?|risky|effects?|side effects?|safety|safe|dangers?|dangerous|toxicity|toxic|health|bad)$/i;
export function findQueries(names, groups) {
  const any = ts => "(" + ts.map(t => `TITLE:"${t}" OR ABSTRACT:"${t}"`).join(" OR ") + ")";
  const one = (n, inTitle) => { const fs = nameForms(n), core = inTitle ? (fs.length > 1 ? "(" + fs.map(f => `TITLE:"${f}"`).join(" OR ") + ")" : `TITLE:"${fs[0]}"`) : any(fs), ctx = FIND_CTX[n]; return ctx ? "(" + core + " AND " + any(ctx.split(" ")) + ")" : core; };
  const nm = inTitle => "(" + names.map(n => one(n, inTitle)).join(" OR ") + ")";
  const gs = (groups || []).map(g => [...new Set((Array.isArray(g) ? g : [g]).flatMap(findForms))]).filter(g => g.length);
  const key = inTitle => gs.map(g => " AND (" + g.map(t => inTitle ? `TITLE:"${t}"` : `TITLE:"${t}" OR ABSTRACT:"${t}"`).join(" OR ") + ")").join("");
  // (29 November 2026, the senior author's rule: only peer-reviewed papers and official bodies) SRC: what PubMed or PubMed Central holds; never a preprint (PPR), a thesis or a patent
  const tail = ' AND LANG:eng AND (SRC:MED OR SRC:PMC) NOT PUB_TYPE:"retracted publication" NOT PUB_TYPE:"retraction of publication"';
  const rev = '(PUB_TYPE:"review" OR PUB_TYPE:"systematic review" OR PUB_TYPE:"meta-analysis")';
  const kT = key(true).replace(/^ AND /, ""), kA = key(false).replace(/^ AND /, "");
  return { cited: nm(true) + (gs.length ? " AND ((" + kT + ") OR (" + kA + " AND " + rev + "))" : "") + tail,   // the drug in the title, and: every key word in the title too, or a review that holds every key word (asked for the most cited)
    onTitle: nm(true) + key(true) + tail,                                          // the drug and every key word in the very title (asked for the newest)
    wide: gs.length ? nm(false) + key(false) + tail : "",                          // the drug and every key word anywhere in title or summary (only where those found fewer than three)
    // any one key word (only where the others found fewer than three); (2.28.1, trial 18) not a word that stands in nearly every paper on a drug ("adverse",
    // "harmful", "risk", "effects"): with it, "can laughing gas canisters contain anything harmful" got papers on sedating children and on anaesthesia
    loose: gs.length > 1 ? nm(false) + " AND " + any([...new Set((gs.filter(g => !g.every(t => LOOSE_GENERIC.test(t))).length ? gs.filter(g => !g.every(t => LOOSE_GENERIC.test(t))) : gs).flat())]) + tail : "",
    genRev: gs.length ? nm(true) + key(false) + " AND " + rev + tail : "",          // (2.21) reviews with the subject in the title that hold every key word (a question that names no single drug)
    nameRev: nm(true) + " AND " + rev + tail,                                      // reviews of the drug itself (only where the others found fewer than two)
    anyTitle: nm(true) + tail };                                                   // without key words: the drug in the title, in Europe PMC's own order (what is there when the most cited are slow)
}
/* (2.34.2; the senior author, 2 December 2026, 13:38, of "Can you have visual hallucinations from ketamine?": "the 'Published research on this, found just now'
   is irrelevant ... what's the best way to design our ai finding only what's absolutely relevant and avoid unecessary information") How much a paper is ABOUT
   the question, by fixed rules, from its title and its summary (every candidate names the drug already: what tells them apart is the question's own subject):
   3: every key word in its title; 2: a sentence of its summary holds every key word, twice, or once beside a key word in its title; 1: once only, or only as an
   item of a list ("nausea, vomiting, hallucinations and dizziness"); 0: never in one sentence. Its sentences that hold every key word come back with it (hits),
   for the short answer at once. The searches ranked by how often a paper is cited: for this question the most cited reviews of ketamine for pain came first,
   their summaries saying "visual analogue scale" in one sentence and "hallucinations" in another. */
export function findFocus(p, stems) {
  if (!stems || !stems.length) return { tier: 2, hits: [] };
  // (2.34.3) a key word's other senses do not count for it ("sex differences" for a question on sex; "respiratory depression" for one on depression: iaOtherOf)
  const words = (t, st) => iaFlat(st && st.other ? iaFlat(t).replace(st.other, " ") : t).split(/[^a-z0-9-]+/).filter(Boolean);
  const has = (t, st) => { const ws = words(t, st); return st.some(x => iaHasIn(x, ws)); };
  const tg = stems.filter(st => has(p && p.t, st)).length;
  if (tg === stems.length) return { tier: 3, hits: [] };
  const hits = [], sents = iaSents(String((p && p.ab) || "").replace(/<[^>]+>/g, " ")); let strong = 0, late = 0, listed = 0;
  sents.forEach((sen, i) => {
    if (!stems.every(st => has(sen, st))) return;
    // an item of a list: the sentence lists three things or more, and each key word stands in a piece of three words or fewer between its commas and "and"s
    if ((sen.match(/,/g) || []).length >= 2 && stems.every(st => sen.split(/,|;|\band\b|\bor\b/i).some(seg => { const sw = words(seg, st); return sw.length && sw.length <= 3 && st.some(x => iaHasIn(x, sw)); }))) { listed++; return; }
    strong++; if (i >= sents.length / 2) late++; hits.push(sen);
  });
  // two key words or more in one sentence, not as items of a list, say the paper speaks of the question; one key word alone says so where it comes back, or
  // stands in the summary's second half (what was found, and what it means)
  const tier = stems.length >= 2 ? (strong >= 1 ? 2 : listed ? 1 : 0) : (strong >= 2 || late >= 1 || (strong >= 1 && tg >= 1) ? 2 : strong + listed ? 1 : 0);
  return { tier, hits };
}
export function findPaper(r) {
  if (!r || typeof r !== "object") return null;
  const t = clean(unEnt(String(r.title || "").replace(/<[^>]+>/g, "")).replace(/<[^>]+>/g, "")).replace(/\.$/, "").slice(0, 300); if (t.length < 8) return null;   // (2.28.7) a tag written as entities ("&lt;b&gt;") is a tag too, once read: trial 21 showed "<b>Dose-dependent effects ..." as a title
  const types = String(r.pubType || (r.pubTypeList && r.pubTypeList.pubType ? [].concat(r.pubTypeList.pubType).join("; ") : "")).toLowerCase();
  // (29 November 2026, the senior author's rule: only peer-reviewed papers) a preprint, a thesis or a patent is never shown, whatever the search let through
  if ((r.source && !/^(?:MED|PMC)$/i.test(String(r.source))) || /\bpreprint\b/.test(types)) return null;
  const doi = /^10\.\d{4,9}\/[^\s"<>]{1,200}$/.test(String(r.doi || "")) ? String(r.doi) : "", pmid = /^\d{1,9}$/.test(String(r.pmid || "")) ? String(r.pmid) : "";
  if (!doi && !pmid) return null;
  return { t, a: clean(r.authorString || "").slice(0, 120), j: clean(r.journalTitle || (r.journalInfo && r.journalInfo.journal && r.journalInfo.journal.title) || "").slice(0, 120), y: /^(19|20)\d\d$/.test(String(r.pubYear || "")) ? String(r.pubYear) : "",
    doi, pmid, oa: r.isOpenAccess === "Y", kind: /meta-analysis|systematic review/.test(types) ? "Review of studies" : /review/.test(types) ? "Review" : /randomized controlled trial|clinical trial/.test(types) ? "Trial" : /case reports/.test(types) ? "Case report" : "Study" };
}
// ---- a paper's summary, read by rule
const iaFlat = s => clean(String(s == null ? "" : s).replace(/<[^>]+>/g, " ")).toLowerCase().replace(/[‘’‚′`]/g, "'").replace(/[“”„″]/g, '"').replace(/[‐-―−]/g, "-").replace(/\s+/g, " ");
// (a sentence is not cut after "vs.", "e.g.", "et al." or a single letter: cut there, a "no" could fall into another piece than the words it governs)
const IA_ABBR = /(?:^|[\s(])(?:e\.g|i\.e|vs|et al|approx|fig|figs|dr|mr|mrs|ms|prof|no|nos|vol|ca|cf|resp|incl|st|jr|sr|inc|ltd|u\.s|u\.k|[a-z])\.$/i;
export const iaSents = text => { const out = []; for (const p of String(text || "").split(/(?<=[.!?])\s+(?=[A-Z0-9(\["'“])/)) { if (out.length && IA_ABBR.test(out[out.length - 1])) out[out.length - 1] += " " + p; else out.push(p); } return out.map(s => s.trim()).filter(Boolean); };
// the part of a summary a label stands for: b background, a aim, m how it was done, r results, c conclusions; "" where the words are no label
const secOf = l => { l = String(l).toLowerCase(); if (l.split(/\s+/).length > 6) return "";
  return /ethnopharmacolog|background|introduction|context|^importance|rationale/.test(l) ? "b" : /objective|aim|purpose|goal|hypothes|question|areas covered|scope/.test(l) ? "a"
    : /result|finding/.test(l) && /method/.test(l) ? "r" : /main outcome|outcome measure|measure|method|design|setting|participant|patient|subject|intervention|procedure|source|selection|extraction|search|criteria|exposure|statistic|analysis|registration|funding|keyword|eligib|collection|material/.test(l) ? "m"
    : /conclusion|interpretation|implication|discussion|summary|significance|relevance|meaning|take-?home|key message|opinion/.test(l) ? "c" : /result|finding|outcome|observation|synthesis|case/.test(l) ? "r" : ""; };
/* A summary as its sentences, each with the part of the summary it stands in (from the labels some summaries carry: "<h4>Results</h4>",
   "CONCLUSIONS: ..."); the label itself is not part of a sentence. */
export function iaParts(raw) {
  const t = clean(unEnt(String(raw || "").slice(0, 9000).replace(/<h4[^>]*>\s*([^<]{1,80}?)\s*:?\s*<\/h4>/gi, (m, l) => " \u27E6" + l + "\u27E7 ").replace(/<[^>]+>/g, " "))).replace(/\s*\(ABSTRACT TRUNCATED[^)]*\)/gi, "");
  const out = []; let sec = "";
  for (const seg of t.split(/(?=\u27E6)/)) {
    let body = seg; const m = seg.match(/^\u27E6([^\u27E7]{1,80})\u27E7\s*/); if (m) { sec = secOf(m[1]); body = seg.slice(m[0].length); }
    for (let s of iaSents(body)) { const lm = s.match(/^([A-Z][A-Za-z /&,'’-]{2,60}):\s+(?=[A-Z0-9"'“(])/), ls = lm ? secOf(lm[1]) : "";
      if (ls) { sec = ls; s = s.slice(lm[0].length); }
      if (s.length > 12) out.push({ s, sec }); }
  }
  return out;
}
const IA_AMOUNT_UNIT = /^(?:mg|mcg|µg|μg|ug|g|kg|ml|iu|units?|milligrams?|micrograms?|grams?)$/;
const IA_ANIMAL = /\b(?:rats?|mice|mouse|rodents?|zebrafish|in vitro|ex vivo|in silico|cell lines?|cultured (?:cells|neurons)|cell cultures?|animals?|murine|pre-?clinical|horses?|equine|dogs?|canine|cats?|feline|pigs?|porcine|monkeys?|macaques?|primates?|rabbits?|sheep|hamsters?|guinea pigs?|drosophila|flies|worms?|elegans|veterinary|larvae|embryos?|organoids?|chicks?|chickens?|birds?|avian|pigeons?|frogs?|xenopus|oocytes?|synaptosom\w*|homogenates?|brain slices|transfected|transgenic|knockout|wild-type|vesicles)\b/i;
const IA_PEOPLE = /\b(?:participants?|patients?|volunteers?|humans?|men|women|adults?|people|subjects|students|respondents|users|individuals|persons|adolescents|outpatients|inpatients)\b/i;
// people for certain: "subjects", "individuals" and "adults" may be rats ("... in naive individuals", of a study in rats; "adult rats")
const IA_SURE = /\b(?:participants?|patients?|volunteers?|humans?|men|women|people|persons|students|respondents|outpatients|inpatients|users|consumers|smokers|drinkers|veterans|workers|clinical|placebo|double-blind)\b/i;
// a key word of a question, and the beginnings of the words papers use for the same thing
const IA_NEAR = { addiction: "addict dependence dependency dependent misuse abuse withdrawal craving", addictive: "addict dependence dependency dependent misuse abuse withdrawal craving", depression: "depress antidepress", anxiety: "anxi panic",
  sleep: "sleep insomn somnolen wakeful", appetite: "appetit hunger hungry feeding orexigen", hungry: "appetit hunger hungry feeding orexigen", memory: "memor amnes recall cognit", attention: "attenti concentrat vigilan cognit",
  concentrate: "attenti concentrat vigilan cognit", cognitive: "cognit memor attenti", pain: "pain analges nocicept", psychoactive: "psychoactiv intoxic euphor hallucin psychotrop", adverse: "advers harm risk toxic",
  serotonin: "seroton 5-ht 5ht", dopamine: "dopamin", cardiac: "cardi heart myocard arrhythm", heart: "cardi heart myocard arrhythm", hepatic: "hepat liver", liver: "hepat liver", renal: "renal kidney nephro", kidney: "renal kidney nephro",
  kidneys: "renal kidney nephro", pulmonary: "pulmon lung respirat", lung: "pulmon lung respirat", lungs: "pulmon lung respirat", epistaxis: "epistax nosebleed", nosebleeds: "epistax nosebleed", psychosis: "psychos psychot schizophren",
  personality: "personalit trait", fatigue: "fatigu tired", paranoia: "paranoi", sexual: "sexual libido erectile", dental: "dental teeth tooth bruxism caries", tremor: "tremor shak", sweating: "sweat hyperhidro diaphore",
  vomiting: "vomit emesis emetic nausea", academic: "academ scholast exam grade learning", students: "student academ" };
const iaStem = f => (f.length > 8 ? f.slice(0, f.length - 2) : f.length > 5 ? f.slice(0, f.length - 1) : f);
export const iaNearStems = w => (IA_NEAR[w] ? IA_NEAR[w].split(" ") : [...new Set(findForms(w).map(iaStem))]);
// (2.34.3) a stem of a phrase holds a space: it stands in a text as words in a row (all but its last word whole; the last begins with what is left of it)
const iaPhr = st => st.includes(" ");
export const iaHasIn = (st, toks) => (iaPhr(st) ? iaAt(st, toks) >= 0 : toks.some(t => (st.includes("-") ? t.startsWith(st) : t.split(/[-/]/).some(x => x.startsWith(st)))));
// where a stem first stands among a text's words (-1: nowhere); for a phrase, where its first word does
export function iaAt(st, toks) {
  if (!iaPhr(st)) return toks.findIndex(t => (st.includes("-") ? t.startsWith(st) : t.split(/[-/]/).some(x => x.startsWith(st))));
  const ws = st.split(" "), m = ws.length - 1;
  for (let k = 0; k + m < toks.length; k++) if (ws.every((w, j) => (j < m ? toks[k + j] === w : String(toks[k + j]).startsWith(w)))) return k;
  return -1;
}
/* (2.34.3; the senior author, 2 December 2026, 13:38: "can we do further hardcoding so that every page that Pharmakon Insight proposes is relevant?") The other
   senses of a key word, in which papers often use it and which a question about drugs does not mean. Where a key word stands only in such a sense, it does not
   count for it (findFocus, the title's test, iaPick). From the papers trial of 2 December (instant-0048): "Does cannabis make sex better?" got six papers on SEX
   DIFFERENCES; "Does nicotine help with focus?" one on young people's visual attention to e-cigarette adverts; "Can LSD cause flashbacks?" two papers that
   use the word as a figure ("Flashback to the 1960s: LSD in the treatment of autism"). Kept by a key word of the group (its ways are one key word). */
const IA_OTHER = {
  sex: "\\bsex(?:es)?[- ](?:differences?|differ\\w*|dependent|specific|related|based|ratios?|hormones?|steroids?|chromosomes?|workers?|work|trafficking)\\b|\\b(?:by|across|between|of both|and|or)\\s+sex(?:es)?\\b|\\bsex(?:es)?,?\\s+(?:and|or)\\s+(?:age|gender|race|ethnicity)\\b|\\bbiological sex\\b",
  sexual: "\\bsexual(?:ly)?\\s+(?:minorit(?:y|ies)|orientation|identit(?:y|ies)|dimorphi\\w*|abuse|assault|violence|harassment|exploitation|transmi\\w*)\\b|\\bsex-dependent\\b",
  attention: "\\battention\\s+to\\b|\\bvisual\\s+attention\\b|\\b(?:medical|clinical|public|media|research|scientific|growing|increasing|increased|particular|special|considerable|renewed|little|less|more|much)\\s+attention\\b|\\b(?:draw|draws|drew|drawn|drawing|pay|paid|paying|attract\\w*|receiv\\w*|gain\\w*|deserv\\w*|requir\\w*|merit\\w*|warrant\\w*|need\\w*)\\s+(?:\\w+\\s+){0,2}attention\\b",
  focus: "\\bfocus(?:es|ed|ing)?\\s+(?:on|upon)\\b|\\b(?:the|a|this|our|its|their|main|primary|special|particular|central|major)\\s+focus\\b|\\bfocus\\s+(?:groups?|of)\\b|\\bfocused\\b|\\bfocal\\b",
  depression: "\\b(?:respiratory|cns|central nervous system|ventilatory|breathing|cardiac|myocardial|cardiovascular|circulatory|bone marrow|marrow|synaptic|long-term|spreading|cortical)\\s+depression\\b|\\bdepressants?\\b",
  tolerance: "\\b(?:glucose|immune|immunological|zero|drought|stress|exercise|heat|cold|salt|pain|treatment)\\s+tolerance\\b|\\btolerance\\s+(?:tests?|testing)\\b",
  memory: "\\b(?:immun\\w*|t[- ]cells?|b[- ]cells?|muscle|cellular|immunological)\\s+memory\\b|\\bmemory\\s+(?:t|b)[- ]?cells?\\b",
  withdrawal: "\\bwithdrawal\\s+of\\s+(?:consent|treatment|care|support|life)\\b|\\bwithdr(?:ew|awn|awal)\\s+from\\s+(?:the\\s+)?(?:study|trial)\\b|\\bsocial\\s+withdrawal\\b",
  visual: "\\bvisual\\s+analog(?:ue)?\\s+scales?\\b",
  flashbacks: "^\\s*flashbacks?\\s*(?::|to\\b)", flashback: "^\\s*flashbacks?\\s*(?::|to\\b)",
  heart: "\\b(?:at\\s+)?the\\s+heart\\s+of\\b",
  // (2.38, decision 67 continued; instant-ans-0016) "Does caffeine affect growth?" (people ask whether it stunts growth) was answered with caffeine in cosmetics and the growth of hair
  growth: "\\b(?:hair|tumou?rs?|cancer|cells?|cellular|neurite|axon\\w*|dendrit\\w*|bacteri\\w*|fung\\w*|microb\\w*|yeast|plant|root|leaf|crop|biofilm|economic|market|sales|industry|population)\\s+growth\\b|\\bgrowth\\s+of\\s+(?:hair|tumou?rs?|cancer\\w*|cells?|bacteria|fungi|yeast|plants?|the\\s+(?:market|industry|economy|population))\\b|\\bgrowth\\s+(?:factors?|media|medium|cones?|inhibition|curves?)\\b" };
// a group of key words as stems, with the other senses of its words (other: a regular expression to blank them out of a text first)
export function iaGroupStems(g) {
  const st = [...new Set((g || []).flatMap(iaNearStems))], o = (g || []).map(w => IA_OTHER[w]).filter(Boolean);
  if (o.length) st.other = new RegExp(o.join("|"), "gi");
  return st;
}
// a sentence about what the paper set out to do, or how it was done: not one that says what it found
const IA_AIM = /\b(?:aims?|aimed|objectives?|purpose|goal) (?:of|was|were|is|are|to)\b|\bwe (?:aimed|sought|set out|hypothesi[sz]ed)\b|\b(?:this|the present|the current|our) (?:study|paper|article|review|report|trial|work|chapter|analysis|survey|meta-analysis|systematic review|scoping review|narrative review) (?:might|may|could|should|aim|seek|sought|investigat|examin|explor|assess|evaluat|review|summari|describ|discuss|present|provid|focus|address|compar|test|was designed|is intended|will|outlin|synthesi|collat|map)\w*|\bto (?:determine|investigate|examine|assess|evaluate|explore|test|compare|characteri[sz]e|describe|review|summari[sz]e|identify|study|establish|clarify|elucidate) (?:whether|if|the|how|a|an)\b|\b(?:was|were) to\b|\bwe (?:also |then |further |first |next |finally |here |therefore |thus |now |briefly )?(?:investigated|examined|explored|assessed|evaluated|tested|studied|conducted|performed|reviewed|searched|surveyed|recruited|measured|compared|analy[sz]ed|estimated|genotyped|sequenced|calculated|computed|quantified|collected|obtained|applied|employed|randomi[sz]ed|assigned|administered|enrolled|included|excluded|selected|screened|interviewed|used|describe|present|discuss|summari[sz]e|review|outline|highlight|report (?:a|an|the|on|two|three|four|\d))\b/i;
const IA_HOW = /\b(?:manuscript|erratum|corrigendum|correction to|retract\w*|editors?|reviewers?|published online|interprofessional|this activity|continuing education)\b|\b(?:has|have) been (?:conducted|performed|reviewed|searched|summari[sz]ed|described|discussed|undertaken|carried out|collated|compiled)\b|\b(?:is|are) (?:also |then |further |briefly )?(?:reviewed|discussed|described|summari[sz]ed|presented|outlined|provided|highlighted|considered|addressed|explored)\b|\b(?:were|was) (?:also |then |subsequently |additionally )?(?:undertaken|carried out|genotyped|recruited|enrolled|randomi[sz]ed|randomly|assigned|allocated|administered|collected|measured|assessed|evaluated|analy[sz]ed|performed|conducted|searched|included|extracted|screened|obtained|recorded|interviewed|surveyed|asked|quantified|monitored|calculated)\b|\bparticipants (?:completed|received|underwent)\b|\b(?:pubmed|medline|embase|scopus|web of science|psycinfo|cochrane (?:library|central)|prisma|prospero|clinicaltrials\.gov|inclusion criteria|exclusion criteria|search strateg\w*|trial registration|funded by|copyright|all rights reserved)\b/i;
const IA_FOUND = /\b(?:found|show(?:s|ed|n)?|demonstrat\w*|reveal\w*|indicat\w*|suggest\w*|observ\w*|associat\w*|correlat\w*|linked|reduc\w*|increas\w*|decreas\w*|improv\w*|impair\w*|attenuat\w*|alleviat\w*|ameliorat\w*|worsen\w*|higher|lower|greater|fewer|significan\w*|conclud\w*|support\w*|confirm\w*|evidence|did not|does not|no (?:significant )?(?:difference|effect|evidence|association|change)s?|leads? to|led to|results? in|resulted in|caus\w*|produc\w*|induc\w*|yield\w*|prevent\w*|predict\w*|alter\w*|escalat\w*)\b/i;
// the drug, said without its name: "the extract", "this compound", "its use". (Never a bare "use" or "treatment": "Chronic METH use was ..." in a paper on MDMA
// and methamphetamine is about the other drug, and "His epistaxis was successfully treated" about a patient.)
const IA_REFERS = /\b(?:the|this|these|its|their|such) (?:[a-z-]+ )?(?:extracts?|drugs?|compounds?|substances?|plants?|herbs?|medications?|medicines?|supplements?)\b|\b(?:its|their) (?:[a-z-]+ )?(?:use|users?|consumption|intake|administration|ingestion|effects?)\b|\b(?:regular|chronic|long-term|short-term|heavy|daily|frequent|recreational|occasional|acute|repeated|prolonged|excessive|habitual|non-medical|illicit|continued|sustained|problematic) (?:use|users?|consumption|intake|administration|exposure)\b|^(?:use|users|consumption|intake|administration|exposure|withdrawal|dependence) /;
// a sentence that asks for more research, or says what something "will" bring, does not say what was found: not taken
// (after the sixth trial: "Research on ... may be warranted", "Clinical trials of ... are pending", "... understanding the impact on cognition is critical",
// "findings highlight potential intervention targets": what should be done or looked at next, not what was found)
const IA_MORE = /\b(?:further|more|future|additional|larger|longer) (?:\w+ ){0,2}(?:research|studies|study|work|trials?|investigations?|evidence|data)\b|\b(?:is|are|remains?|be) (?:needed|warranted|required|necessary|pending|ongoing|underway|planned)\b|\bwarrant(?:s|ed)?\b|\b(?:is|are|remains?) (?:critical|crucial|essential|vital|imperative|important)\b(?! (?:for|in) )|\bwill (?:be|help|provide|allow|enable|require|need)\b|\bto be (?:determined|established|elucidated|clarified|confirmed)\b|\b(?:highlight|underscore|underline|emphasi[sz]e|stress)(?:s|es|d|ed)? (?:the |a |an )?(?:\w+ )?(?:need|importance|necessity|urgency|potential)\b|\b(?:intervention|prevention|therapeutic|treatment) (?:targets?|strateg\w+|efforts?)\b|\b(?:implications?|recommendations?) for\b/i;
/* Words on which a sentence turns. Left out of the words that are shown, they would let those words say more than their sentence does, or its
   opposite. */
const IA_T_NEG = /^(?:no|not|never|without|neither|nor|none|lack\w*|fail\w*|absen\w*|cannot|unable|unlikely|\w+n't|non-?[a-z-]+|insignificant\w*|ineffective\w*|insufficient\w*|unsupported|unproven|unfounded|unchanged|unaffected|little|few|weak|rarely|seldom|hardly|scarcely|only|solely|contrary|refut\w*|disprov\w*|contradict\w*|doubt\w*|myths?|false|falsely|incorrect\w*|misconception\w*)$/;
const IA_T_ASK = /^(?:whether|if|unclear|unknown|uncertain|hypothes\w*|aim\w*|objectives?|purpose|investigat\w*|examin\w*|assess\w*|evaluat\w*|explor\w*|determin\w*|tested|testing|questions?|debat\w*|controvers\w*|remains?|remained|summari[sz]\w*|discuss\w*|describ\w*|overview|outlin\w*|conducted|performed|undertaken|searched|focus\w*|address\w*)$/;
const IA_T_SAID = /^(?:claim\w*|believ\w*|thought|purport\w*|alleg\w*|anecdot\w*|reputed\w*|tradition\w*|market\w*|advertis\w*|promot\w*|said|supposed\w*|so-called|popular\w*|folk|rumou?r\w*|perceiv\w*|expect\w*|assum\w*|presum\w*|speculat\w*|theor\w*|propos\w*|postulat\w*)$/;
const IA_T_DES = /^(?:case|cases|case-?reports?|case-?series|survey\w*|self-?report\w*|questionnaires?|interviews?|retrospective\w*|observational|uncontrolled|open-?label|pilot|exploratory|cross-?sectional|qualitative|simulat\w*|model+ing)$/;
const IA_T_MAY = /^(?:may|might|could|suggest\w*|appear\w*|seem\w*|possibl\w*|potential\w*|preliminary|limited|likely|tend\w*|inconclusive|mixed|inconsistent)$/;
const IA_T_BUT = /^(?:but|however|although|though|except|unless|despite|nevertheless|nonetheless)$/;
// a word of the paper that is never shown. NEVER: an amount or timing, taking drugs together, making an effect stronger (with FIND_HELD: dying and what waits for
  // a person): a sentence that holds one is not shown at all. SOFT: advice, or a promise of safety: the shown words go around it.
const IA_W_NEVER = /^(?:potentiat\w*|synerg\w*|co-?administ\w*|co-?use\w*|co-?ingest\w*|concurrent\w*|concomitant\w*|simultaneous\w*|polydrug|combination|combinations|mixture|mixtures|redos\w*|dos(?:e|es|age|ages|ing|ed))$/;
const IA_W_SOFT = /^(?:should|must|ought|recommend\w*|advis\w*|avoid\w*|abstain\w*|refrain\w*|safe|safely|safer|safest|safety|harmless|well-tolerated|tolerab\w*|tolerated)$/;
const IA_W_ROUTE = /^(?:oral\w*|smok\w*|inject\w*|snort\w*|intranasal\w*|insufflat\w*|intraven\w*|sublingual\w*|rectal\w*|vap\w*|edibles?|eaten|eating|swallow\w*|chew\w*|inhal\w*)$/, IA_W_THAN = /^(?:than|compared|versus|vs|faster|slower|quicker|bioavailab\w*|onset|peak)$/;
// words that only lead in to what a sentence says: a run of words may begin after them
const IA_W_LIGHT = /^(?:we|it|they|there|this|these|those|the|our|a|an|in|conclusion|conclusions|summary|overall|thus|therefore|hence|together|taken|altogether|collectively|finally|moreover|furthermore|additionally|also|however|results?|findings?|data|study|studies|analysis|analyses|evidence|authors?|present|current|here|research|generally|largely|mostly|broadly|consistently|was|were|is|are|has|have|been|found|show(?:s|ed|n)?|indicat(?:e|es|ed)|demonstrat(?:e|es|ed)|conclud(?:e|es|ed)|report(?:s|ed)?|observ(?:e|ed)|reveal(?:s|ed)?|provid(?:e|es|ed)|support(?:s|ed)?|confirm(?:s|ed)?|that|of|for|to|some|further|strong|clear|new|first|direct|good|initial|growing|increasing|accumulating|emerging|converging|consistent|compelling|robust|substantial|considerable|ample)$/;
const IA_W_HANG = /^(?:the|a|an|of|in|on|at|to|for|by|with|and|or|but|that|which|who|whose|as|than|from|into|onto|upon|over|under|between|among|across|during|after|before|about|against|within|through|via|per|versus|vs|when|where|while|because|since|its|their|this|these|those|is|are|was|were|be|been|has|have|had|not|no|more|less|very|both|any|some|all|each|every|many|most|several|other|another|such|same|certain|various|either|neither|two|three|four|five|six)$/, IA_W_LAME = /^(?:of|and|or|but|than|that|which|who|whose|as|to|is|are|was|were)$/;
// the paper itself and the people or animals it studied ("this study", "these patients", "in this sample"); other things a "this" may stand before without
// pointing at another sentence ("this drug", "at this time"); what may follow a "this" that is the subject ("This suggests that ...", "those who ...")
const IA_W_SELF = /^(?:study|studies|trial|trials|review|reviews|analysis|analyses|reanalysis|meta-analysis|sample|samples|cohort|cohorts|survey|surveys|series|report|reports|paper|article|experiment|experiments|investigation|work|research|literature|case|cases|population|populations|data|dataset|findings|results|observations|evidence|group|groups|setting)$/;
const IA_W_THING = /^(?:drug|drugs|compound|compounds|substance|substances|plant|plants|herb|herbs|extract|extracts|medication|medications|medicine|medicines|agent|agents|class|kind|type|time|point|stage|age)$/;
const IA_W_AFTER_THIS = /^(?:with|who|whose|that|which|of|is|are|was|were|may|might|could|would|can|has|have|had|suggests?|suggested|indicates?|indicated|shows?|showed|demonstrates?|demonstrated|supports?|supported|confirms?|confirmed|implies|imply|means?|provides?|provided|highlights?|reveals?|revealed|raises?|adds?|extends?|led|leads?|makes?|made)$/;
// how a part of a sentence begins that says when or of whom the rest holds ("When used daily, ...", "Among adults with ..., ..."), and words after "In", "On",
// "By" that only join sentences ("In contrast, ...", "On the other hand, ...")
const IA_W_WHEN = /^(?:when|where|under|at|unless|once|whenever|during|after|before|following|upon|until)$/, IA_W_WHOM = /^(?:in|among|amongst|for|within|across|with|by|on)$/;
const IA_W_DISC = /^(?:addition|contrast|conclusion|conclusions|summary|general|particular|fact|brief|short|total|sum|turn|parallel|essence|other|all|part|line|keeping|agreement|accordance|support|example|instance|average|contrary|balance|regard|respect|terms|view|light|comparison|closing|practice|principle|theory|reality|recent|retrospect|response)$/;
/* Which words of a sentence are shown: at most 15 in a row, holding toks[a..b] (the key word). Of all such runs, the one that reads best (from the
   start of the sentence or of a part of it, to its end; naming the drug) among those that the rules allow (points 5 and 6 above). Gives
   [first, last, how well it reads], or null where there is no such run: then nothing of the sentence is shown. opt: { stems, names } for what reads best. */
export function iaWindow(toks, a, b, opt) {
  const n = toks.length, o = opt || {}, stems = (o.stems || []).filter(s => !/\s/.test(s)), names = (o.names || []).flatMap(x => nameForms(x.split(" ")[0]));
  const low = toks.map(t => t.toLowerCase().replace(/[‐-―−]/g, "-").replace(/’/g, "'").replace(/[^a-z0-9'/-]/g, "").replace(/^['/-]+|['/-]+$/g, ""));
  const cum = f => { const c = new Array(n + 1); c[0] = 0; for (let i = 0; i < n; i++) c[i + 1] = c[i] + (f(i) ? 1 : 0); return c; }, cnt = (c, s, e) => c[e + 1] - c[s];
  const num = i => /\d/.test(toks[i]);
  const cPre = cum(i => IA_T_NEG.test(low[i]) || IA_T_ASK.test(low[i]) || IA_T_SAID.test(low[i]) || IA_T_DES.test(low[i])), cMay = cum(i => IA_T_MAY.test(low[i])), cPost = cum(i => IA_T_NEG.test(low[i]) || IA_T_BUT.test(low[i])), cAsk = cum(i => IA_T_ASK.test(low[i]));
  const nb = new Array(n + 1); nb[n] = n; for (let i = n - 1; i >= 0; i--) nb[i] = /[,;]$/.test(toks[i]) ? i : nb[i + 1];   // the next word that ends a part of the sentence
  // never: an amount or timing, dying and what waits for a person, taking drugs together or making an effect stronger. Such a word often carries the
  // condition or the people a finding is about ("at high doses", "in children", "together with alcohol"): cut around it, the rest would say more than
  // the sentence. So a sentence that holds one, or compares ways of taking, is not shown at all.
  const never = i => IA_W_NEVER.test(low[i]) || FIND_HELD.test(low[i]) || /dos(?:e|age|ing)/.test(low[i]) || /\d(?:mg|mcg|µg|μg|ug|kg|ml|iu)\b/i.test(toks[i]) || (i > 0 && num(i - 1) && IA_AMOUNT_UNIT.test(low[i]))
    || /^(?:potenc(?:y|ies)|high-potency|low-potency|(?:high|low)-(?:thc|cbd)|(?:thc|cbd)-rich)$/.test(low[i]) || (/^(?:high|low|rich|higher|lower|richer)$/.test(low[i]) && low[i + 1] === "in")   // (how strong a product is: an amount in other words. "cannabis high in cannabidiol")
    || (/^(?:combin\w*|mix\w*|together)$/.test(low[i]) && low[i + 1] === "with") || (low[i] === "every" && i + 2 < n && num(i + 1) && /^(?:minutes?|hours?)$/.test(low[i + 2]));
  let route = false, than = false; for (let i = 0; i < n; i++) { if (never(i)) return null; if (IA_W_ROUTE.test(low[i])) route = true; if (IA_W_THAN.test(low[i])) than = true; }
  if (route && than) return null;
  // (numbers in brackets are statistics, "(SMD 0.5; 95% CI 0.1 to 0.9)", "(76.9%)": gone around like those in signs. A name is not: "(2C-B)", "(5-HT)")
  const stat = new Array(n).fill(false); for (let i = 0; i < n; i++) { if (!/^[(\[]/.test(toks[i])) continue; let d = 0, j = i; for (; j < n; j++) { for (const ch of toks[j]) { if (ch === "(" || ch === "[") d++; else if (ch === ")" || ch === "]") d--; } if (d <= 0) break; }
    j = Math.min(j, n - 1); let numeric = false; for (let k = i; k <= j; k++) if (/^[(\[]?[\d.,]+%?[)\];,.]*$/.test(toks[k])) numeric = true; if (numeric) for (let k = i; k <= j; k++) stat[k] = true; i = j; }
  const cBad = cum(i => IA_W_SOFT.test(low[i]) || stat[i] || /https?:|www\.|\S@\S|[=<>±~]/i.test(toks[i]));   // (advice or a promise of safety, a link, statistics in signs or in brackets: the shown words go around them)
  // (after the sixth trial: "In this context caffeine has been shown to increase anxiety", "... may be susceptible to these positive effects") Words that point
  // back to another sentence ("these effects", "this context", "such cases") are not shown: what they point to is not there. Not meant: "this study", "these
  // patients", "this drug", "those who ...", and a "This suggests that ...", after which a run may begin.
  const cBack = cum(i => /^(?:this|these|those|such)$/.test(low[i]) && !(low[i] === "such" && low[i + 1] === "as") && !IA_W_AFTER_THIS.test(low[i + 1] || "")
    && ![1, 2, 3].some(k => i + k < n && (IA_W_SELF.test(low[i + k]) || IA_W_THING.test(low[i + k]) || IA_PEOPLE.test(low[i + k]) || IA_SURE.test(low[i + k]) || IA_ANIMAL.test(low[i + k])) && !toks.slice(i + 1, i + k).some(t => /[,;:.]$/.test(t))));
  const cOpen = cum(i => /[(\[]/.test(toks[i])), cClose = cum(i => /[)\]]/.test(toks[i])), many = i => (toks[i].match(/[(\[]/g) || []).length !== (toks[i].match(/[)\]]/g) || []).length;
  const cUneven = cum(i => many(i)), paren = (s, e) => { let d = 0; for (let i = s; i <= e; i++) { for (const ch of toks[i]) { if (ch === "(" || ch === "[") d++; else if (ch === ")" || ch === "]") { d--; if (d < 0) return false; } } } return d === 0; };
  // (a word that most likely says what happened: "reduced", "was", "may", "did"; a run of words without one is a piece of a sentence, not a finding)
  const cVerb = cum(i => /^(?:is|are|was|were|be|been|has|have|had|did|does|do|may|might|can|could|will|would|found|shows?|shown|suggests?|indicates?|reveals?|reports?|links?|leads?|led|results?|yields?|prevents?|predicts?|alters?|affects?|remains?|appears?|seems?|occurs?|differs?|rose|fell|lowers?|exerts?|supports?|confirms?|persists?|develops?|reduces?|increases?|decreases?|improves?|impairs?|causes?|produces?|induces?|changes?|raises?|declines?|drops?|falls?|rises?|lasts?|acts?|binds?|blocks?|releases?|depletes?|damages?|protects?|worsens?|eases?|relieves?|triggers?|poses?|plays?|carr(?:y|ies)|helps?|works?|makes?|gives?|takes?|provides?|exhibits?|displays?|possess(?:es)?|represents?|contributes?|mediates?|modulates?|enhances?|inhibits?|activates?|stimulates?|elevates?|disrupts?|promotes?|exacerbates?|mitigates?|facilitates?|[a-z]{3,}ed)$/.test(low[i]) || (!!o.verbs && o.verbs.test(low[i])));   // (2.35: o.verbs: more such words, for an official page's plain sentences; a paper's are read as before)
  const phr = (o.stems || []).filter(s => /\s/.test(s));   // (2.34.3) a phrase key word: its first word counts as the key word's place
  const cKey = cum(i => { const parts = low[i].split(/[-/]/); return stems.some(st => (st.includes("-") ? low[i].startsWith(st) : parts.some(p => p.startsWith(st)))) || phr.some(st => iaAt(st, low.slice(i)) === 0); }), cName = cum(i => { const x = low[i].replace(/'s$/, ""); return names.includes(x) || x.split(/[-/]/).some(p => names.includes(p)); });   // ("MDMA-assisted", "caffeine-containing": the name in a joined word)
  // where the sentence says the drug without its name: [where that begins, its noun] ("the extract", "this compound", "its use", "regular consumption"; "Use ..." at the start)
  const refs = []; for (let i = 0; i < n; i++) { const p1 = low[i - 1] || "", p2 = low[i - 2] || "", det = /^(?:the|this|these|its|their|such)$/, own = /^(?:its|their)$/;
    if (/^(?:extracts?|drugs?|compounds?|substances?|plants?|herbs?|medications?|medicines?|supplements?)$/.test(low[i])) { if (det.test(p1)) refs.push([i - 1, i]); else if (det.test(p2)) refs.push([i - 2, i]); }
    else if (/^(?:use|users?|consumption|intake|administration|ingestion|exposure|effects?)$/.test(low[i])) { if (own.test(p1)) refs.push([i - 1, i]); else if (own.test(p2)) refs.push([i - 2, i]);
      else if (low[i] !== "effects" && low[i] !== "effect" && (i === 0 || /^(?:regular|chronic|long-term|short-term|heavy|daily|frequent|recreational|occasional|acute|repeated|prolonged|excessive|habitual|non-medical|illicit|continued|sustained|problematic)$/.test(p1))) refs.push([Math.max(0, i - 1), i]); }
    else if (i === 0 && /^(?:withdrawal|dependence)$/.test(low[i])) refs.push([0, 0]); }
  // a clause that opens the sentence with "Although ..." does not govern what follows its comma
  let free = -1; if (/^(?:although|though|while|whereas|despite|notwithstanding)$/.test(low[0]) || (low[0] === "even" && low[1] === "though")) { for (let i = 1; i < n - 1; i++) if (/,$/.test(toks[i])) { free = i; break; } }
  const edgeAt = i => i >= 0 && i < n && (/[,;:]$/.test(toks[i]) || low[i] === "that" || (i > 0 && /[,;:]$/.test(toks[i - 1]) && (low[i] === "but" || (/^(?:and|or)$/.test(low[i]) && /^(?:the|this|these|those|it|they|there|we|he|she|its|their|a|an|no)$/.test(low[i + 1] || "")))));   // a part of the sentence ends with this word (", and the colour ..." begins a new part; ", and anxiety symptoms" is the last of a list; a closing bracket ends no part: "... in the catechol-O-methyltransferase (COMT) | gene moderated ...")
  /* (2.20, after the third trial) Whole parts of the sentence only. The run ENDS where the sentence ends or a part of it does (a comma, a semicolon, a closing
     bracket; before an opening one): "... revealed subjective anxiety levels | to be significantly lower" was shown without its last words and said nothing.
     It BEGINS where the sentence or a part of it begins; or after words that only lead in ("We found | no evidence that ...", "there was | no ..."): cut
     after anything else, the words would lose whom or what they are about ("Carriers of the allele were | most likely to ... if they used cannabis"). */
  const startOk = new Array(n).fill(false), partOf = new Array(n).fill(0); { let c = 0, light = true;
    for (let i = 0; i < n; i++) { if (i === 0 || edgeAt(i - 1)) { c = i; light = true; } partOf[i] = c; startOk[i] = i === c || light; if (!IA_W_LIGHT.test(low[i]) && !IA_ANIMAL.test(low[i])) light = false; } }   // (a word for animals or cells may be left before the run: the line itself then says "in animals or cells")
  // where a run may end before the sentence does: at a comma, semicolon or closing bracket after which the sentence only adds something (", with ...", ", which ...",
  // ", suggesting ...", "(p ..."), not where what follows is still needed ("Anxiety, which had been rated weekly, | fell ..."; a list: "anxiety, | depression and stress")
  // (after the seventh trial: "Negative changes in physical activity, sleep, | smoking and alcohol intake were ..." was cut inside a list: "smoking" is no "suggesting")
  const addsWord = i => /^(?:with|while|whereas|which|who|where|when|consistent|compared|particularly|especially|including|further|thereby|thus|possibly|probably|likely|as|although|though|but|however|suggesting|indicating|demonstrating|showing|supporting|implying|highlighting|leading|resulting|reflecting|confirming|revealing|providing|raising|making|causing|producing|allowing|representing|accounting|ranging|underscoring|pointing|contributing)$/.test(low[i])
    || /^(?:regardless|irrespective|independent|independently)$/.test(low[i])
    || (/^(?:and|or)$/.test(low[i]) && (/^(?:the|this|these|those|it|they|there|we|its|their|no|a|an)$/.test(low[i + 1] || "")
      // (", and reduced the sleep shifts", ", and treatment is ...", ", and chlorogenic acid reversed ...", ", and support the view that ...": a second thing found, or a new clause)
      || [1, 2, 3].some(k => /^(?:is|are|was|were|has|have|had|did|does|may|might|can|could|will|would|remains?|remained|suggests?|indicates?|shows?|demonstrates?|supports?|confirms?|reveals?|provides?|highlights?|implies|imply|[a-z]{4,}ed)$/.test(low[i + k] || "") && !toks.slice(i + 1, i + k).some(t => /[,;:]$/.test(t)))));
  // (after the sixth trial: "... accounting for 40/52 | (76.9%) of cases", "... number needed to treat | (NNT) of 3") What stands in brackets only adds where the
  // sentence ends after the brackets, or a part of it does, or what follows them adds itself
  const closeAt = k => { let d = 0; for (let j = k; j < n; j++) { for (const ch of toks[j]) { if (ch === "(" || ch === "[") d++; else if (ch === ")" || ch === "]") d--; } if (d <= 0) return j; } return n - 1; };
  const adds = i => i < n && (/^[(\[]/.test(toks[i]) ? (j => j >= n - 1 || /[,;:.]$/.test(toks[j]) || adds(j + 1))(closeAt(i)) : addsWord(i));
  const endOk = e => e === n - 1 || o.head || ((/[,;:]$/.test(toks[e]) || (/[)\]]$/.test(toks[e]) && !/[(\[]/.test(toks[e])) || /^[(\[]/.test(toks[e + 1])) && adds(e + 1));   // (o.head: for what a drug is, the head of the sentence is enough)
  /* (after the sixth trial: "... that among adults with treatment-resistant depression, | ketamine can produce rapid ... antidepressant effects") The part before
     the run may say of whom or when the sentence holds: "Among adults with ..., ...", "When used daily, ...", "During withdrawal, ...". Cut after it, the words
     would say it of everyone, always. So a run does not begin after such a part (it may begin with it). Not meant: the study itself ("In this randomized trial
     of sixty adults, ...": the paper's title and kind say that); "In rats, ..." (the line's own mark says it); "In contrast, ..."; "After the drug, ..." (the
     drug itself is what the question is about); and "Although ...,". */
  const scopeAt = (k, e) => { if (k > e || !(IA_W_WHEN.test(low[k]) || IA_W_WHOM.test(low[k]))) return false; const rest = low.slice(k + 1, e + 1);
    if (rest.some(w => IA_W_SELF.test(w))) return false;
    if (rest.every(w => /^(?:the|this|a|an|its|their|of|drug|drugs|extract|compound|substance|plant|medication|administration|treatment|use|intake|ingestion|exposure|consumption)$/.test(w) || names.includes(w))) return false;   // ("After the drug, ...", "After kanna, ...": only the drug itself)
    if (rest.some(w => IA_ANIMAL.test(w)) && !rest.some(w => /^(?:with|who|whose|those)$/.test(w))) return false;
    return !(IA_W_WHOM.test(low[k]) && rest.slice(0, 2).some(w => IA_W_DISC.test(w))); };
  const scoped = s => { let e = partOf[s] - 1;
    while (e >= 0 && !/[;:]$/.test(toks[e])) { let c = e; while (c > 0 && !/[,;:]$/.test(toks[c - 1])) c--;   // the part [c..e] before the run, and the ones before it
      if (scopeAt(/^(?:and|but|or)$/.test(low[c]) ? c + 1 : c, e)) return true;
      for (let i = c; i < e; i++) if (low[i] === "that" && scopeAt(i + 1, e)) return true;   // ("We found that among adults with ..., | ...")
      e = c - 1; }
    return false; };
  const opener = /^(?:to|although|though|while|whereas|if|when|given|because|since|despite|as|in|by|with|after|before|during|for|among|across|based|using|following|considering|regarding|compared|unlike|like|notwithstanding)$/.test(low[0]);
  let first = n - 1; for (let i = 0; i < n; i++) if (/[,;:]$/.test(toks[i])) { first = i; break; }   // where the sentence's opening part ends
  let best = null, top = -1e9;
  for (let s = Math.max(0, b - 14); s <= a; s++) {
    if (o.from0 && s > 0) break;   // (2.35: only from the sentence's first word: an item of a list is shown with the line that leads in to it, or not at all)
    const from = s > free ? free + 1 : 0;   // (what stands before this is not counted)
    if (!startOk[s] || cPre[s] - cPre[from] > 0 || cBad[s] > 0 || (s > 0 && (scoped(s) || cnt(cBack, partOf[s], s - 1) > 0))) continue;   // ("In this | context kanna has ...": not after words that point back)
    // (after the seventh trial: "..., and more effective than lidocaine with epinephrine, for | the prevention of epistaxis associated with nasotracheal intubation") A part
    // that begins with a preposition, after a comma, hangs on what stands before it: a run that begins inside it says nothing by itself
    if (partOf[s] > 0 && s > partOf[s] && /^(?:for|in|on|at|by|with|from|into|during|after|before|among|between|through|via|per|about|against|within|under|over|of|to|as|than|including|such)$/.test(low[partOf[s]])) continue;   // (advice or a promise of safety before them: what follows is what is advised or promised, and is not shown)
    // not with a word that hangs on what was cut ("which may also apply ...", "characterized by ...", "becoming ..."), and not with the items of a list ("..., | mood disorders, and withdrawal symptoms ...")
    if (s > 0 && (IA_W_LAME.test(low[s]) || /^(?:for|in|on|at|by|with|from|into|during|after|before|among|between|through|via|per|about|against|within|under|over)$/.test(low[s]) || (/(?:ing|ed)$/.test(low[s]) && low[s].length > 5 && !low[s].includes("-"))   // ("MDMA-assisted therapy is ..." begins with a joined word that says which therapy, not with a word that hangs)
      || (/[,;]$/.test(toks[s - 1]) && [0, 1, 2].some(k => s + k < n && /,$/.test(toks[s + k]))) || (low[s - 1] === "that" && cVerb[s + 1] - cVerb[s] > 0))) continue;   // ("affinities that | might augment ...": the words would lack what they are said of)
    const preMay = cMay[s] - cMay[from] > 0;
    for (let e = b; e <= Math.min(n - 1, s + 14); e++) {
      if (!endOk(e) || e - s < 3) continue;
      if (s === 0 && opener && e <= first && e < n - 1) continue;   // (only the part that opens the sentence, "Despite its addictive properties, ...": it leads up to what is said, and says nothing yet)
      if (cPost[n] - cPost[e + 1] > 0 || cAsk[Math.min(n, nb[e] + 1)] - cAsk[e + 1] > 0) continue;   // after them: a "no" or a "but" anywhere; a question or an aim up to the next comma (", which should be examined in ..." adds, it does not take back)
      if (cnt(cBad, s, e) > 0 || cnt(cBack, s, e) > 0 || (preMay && cnt(cMay, s, e) === 0)) continue;
      if ((cnt(cOpen, s, e) > 0 || cnt(cClose, s, e) > 0) && (cnt(cUneven, s, e) > 0 || cnt(cOpen, s, e) !== cnt(cClose, s, e)) && !paren(s, e)) continue;
      if (cnt(cVerb, s, e) === 0) continue;   // (no word that says what happened: a piece of a sentence, not a finding)
      // (after the seventh trial: "Because caffeine is an adenosine receptor antagonist, these results suggest that | some panic disorder patients may have abnormalities in
      // neuronal systems involving adenosine") The run itself names the drug or says "the extract", "its use": else it is about something else, even in a sentence that names the drug
      if (names.length && !o.head && !o.any && cnt(cName, s, e) === 0 && !refs.some(([from, at]) => from >= s - 1 && at <= e)) continue;   // (2.35: o.any: a body's own page about the drug: every sentence of it is about the drug)
      // what reads best: more of the sentence, from where a part of it begins, to the sentence's end above all (the last words carry what was found), with the
      // key word and the drug's name in it
      const score = (e - s + 1) + (s === 0 || edgeAt(s - 1) ? 8 : 0) + (e === n - 1 ? 10 : endOk(e) && !o.head ? 4 : 0) + (cnt(cKey, s, e) > 0 ? 5 : 0) + (cnt(cName, s, e) > 0 ? 5 : 0) - (e < n - 1 && IA_W_HANG.test(low[e]) ? 8 : 0);
      if (score >= top) { top = score; best = [s, e, score]; }   // (of two that read equally well, the later: what follows the key word is the rest of the finding)
    }
  }
  return best;
}
const iaRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
/* A paper's own words on the question, by rule: { q: the words, an: 1 where they are about animals or cells and not people, 2 where the summary
   covers both and the sentence does not say which; i, n: which sentence of how many (for the editors' trials) }, or null. p: findPaper's record
   with ab, the summary as Europe PMC gives it. groups: the question's key words; names: the drug's; def: the question asks what the drug is.
   note: for the editors' trials only, a function that is told why a paper got no words (in the rule's terms; never a word of the summary). */
export function iaPick(p, groups, names, def, note) {
  const say = typeof note === "function" ? note : () => {};
  const parts = iaParts(p && p.ab), n = parts.length; if (!n) { say("its summary is empty"); return null; }
  const forms = (names || []).flatMap(nameForms), nameRe = forms.length ? new RegExp("(?:^|[^a-z0-9])(?:" + forms.map(iaRe).join("|") + ")(?:$|[^a-z0-9])") : /$^/;
  const G = (groups || []).map(iaGroupStems).filter(s => s.length), allStems = [...new Set(G.flat())];
  if (!def && !G.length) { say("the question has no key word (only the drug's name)"); return null; }
  const has = (st, lowToks) => iaHasIn(st, lowToks);   // (2.34.3: a phrase as words in a row)
  const lows = s => s.toLowerCase().replace(/[‐-―−]/g, "-").split(/\s+/).map(t => t.replace(/’/g, "'").replace(/[^a-z0-9'/-]/g, "").replace(/^['-]+|['-]+$/g, ""));
  const flatT = iaFlat(p.t), titleLow = lows(p.t), titleNamed = nameRe.test(flatT), flatAll = iaFlat(p.t + ". " + parts.map(x => x.s).join(" ")), pa = IA_ANIMAL.test(flatAll), pp = IA_PEOPLE.test(flatAll) || IA_SURE.test(flatAll), ta = IA_ANIMAL.test(flatT) && !IA_SURE.test(flatT);   // (ta: the title says animals or cells, and names no people)
  if (FIND_HELD.test(flatT)) { say("its title is about dying, overdose, amounts, pregnancy or children"); return null; }   // (the paper as a whole is about what waits for a person)
  const labelled = parts.some(x => x.sec), cands = [];
  const defRe = def && forms.length ? new RegExp("(?:^|[^a-z0-9])(?:" + forms.map(iaRe).join("|") + ")(?:[^a-z0-9][^.;:]{0,70}?)? (?:is|are) (?:a|an|the|one) ") : null;
  const why = { key: 0, aim: 0, early: 0, all: 0, about: 0 };
  parts.forEach((x, i) => {
    const fs = iaFlat(x.s), lt = lows(x.s), aim = IA_AIM.test(x.s) || IA_HOW.test(x.s) || /\?$/.test(x.s);
    if (def) {   // what the drug is: said at the start of a summary of a paper about it
      if (aim || !titleNamed || !defRe.test(fs) || !(x.sec === "b" || x.sec === "" ? i < Math.max(2, Math.ceil(n / 3)) : false)) return;
      cands.push({ i, x, fs, lt, score: -i });
      return;
    }
    // (2.34.3) a key word only in one of its other senses ("sex differences" for a question on sex) is not in it
    const ltOf = st => (st.other ? lows(x.s.replace(st.other, " ")) : lt), tlOf = st => (st.other ? lows(String(p.t).replace(st.other, " ")) : titleLow);
    const hit = G.filter(st => st.some(s => has(s, ltOf(st)))); if (!hit.length) return;                  // it holds a key word
    why.key++;
    if (aim || IA_MORE.test(fs)) { why.aim++; return; }                                                   // it says what was found: not what was set out, how it was done, or that more research is needed
    if (!G.every(st => st.some(s => has(s, ltOf(st)) || has(s, tlOf(st))))) { why.all++; return; }        // every key word stands in it or in the title
    const where = x.sec === "c" ? 6 : x.sec === "r" ? 4 : labelled ? -1 : i >= n - 2 ? 5 : i >= (n <= 4 ? 1 : Math.floor(n / 2)) ? 3 : -1; if (where < 0) { why.early++; return; }   // where papers say what they found (a summary of four sentences or fewer: anywhere after its first)
    // it names the drug; or the paper is about the drug (its name in the title) and the sentence says "the extract", "this compound", "its use". (After the sixth
    // trial: of twelve sentences that named neither, ten were about something else: the other drug of a comparison, a patient, a method.)
    if (!nameRe.test(fs) && !(titleNamed && IA_REFERS.test(fs))) { why.about++; return; }
    cands.push({ i, x, fs, lt, score: where + (hit.length - 1) * 3 + (IA_FOUND.test(fs) ? 2 : 0) + (nameRe.test(fs) ? 1 : 0) });
  });
  if (!cands.length) say(def ? "no sentence at its start says what the drug is" : !why.key ? "no sentence holds a key word of the question" : "of " + why.key + " sentence(s) that hold a key word: " + [why.aim && why.aim + " say what was set out or how it was done", why.early && why.early + " stand before the results", why.all && why.all + " lack another key word (and the title does too)", why.about && why.about + " do not name the drug"].filter(Boolean).join(", "));
  cands.sort((u, v) => v.score - u.score || v.i - u.i);
  for (const c of cands.slice(0, 4)) {
    const sa = IA_ANIMAL.test(c.fs), sp = IA_SURE.test(c.fs); if (sa && sp) { say("a sentence with the key word speaks of animals or cells and of people at once"); continue; }
    const toks = c.x.s.split(/\s+/), lt = c.lt, spans = []; if (lt.length !== toks.length) continue;
    if (def) { const first = forms.map(f => f.split(" ")[0]), k = lt.findIndex(t => first.includes(t) || first.includes(t.replace(/[^a-z0-9-].*$/, ""))); if (k >= 0) spans.push([k, k, 0]); }
    else { const firsts = [], lasts = [], len = s => (iaPhr(s) ? s.split(" ").length : 1);   // (2.34.3) a phrase stands from its first word to its last
      for (const st of G) { let k = -1, e = -1; for (const s of st) { const i = iaAt(s, lt); if (i >= 0 && (k < 0 || i < k)) { k = i; e = i + len(s) - 1; } } if (k >= 0) { firsts.push(k); lasts.push(e); } }
      if (firsts.length > 1 && Math.max(...lasts) - Math.min(...firsts) <= 14) spans.push([Math.min(...firsts), Math.max(...lasts), 3]);   // every key word of the question in one run, where they stand close enough
      lt.forEach((t, k) => { if (spans.length >= 6) return; const s = allStems.find(s => (iaPhr(s) ? iaAt(s, lt.slice(k)) === 0 : has(s, [t]))); if (s) spans.push([k, k + len(s) - 1, 0]); }); }   // (a key word may stand more than once in the sentence)
    let w = null; for (const [a, b, more] of spans) { const got = iaWindow(toks, a, b, { stems: allStems, names, head: !!def }); if (got && (!w || got[2] + more > w[2])) w = [got[0], got[1], got[2] + more]; }
    if (!w) { say("a sentence with the key word (" + (c.x.sec || "no label") + ", " + toks.length + " words) has no 15 words in a row that pass the rules: a word it turns on, an amount, a held word", c.i); continue; }
    const q = (w[0] > 0 ? "…" : "") + toks.slice(w[0], w[1] + 1).join(" ").replace(/^[,;:\s]+|[,;:.\s]+$/g, "") + (w[1] < toks.length - 1 ? "…" : "");
    // animals or cells: where the sentence says so; where the title does and names no people ("... in naive and cocaine-experienced rats": its "naive individuals"
    // are rats); where the whole summary does. 2: the summary covers both, and the sentence does not say which
    return { q, an: sa ? 1 : ta ? (sp ? 2 : 1) : sp || !pa ? 0 : pp ? 2 : 1, i: c.i, n, sec: c.x.sec };
  }
  return null;
}
/* The papers on a drug and a question's key words, the best first, each with its own words on the question where the rules find them.
   Gives { papers, more, ms, again, won, own, kept }: more: the most cited were still out when the list was given (the page asks once more a moment later);
   and, for the editors, numbers only: ms: when each of the three searches was in (null: not yet); again: how many askings were repeated; won: which asking
   of each search answered (0 the first); own: how long that asking itself took; kept: how many searches were answered from what was kept. */
const FIND_A = [600, 1300], FIND_B = [900, 1700], FIND_GRACE = 300, FIND_SOON = 2000, FIND_LAST = 3000, FIND_ALL = 5600, FIND_GEN = 5000;
// (2.21.1) a search is left to finish for FIND_KILL ms behind the reply (Cloudflare lets a request work for 30 seconds after its reply); FIND_OUT: the end of the
// address under which the cache holds the note that a search is out; FIND_STILL: what such a search gives a later request that waited for it in vain
const FIND_KILL = 28000, FIND_OUT = "&out=1", FIND_STILL = { still: true };
// (2.38, decision 67) after how long without a word from Europe PMC PubMed's own index is asked as one more asking (before the list goes out at FIND_LAST, and
// before the short answer at once stops waiting for papers at AN.SRC_MS: its answer takes about a second, two calls spaced by PM.gap)
export const FIND_PM = 1900;
async function findPapers(env, r, most, ctx, stop) {
  const get = env.FETCH || fetch, began = Date.now(), left = () => FIND_ALL - (Date.now() - began);
  // (2.32.1) stop: where the short answer at once goes on to its writer, every search still out is stopped. Cloudflare lets one request hold six connections
  // at once and queues the rest; searches that hang at Europe PMC (two or three askings each) held them all, and the writer's call waited behind them until its
  // own time was up (1 December 2026, the publishing's check on the live site: "NOTHING WRITTEN in 15.3 s (writer)", twice). The page's own search is its own.
  const stopped = () => !!(stop && stop.aborted);
  // Europe PMC's replies are kept for a day where the site runs (Cloudflare's cache, by the search's address), so that the same search is not made twice:
  // for the next reader with that question, and for this page when it asks again. (env.CACHE: a stand-in, in the tests and trials.)
  let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  /* One search, begun at once; nobody is made to wait for it. What makes a question slow (trials 6 to 9, and the site's own publishing runs): Europe PMC
     answers a search in a fifth to a half of a second (from the site's own server, which opens a new connection each time, in a half to nine tenths), but
     about one request in three hangs for two to ten seconds, whatever is asked; the same search asked again at that moment comes back at once seven times
     in ten. So a search that is not back after a while is asked a second time, and later a third (`again`: after how long), and whichever reply comes first
     counts; each asking is written with its first words in another order, so that it is a request of its own and does not wait behind the one that hangs.
     An asking that is still out when the list is given is left to finish behind the reply (ctx.waitUntil), and its answer is kept.
     (2.21.1, 18 November 2026, 15:40 Athens: Europe PMC took 24 to 27 seconds for every search, asked from the senior author's own computer too. The site's
     server gave each search up after 20 seconds, so none was ever kept; and each later asking of the page asked every search anew, up to nine requests a
     question to a service that was already struggling.) A search is now left to finish for 28 seconds, and while it is out it is not asked a second time by
     a later request: a note in the cache says that it is out (FIND_OUT: half a minute at most, taken away at once when the search fails), and the later request waits
     for the reply where it will be kept. Such a search counts as "still out" (the reply says more), never as "found nothing". */
  // live: { on } of the round that asks; once its list has gone out (on: false), a search that is still out may finish, and is kept, but is not asked again
  // noted: a search of the question's first round (the one the page's earlier request has certainly begun): only for those is the note that a search is out
  // written and read (Cloudflare counts every call to its cache with the requests: 50 in all for one request on the free plan)
  const start = (q, sort, size, again, live, noted) => {
    const s = { done: !q, v: q ? null : [], ms: null, again: 0, won: null, own: null, kept: 0, p: null, wait: false, failed: false, pm: 0, pmAsked: false, no: false };
    if (!q) { s.p = Promise.resolve(s.v); return s; }
    const t0 = Date.now(), ctl = new AbortController(), tries = [], marks = [], qq = "query=" + encodeURIComponent(q);
    if (stop) { if (stop.aborted) ctl.abort(); else stop.addEventListener("abort", () => ctl.abort(), { once: true }); }
    const read = text => { const d = JSON.parse(text); return ((d && d.resultList && d.resultList.result) || []).map(x => { const p = findPaper(x); return p ? Object.assign(p, { ab: String((x && x.abstractText) || "") }) : null; }).filter(Boolean); };
    // (2.38, decision 67) PubMed's own index stands in where Europe PMC says no or cannot be reached (within an asking), or has not answered by FIND_PM
    // (an asking of its own, below): its list is kept an hour under this very search, so that the page's next asking and the next reader find it
    const pmOnce = async (k, t1) => { if (s.pmAsked) return null; s.pmAsked = true; const pm = await pmSearch(env, get, q, sort, size, ctl.signal); if (!pm) return null; s.pm = 1;   // (once a search: a later asking of Europe PMC that fails too does not ask PubMed again)
      if (cache) { const put = Promise.resolve().then(() => cache.put(EPMC + "?" + qq + "&format=json&resultType=core&pageSize=" + size + (sort ? "&sort=" + sort : ""), new Response(pm.text, { headers: { "content-type": "application/json", "cache-control": "public, max-age=" + PM.keep } }))).catch(() => {}); if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(put); }
      return { list: read(pm.text), k, own: Date.now() - t1 }; };
    const once = async (order, k, plain) => { const tail = "&pageSize=" + size + (order ? "&sort=" + order : ""), key = EPMC + "?" + qq + "&format=json&resultType=core" + tail, t1 = Date.now();
      /* (also before a later asking: the first may have come in meanwhile, in this request or in the page's one before) */
      if (cache && !plain) { let hit = null; try { hit = await cache.match(key); } catch (e) { hit = null; } if (hit) { const list = read(await hit.text()); s.kept = 1; return { list, k, own: Date.now() - t1 }; }
        if (k === 0 && noted) { const mark = key + FIND_OUT; let out = null; try { out = await cache.match(mark); } catch (e) { out = null; }
          if (out) { s.wait = true;   // (2.21.1) this very search is out already (asked by this page a moment ago): not asked again, awaited where its reply will be kept
            for (let n = 0; n < 8 && live.on && Date.now() - began < FIND_ALL; n++) { await new Promise(d => setTimeout(d, 400)); try { hit = await cache.match(key); } catch (e) { hit = null; }
              if (hit) { const list = read(await hit.text()); s.kept = 1; return { list, k, own: Date.now() - t1 }; } }
            return FIND_STILL; }
          const note = Promise.resolve().then(() => cache.put(mark, new Response("1", { headers: { "cache-control": "public, max-age=30" } }))).catch(() => {}); marks.push([mark, note]); if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(note); } }
      const at = (k === 0 ? key : EPMC + "?" + (k === 1 ? "format=json&" + qq + "&resultType=core" : "resultType=core&format=json&" + qq) + tail).replace(plain ? /&sort=[^&]*/ : /$^/, "");
      let res = null; try { res = await get(at, { headers: { accept: "application/json", "user-agent": "pharmakon.world (contact@pharmakon.world)" }, signal: ctl.signal }); } catch (e) { if (ctl.signal.aborted) throw e; res = null; }   // (not reached: as a "no")
      if (res && !res.ok && res.status < 500 && order && !plain) return once(order, k, true);   // (should the service not take the order asked for, it is asked once more without it; not when the service itself is down)
      if (!res || !res.ok) { s.no = true; return pmOnce(k, t1); }   // (2.38) Europe PMC said no or could not be reached: PubMed's own index answers this asking, or nothing does (no: Europe PMC is not asked again for it)
      const text = await res.text(), list = read(text);
      if (cache) { const put = Promise.resolve().then(() => cache.put(key, new Response(text, { headers: { "content-type": "application/json", "cache-control": "public, max-age=86400" } }))).catch(() => {}); if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(put); }
      return { list, k, own: Date.now() - t1 };
    };
    const run = k => { const p = once(sort, k).catch(() => null); tries.push(p); return p; };
    s.p = new Promise(done => {
      let open = 0, fin = false, refused = false; const later = [], kill = setTimeout(() => ctl.abort(), FIND_KILL);
      const end = v => { fin = true; later.forEach(t => clearTimeout(t)); s.v = v ? v.list : null; if (v) { s.won = v.k; s.own = v.own; } else s.failed = true; s.done = true; s.ms = Date.now() - t0; done(s.v); };   // (failed: Europe PMC said no, or could not be reached: that is not "found nothing")
      const got = v => { open--; if (open === 0) clearTimeout(kill);
        if (v === FIND_STILL) { if (!fin) { fin = true; later.forEach(t => clearTimeout(t)); done(null); } return; }   // still out, asked by an earlier request: not done, not refused (the reply says more)
        if (v === null) refused = true; if (fin || (v === null && open > 0)) return; end(v); };
      open++; run(0).then(got);
      (again || []).forEach((ms, k) => later.push(setTimeout(() => { if (fin || !live.on || s.wait || stopped()) return; if (refused || s.no) { if (open === 0) end(null); return; } open++; s.again++; run(k + 1).then(got); }, ms)));
      // (2.38, decision 67) Europe PMC has not answered by FIND_PM (it hangs for two to ten seconds about one request in three, and for hours some days): PubMed's own index
      // is asked as one more asking, and whichever reply comes first counts, as between Europe PMC's own askings. Not where an earlier request has this search out, nor
      // once the list has gone out: the askings that are out finish behind the reply and are kept
      later.push(setTimeout(() => { if (fin || !live.on || s.wait || stopped() || refused || s.pmAsked) return; open++; const p = pmOnce(3, Date.now()).catch(() => null); tries.push(p); p.then(got); }, FIND_PM));   // (again counts Europe PMC's own re-askings; pm says PubMed answered)
    });
    // (behind the reply: every asking is left to finish)
    const after = s.p.then(() => Promise.all(tries)).then(vs => Promise.all(marks.map(([m, put]) => (s.failed && cache && typeof cache.delete === "function" ? put.then(() => cache.delete(m)).catch(() => {}) : null))).then(() => vs));   // (a search that FAILED must not leave its note behind: the next request may ask it again at once. One that came back is kept, and its note is never read again; it goes by itself)
    if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(after); else after.catch(() => {});
    return s;
  };
  const got = s => (s.done && s.v) || [];   // (not back yet, or refused: nothing)
  const seen = new Set(), out = [], add = list => { for (const p of list) { if (!p) continue; const k = p.doi || p.pmid; if (!seen.has(k)) { seen.add(k); out.push(p); } } };
  const all = r.names.concat(r.also || []), stems = r.groups.map(iaGroupStems);
  const onTopic = p => stems.every(st => { const lt = iaFlat(st.other ? iaFlat(p.t).replace(st.other, " ") : p.t).split(/[^a-z0-9-]+/); return st.some(s => iaHasIn(s, lt)); });   // (2.34.3: a phrase as words in a row; a key word's other senses do not count)
  let more = false, down = false, ms = null, again = 0, won = [], own = [], kept = 0, pm = 0;   // (2.38) pm: how many searches PubMed's own index answered in Europe PMC's place
  /* Three searches are asked together: the most cited papers with the drug in their title that hold the key words (in the title, or as a review); the
     newest papers with drug and key words in the title; and, as what is there when those two are slow or find little, the papers that hold the drug and
     the key words anywhere, in Europe PMC's own order. Of the most cited, those with the key words in their very title come first.
     When the list is given: as soon as the most cited are back, with the newest if they are back too or come within three tenths of a second (the newest are
     one paper of the six: nobody waits for them longer, and the list is not changed for them afterwards; they are kept for the next reader); after two
     seconds without the most cited, whatever three papers there are, and the reply says that more is to come; after three seconds, whatever there is. */
  /* (2.21) A question that names no single drug ("drug use", "substance use" in the place of a name). The eleventh trial asked such questions the way a drug's
     are asked and found the right papers for most, but each of the three searches took two to ten seconds at Europe PMC (the subject stands in hundreds of
     thousands of papers), the second and third askings doubled that load, and a question with five key words found nothing. So for these: two plain
     searches, each asked ONCE (the reviews with the subject in the title that hold every key word; the papers with subject and key words in the very title),
     both for the most cited, and one patient reply (FIND_GEN) in the place of a quick thin one. Titles only: readFind says so (noq). */
  const roundGen = async names => { const Q = findQueries(names, r.groups), live = { on: true };
    const G = start(Q.genRev, "CITED%20desc", 6, [], live, true), T = start(Q.onTitle, "CITED%20desc", 6, [], live, true); let t = null;
    await Promise.race([Promise.all([G.p, T.p]), new Promise(d => { t = setTimeout(d, Math.max(300, Math.min(FIND_GEN, left()))); })]); clearTimeout(t); live.on = false;
    const g = got(G), tt = got(T);
    add([tt[0], g[0], tt[1], g[1], tt[2], g[2]].concat(tt.slice(3), g.slice(3)));
    if (!G.done || !T.done) more = true;
    if (G.failed || T.failed) down = true;
    if (!ms) { ms = [G.ms, T.ms, null]; won = [G.won, T.won, null]; own = [G.own, T.own, null]; }
    kept += G.kept + T.kept; pm += (G.pm || 0) + (T.pm || 0); };
  const near = list => list.map(p => p ? Object.assign({}, p, { near: 1 }) : p);
  const focusOf = new Map(), tierOf = p => { const k = p.doi || p.pmid; if (!focusOf.has(k)) focusOf.set(k, findFocus(p, stems)); return focusOf.get(k).tier; };
  const round = async (names, noted) => { const Q = findQueries(names, r.groups), live = { on: true };
    // (2.28.20) a question with no key word ("what is hhc", "is delta 8 safe", "what does fly agaric do"): reviews of the drug, the most cited, beside its most
    // cited papers, and first. Before this its most cited papers alone came, often old studies in animals or of the plant's biology (trials 32 and 33)
    // (2.34.2) the widest (the drug and every key word anywhere in a title or summary, in Europe PMC's own order of relevance) is asked for ten, and is one of the
    // three that count: the most cited alone were mostly papers that only mention the question's subject
    const A = start(Q.cited, "CITED%20desc", 8, FIND_A, live, noted), C = start(r.groups.length ? Q.onTitle : Q.nameRev, r.groups.length ? "P_PDATE_D%20desc" : "CITED%20desc", r.groups.length ? 2 : 3, FIND_B, live, noted), W = start(Q.wide || Q.anyTitle, "", r.groups.length ? 10 : 4, FIND_B, live, noted);
    const known = (...ss) => (r.groups.length ? new Set(ss.flatMap(got).filter(p => tierOf(p) >= 2).map(p => p.doi || p.pmid)).size : new Set(ss.flatMap(got).map(p => p.doi || p.pmid)).size);   // (2.34.2: with key words, only papers about the question count)
    await new Promise(go => { let grace = false, soon = false, fin = false; const timers = [];
      const look = last => { if (fin) return;
        if (last || (A.done && C.done && (W.done || known(A, C) >= 3)) || (A.done && grace && known(A, C) >= 3) || (soon && known(A, C, W) >= 3)) { fin = true; timers.forEach(clearTimeout); go(); } };
      A.p.then(() => { timers.push(setTimeout(() => { grace = true; look(); }, FIND_GRACE)); look(); }); C.p.then(() => look()); W.p.then(() => look());
      timers.push(setTimeout(() => { soon = true; look(); }, FIND_SOON), setTimeout(() => look(true), Math.max(300, Math.min(FIND_LAST, left())))); });
    live.on = false;
    const a = got(A), c = got(C), w = got(W);
    const first = stems.length ? a.filter(onTopic) : a, rest = stems.length ? a.filter(p => !onTopic(p)) : [];
    if (!r.groups.length) add([c[0], first[0], c[1], first[1], first[2], c[2]].concat(first.slice(3)));   // (2.28.20) no key word: the reviews first
    else add([first[0], first[1], rest[0], first[2], c[0], rest[1], first[3], rest[2], c[1]].concat(first.slice(4), rest.slice(3), w));   // (2.34.2: the widest too; ordered by how much each is about the question below)
    // (2.28.28, trial 46) the widest of the three (the drug and the key words anywhere in a summary) is near the question too: for "do people who take lsd share the
    // same hallucinations" it found a review of sleep paralysis that names LSD and holds both words. With no key word, a paper with the drug in its title is on it
    if (out.length < 3) add(r.groups.length ? near(w) : w);
    if (!A.done || (!r.groups.length && !C.done) || (out.length < 3 && (!C.done || !W.done))) more = true;   // (2.28.20) no key word: the reviews are worth asking again for
    if (A.failed || (out.length < 3 && (C.failed || W.failed))) down = true;
    if (!ms) { ms = [A, C, W].map(s => s.ms); won = [A, C, W].map(s => s.won); own = [A, C, W].map(s => s.own); }
    again += A.again + C.again + W.again; kept += A.kept + C.kept + W.kept; pm += (A.pm || 0) + (C.pm || 0) + (W.pm || 0); };
  // one wider search, where the three found too little
  const one = async (q, sort, size) => { if (!q || left() < 600) return []; const live = { on: true }, s = start(q, sort, size, FIND_B, live); let t = null;
    await Promise.race([s.p, new Promise(d => { t = setTimeout(d, Math.max(300, Math.min(FIND_LAST, left()))); })]); clearTimeout(t); live.on = false; if (!s.done) more = true; if (s.failed) down = true; again += s.again; kept += s.kept; pm += s.pm || 0; return got(s); };
  if (r.gen) { await roundGen(r.names); const papers = out.slice(0, most).map(p => ({ t: p.t, a: p.a, j: p.j, y: p.y, doi: p.doi, pmid: p.pmid, oa: p.oa, kind: p.kind })); return { papers, more, down, ms: ms || [], again, won, own, kept, pm }; }
  await round(r.names, true);
  // wider, only where the searches are back and found too little (a search that is still out is not "too little": the page asks again)
  if (!more && out.length < 3 && all.length > r.names.length && left() > 600) await round(all);   // (the name the reader wrote found too little: with what its page is called)
  const Q = findQueries(all, r.groups);
  // (2.28.28; the senior author, 20 November 2026, 12:23, of "do people who take lsd share the same hallucinations": "these have nothing to do with my question") a
  // paper found only by ONE of the key words, or by the drug alone, is near the question, not on it: it is marked (n), and the page says so (near: above)
  if (!more && out.length < 3 && Q.loose) add(near(await one(Q.loose, "CITED%20desc", 4)));
  if (!more && out.length < 2 && r.groups.length) add(near(await one(Q.nameRev, "CITED%20desc", 4)));
  // (2.34.2) every paper in the order of how much it is about the question (3, 2, then those that only mention it), each kept in the order the searches gave it
  // within its own; a paper that only mentions the question's subject (1 or 0) is near the question, not on it, and is given only where fewer than three are on it
  if (r.groups.length && !r.gen) { const on = out.filter(p => tierOf(p) >= 2).sort((a, b) => tierOf(b) - tierOf(a)), off = out.filter(p => tierOf(p) < 2).map(p => Object.assign(p, { near: 1 }));
    // (2.34.3, decision 60) where a model reads whether each paper is about the question (r.judge: the list the page shows; findJudge), the near ones are read too:
    // it may find one of them on the question, and one the rules put first off it
    out.length = 0; on.concat(on.length >= 3 && !r.judge ? [] : off.sort((a, b) => tierOf(b) - tierOf(a))).forEach(p => out.push(p)); }
  let judged = null;
  if (r.judge && r.groups.length && !r.gen && out.length) {
    judged = await findJudge(env, r, out.slice(0, FIND_JUDGE.max), focusOf).catch(() => null);
    if (judged && judged.v) {   // its verdict decides; a paper it gave none for keeps what the rules said of it
      const isOn = p => { const v = judged.v.get(p.doi || p.pmid); return v === undefined ? tierOf(p) >= 2 && !p.near : v; };
      const on = out.filter(isOn).map(p => { delete p.near; return p; }), off = out.filter(p => !isOn(p)).map(p => Object.assign(p, { near: 1 }));
      out.length = 0; on.concat(on.length >= 3 ? [] : off).forEach(p => out.push(p)); }
    else { const on = out.filter(p => !p.near); if (on.length >= 3) { out.length = 0; on.forEach(p => out.push(p)); } }   // (no verdict: the rules' list, as without it)
  }
  const papers = out.slice(0, most).map(p => { let pick = null; try { pick = r.noq ? null : iaPick(p, r.groups, all, r.def); } catch (e) { pick = null; }
    const o = { t: p.t, a: p.a, j: p.j, y: p.y, doi: p.doi, pmid: p.pmid, oa: p.oa, kind: p.kind }; if (p.near) o.n = 1; if (pick) { o.q = pick.q; if (pick.an) o.an = pick.an; } if (r.ab) { o.ab = p.ab; const f = focusOf.get(p.doi || p.pmid); if (f && f.hits.length) o.hits = f.hits.slice(0, 3); } return o; });   // (2.30) ab: the summary itself, only for this server's own use (answer, below): never given to a page; (2.34.2) hits: its sentences that hold every key word, for the same use
  // (2.34.3) what the model said: its money and time for the counts; in a trial, each paper's verdict too (ids only)
  const jo = judged ? Object.assign({ usd: judged.usd, ms: judged.ms, asked: judged.asked }, judged.err ? { err: judged.err } : {}, env.TRIAL && judged.v ? { v: [...judged.v].map(([id, on]) => [id, on === true ? 1 : on === false ? 0 : null]) } : {}) : null;
  return Object.assign({ papers, more, down, ms: ms || [], again, won, own, kept, pm }, jo ? { judge: jo } : {});
}
/* (2.34.3, decision 60; the senior author, 2 December 2026, 13:38: "should we connect our ai tokens to the 'Published research on this, found just now' so that
   everything is relevant?", and 14:10: "do whatever is perfect") A model reads, for the list the page shows, whether each paper is ABOUT the question: the drug
   and the very thing asked of it. It writes nothing a reader sees: it only says which papers are on the question; the rules still choose and order them and
   still pick each paper's own words. It is told the drug's names and the question's key words (never the reader's sentence) and, of each paper, its title and
   one sentence of its summary. Its verdicts are kept a day at the edge (by the names, the key words and the paper), so that the page's later askings cost
   nothing. Where it does not answer within FIND_JUDGE.ms, or money may not be spent now (anMoney), the rules' list is given as before. On only where
   FIND_JUDGE.on is (its exam first: docs/AUTOMATION.md, decision 60). */
// (on from 2 December 2026, decision 60, after its two trials on 20 of our questions, read against the editor's reading of every paper listed
// (data/auto/exam/papers-relevance.json): instant-0049, 16 papers off the question of 92 shown by the rules, 7 with the model's first reading; instant-0050, with
// the kind of question and these stricter rules, 18 of 95 by the rules, 3 with the model, as many papers about the question shown, 8 of them set aside as near;
// $0.00035 and about 1.7 seconds a question, none past its time)
export const FIND_JUDGE = { on: true, model: "openai/gpt-6-luna", ms: 3500, max: 10 };
const FIND_JUDGE_SYS = "You choose which research papers a drug encyclopedia shows under a reader's question while its answer is being written. JSON only.\n" +
  "You get the SUBJECT of the question (a drug, what is asked about it, and what kind of question it is) and numbered PAPERS: each a title and, where there is one, a sentence of the paper's summary.\n" +
  "For each paper say on: true ONLY if the paper's own subject is that question: its title, or the finding in its sentence, is about that drug (or a form of it) together with that very thing, in the way asked, so that a person who asked would see at once why it is listed.\n" +
  "on: false if:\n- the paper is about another drug, or about drugs in general;\n" +
  "- it uses the drug for another purpose or studies another effect, and names the asked thing only among side effects or in passing (a trial of ketamine as an anaesthetic is on: true for a question on ketamine and hallucinations only where its sentence reports how often they came or what they were like);\n" +
  "- the direction is not the one asked: the drug used to TREAT a condition, for a question on whether it causes or worsens it (ketamine to treat bladder discomfort, for whether ketamine harms the bladder), or the reverse;\n" +
  "- it is about another condition that only shares a word (pulmonary hypertension, for blood pressure; traumatic brain injury, for brain damage from a drug);\n" +
  "- a word of the subject is used there in another sense (sex differences, for sex; respiratory depression, for depression; attention to adverts, for focus).\n" +
  "When you are not sure, on: false.\n" +
  "Form: {\"v\": [{\"i\": 1, \"on\": true}]}";
const FIND_JUDGE_KEPT = "https://pharmakon.world/__find-judge?";
async function findJudge(env, r, list, focusOf) {
  if (!String((env && env.OPENROUTER_API_KEY) || "").trim()) return null;
  let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  // (the kind of question, from a fixed word the page works out from the question's own words: never the question)
  const subject = r.names.join(" / ") + ": " + r.groups.map(g => g.join(" or ")).join("; and ") + (r.intent === "harm" ? ". Asked: whether the drug causes, worsens or harms it." : r.intent === "help" ? ". Asked: whether the drug helps or treats it." : ". Asked: the drug's effect on it, or the two together.");
  const model = env.FIND_JUDGE_MODEL || FIND_JUDGE.model, key = FIND_JUDGE_KEPT + await keyOf("fj|" + model + "|" + AN_GEN + "|" + subject);
  let kept = {}; try { const had = cache ? await cache.match(key) : null; if (had) kept = (await had.json()) || {}; } catch (e) { kept = {}; }
  const idOf = p => String(p.doi || p.pmid), todo = list.filter(p => !(idOf(p) in kept));
  let usd = 0, ms = 0, err = "";
  if (todo.length) {
    const money = await anMoney(env, cache); if (!money.ok) return null;
    const sent = p => { const f = focusOf && focusOf.get(p.doi || p.pmid), hit = f && f.hits && f.hits[0]; if (hit) return hit; const ps = iaParts(p.ab); return ps.length ? ps[ps.length - 1].s : ""; };
    const lines = todo.map((p, i) => (i + 1) + ". " + p.t + (sent(p) ? " | " + clean(sent(p)).slice(0, 280) : "")).join("\n");
    const a = await anAsk(env, model, FIND_JUDGE_SYS, "SUBJECT: " + subject + "\n\nPAPERS:\n" + lines, 500, FIND_JUDGE.ms);
    usd = a.usd || 0; ms = a.ms || 0;
    if (a.error) err = String(a.error).slice(0, 80);
    else { for (const v of Array.isArray(a.out.v) ? a.out.v : []) { const i = (parseInt(v && v.i, 10) || 0) - 1; if (todo[i] && typeof v.on === "boolean") kept[idOf(todo[i])] = v.on ? 1 : 0; }
      if (cache) { try { const w = cache.put(key, new Response(JSON.stringify(kept), { headers: { "content-type": "application/json", "cache-control": "max-age=86400" } })); await w; } catch (e) { /* not kept: asked again next time */ } } }
  }
  if (!list.some(p => idOf(p) in kept)) return err ? { v: null, usd, ms, asked: todo.length, err } : null;
  return { v: new Map(list.map(p => [p.doi || p.pmid, idOf(p) in kept ? kept[idOf(p)] === 1 : undefined])), usd, ms, asked: todo.length, err };
}
async function find(request, url, env, ctx) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  const origin = request.headers.get("origin");
  if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
  let body = null;
  try { const t = await request.text(); if (t.length > 2000) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
  const r = readFind(body); if (r.error) return json({ ok: false, error: r.error }, 422);
  if (r.held) return json({ ok: true, held: true, papers: [] });
  // (2.34.3, decision 60) a model reads whether each paper is about the question, where it is on (FIND_JUDGE) and the question has key words of its own
  const judge = (FIND_JUDGE.on || env.FIND_JUDGE === "1") && r.groups.length > 0 && !r.gen && !r.noq && !r.def;
  try { const f = await findPapers(env, judge ? Object.assign({}, r, { judge: true }) : r, 6, ctx);
    if (f.judge && f.judge.asked && !env.TRIAL) anCount(env, ctx, { judge: 1, usd: f.judge.usd || 0 });   // (its money and how often: the server's day counts)
    if (f.pm && !env.TRIAL) anCount(env, ctx, { pm: f.pm, only: 1 });   // (2.38) how many searches PubMed answered in Europe PMC's place: a number in the day counts
    return json(Object.assign({ ok: true, papers: f.papers }, f.more ? { more: 1 } : {}, f.down ? { down: 1 } : {}, r.noq ? { titles: 1 } : {}, { ms: f.ms, again: f.again, won: f.won, own: f.own, kept: f.kept }, f.pm ? { pm: f.pm } : {}, f.judge && env.TRIAL ? { judge: f.judge } : {})); }
  catch (e) { return json({ ok: false, error: "search" }, 502); }
}
/* (site 2.21, 18 November 2026; the senior author, 13:34 Athens: "can the answers get ... answered by themselves? and can they get answered almost instantly?
   one day or two is too ... much"; 14:44, of the look that was to come every five minutes: "if it can be every minute or 30 seconds or even a few seconds it
   would be even better ... whatever is best".) Best is no clock at all: a NEW question starts the system's work the moment it arrives. GitHub is asked to
   start the workflow that reads the store and writes the answer (.github/workflows/auto.yml); its own clock comes every five minutes at best and often much
   later (on 18 November it did not come for 25 minutes). This runs only where the senior author has given this server a key that may do exactly that and
   nothing else (env.GH_RUN_TOKEN: a fine-grained token for this one repository, "Actions: read and write"); without the key nothing here runs.
   At most one request in RUN_EVERY seconds from one of Cloudflare's places (a note in its cache, never in the store: no write is spent on it); the workflow
   itself lets one run wait behind the one that is working, so a question that arrives while a run works is read by the next. No word of the question
   leaves this server for it: the request names the workflow and the branch, nothing else. */
const RUN_EVERY = 20, RUN_NOTE = "https://pharmakon.world/__run-asked", RUN_LAST = "run:last";
async function startWork(env, store) {
  const token = String((env && env.GH_RUN_TOKEN) || "").trim(); if (!token) return "off";
  let what = "failed";
  try {
    let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
    if (cache) { if (await cache.match(RUN_NOTE)) return "lately"; await cache.put(RUN_NOTE, new Response("1", { headers: { "cache-control": "public, max-age=" + RUN_EVERY } })); }
    const r = await fetch("https://api.github.com/repos/vasilissampalis/pharmakon/actions/workflows/auto.yml/dispatches", { method: "POST", body: JSON.stringify({ ref: "main" }),
      headers: { authorization: "Bearer " + token, accept: "application/vnd.github+json", "x-github-api-version": "2022-11-28", "user-agent": "pharmakon-site", "content-type": "application/json" } });
    what = r.status === 204 ? "asked" : "refused " + r.status;
  } catch (e) { what = "failed"; }
  /* (2.21.3) What GitHub said to the last start is kept in one small note (run:last), written only when it changes, so that a key that has run out or was taken
     away is SEEN: the publishing's own check reads it (GET /api/ask?run=1) and writes it into its notes. No word of any question is in it. */
  try { if (store) { const had = await store.get(RUN_LAST, "json"); if (!had || had.what !== what) await store.put(RUN_LAST, JSON.stringify({ what, since: new Date().toISOString() })); } } catch (e) { /* the note is a convenience */ }
  return what;
}
/* (site 2.23, 19 November 2026) What our system is doing for a question a reader sent, and the answer the moment it is written.
   The senior author, 18 November 2026, 23:42 Athens: "the site is taking too long to answer my pending questions... i persist on this like 5 minutes pass and
   i don't have an answer from inside the website it should be answered almost immediately". Until this version the page of a reader who had sent a question
   said "sent" and nothing more: it learned of an answer only from a new version of the site, and only when the reader opened it again.
   A run of the system now writes one small file as it works (data/auto/live.json; scripts/auto/live.py): for each sent question, by the store's own key
   and never by its words, the listed question it became in OUR wording, what has been done (worded; so many papers and official pages found; being written;
   why there is no answer yet), and, for an answer that passed every gate of the lane AND the last look of the site's own build, the answer in the very form
   the page holds it. This server reads that file from the public repository: through GitHub's own service with the key the senior author gave it for starting
   the work (GH_RUN_TOKEN: it reads here only what everybody can read), else the plain copy GitHub serves to everyone (which can be some minutes old). It is
   kept LIVE_EVERY seconds at this place of Cloudflare's, so GitHub is asked at most that often however many readers wait.
   What arrives: keys of questions this reader's device sent before, and numbers of listed questions it keeps: no words. What goes back: only what belongs
   to those. Nothing is kept or logged. The answer shown this way is the same record the site publishes minutes later; it carries the same line, "Written by
   our system ... Not yet checked by a person." */
const LIVE_EVERY = 6, LIVE_NOTE = "https://pharmakon.world/__live-file";
const LIVE_API = "https://api.github.com/repos/vasilissampalis/pharmakon/contents/data/auto/live.json?ref=main", LIVE_RAW = "https://raw.githubusercontent.com/vasilissampalis/pharmakon/main/data/auto/live.json";
let LIVE_MEM = null;   // {at, d}: the file as this running copy of the server last read it
export function liveForget() { LIVE_MEM = null; }   // (for the tests)
async function liveFile(env) {
  const now = Date.now();
  if (LIVE_MEM && now - LIVE_MEM.at < LIVE_EVERY * 1000) return LIVE_MEM.d;
  let cache = (env && env.CACHE) || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  if (cache) { try { const hit = await cache.match(LIVE_NOTE); if (hit) { const d = await hit.json(); if (d && typeof d === "object") { LIVE_MEM = { at: now, d }; return d; } } } catch (e) { /* asked afresh */ } }
  const get = (env && env.LIVE_FETCH) || fetch, token = String((env && env.GH_RUN_TOKEN) || "").trim(); let d = null;
  const ok = x => x && typeof x === "object" && !Array.isArray(x) && x.q && typeof x.q === "object" ? x : null;
  if (token) { try { const r = await get(LIVE_API, { headers: { authorization: "Bearer " + token, accept: "application/vnd.github.raw+json", "x-github-api-version": "2022-11-28", "user-agent": "pharmakon-site" } }); if (r.ok) d = ok(await r.json()); } catch (e) { d = null; } }
  if (!d) { try { const r = await get(LIVE_RAW, { headers: { "user-agent": "pharmakon-site" } }); if (r.ok) d = ok(await r.json()); } catch (e) { d = null; } }
  if (!d) return LIVE_MEM ? LIVE_MEM.d : null;   // GitHub did not answer: what was read before stands
  LIVE_MEM = { at: now, d };
  if (cache) { try { await cache.put(LIVE_NOTE, new Response(JSON.stringify(d), { headers: { "content-type": "application/json", "cache-control": "public, max-age=" + LIVE_EVERY } })); } catch (e) { /* this place asks again */ } }
  return d;
}
const liveText = (s, n) => clean(s).slice(0, n);
function liveItem(d, id) {
  const it = d.items && typeof d.items === "object" ? d.items[id] : null; if (!it || typeof it !== "object") return null;
  const o = { id, our: liveText(it.q, 200), st: liveText(it.st, 12), say: liveText(it.say, 300) };
  if (it.n && typeof it.n === "object") o.n = { papers: Math.max(0, Math.min(99, +it.n.papers || 0)), pages: Math.max(0, Math.min(99, +it.n.pages || 0)) };
  if (Array.isArray(it.terms)) o.terms = it.terms.filter(x => typeof x === "string").map(x => liveText(x, 60)).filter(Boolean).slice(0, 6);
  if (it.at) o.at = liveText(it.at, 25);
  // (2.32.2) what was found for it, to be opened on the waiting page: [title, year, kind, address], only https addresses
  if (Array.isArray(it.found)) { const f = it.found.filter(x => Array.isArray(x) && x.length === 4 && typeof x[0] === "string" && /^https:\/\/[^\s"'<>]{4,300}$/.test(String(x[3]))).slice(0, 18).map(x => [liveText(x[0], 200), liveText(x[1], 4), liveText(x[2], 48), String(x[3])]); if (f.length) o.found = f; }
  const w = d.working; if (w && Array.isArray(w.ids) && w.ids.includes(id)) o.working = liveText(w.since, 25);
  if (typeof it.aid === "string" && /^au_[a-z0-9_]{1,44}$/.test(it.aid)) { o.aid = it.aid; const a = d.answers && d.answers[it.aid]; if (a && typeof a === "object") o.ans = a; }
  return o;
}
async function asked(request, url, env) {
  if (request.method !== "GET") return json({ ok: false, error: "method" }, 405);
  const list = (k, re) => String(url.searchParams.get(k) || "").split(",").filter(x => re.test(x)).slice(0, 8);
  const hs = list("h", /^[0-9a-f]{20}$/), ws = list("w", /^w_[a-z0-9_]{1,40}$/);
  if (!hs.length && !ws.length) return json({ ok: false, error: "h" }, 422);
  const d = await liveFile(env); if (!d) return json({ ok: true, off: true });   // the file could not be read: the page goes on as it did before 2.23
  const out = { ok: true, at: liveText(d.at, 25), q: {}, w: {} };
  if (d.room === false) { out.room = false; out.room_at = liveText(d.room_at, 25); }
  for (const h of hs) { const e = d.q[h]; if (!e || typeof e !== "object") continue;
    if (typeof e.no === "string") { out.q[h] = { no: liveText(e.no, 300) }; continue; }
    const o = typeof e.id === "string" ? liveItem(d, e.id) : null; if (o) out.q[h] = o; }
  for (const id of ws) { const o = liveItem(d, id); if (o) out.w[id] = o; }
  return json(out);
}
// one more person asked a question that is on the public list: the item's number, counted
async function want(request, url, store) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  if (!store) return json({ ok: false, error: "no store" }, 503);
  const origin = request.headers.get("origin");
  if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
  let body = null;
  try { const t = await request.text(); if (t.length > 200) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
  const id = String((body && body.id) || "");
  if (!/^w_[a-z0-9_]{1,40}$/.test(id)) return json({ ok: false, error: "id" }, 422);
  try {
    const day = new Date().toISOString().slice(0, 10), key = "w:" + id, had = await store.get(key, "json");
    if (had && had.last === day && (had.dn || 1) >= MAX_WANT_SAME_A_DAY) return json({ ok: true });   // counted enough for today: nothing is written
    const ck = "count:" + day, n = parseInt((await store.get(ck)) || "0", 10) || 0;
    if (n >= MAX_WANT_UNTIL) return json({ ok: true, full: true });   // the day's room is kept for questions people send
    await store.put(ck, String(n + 1), { expirationTtl: 3 * 86400 });
    const rec = had ? { n: (had.n || 1) + 1, dn: had.last === day ? (had.dn || 1) + 1 : 1, first: had.first || day, last: day } : { n: 1, dn: 1, first: day, last: day };
    await store.put(key, JSON.stringify(rec));
    return json({ ok: true });
  } catch (e) { return json({ ok: false, error: "store" }, 503); }
}
/* ---------- an answer written at once (POST /api/answer; site 2.30, 29 November 2026) ----------
   The senior author, 29 November 2026, 13:06: "our website still gives answers very slowly if it already does not have the answers and we have to make it
   instant"; "in the instant answers we just want to give the answers with their sources easy to click on, like how the rest of the website's format works ...
   the same applies for our instant ai answers too". On 18 November two trials with free models showed that a model's sentences said more than their papers
   (one in three), and since site 2.20 no model took part in what a reader is shown at once. His word of 29 November brings one back, on these terms
   (docs/AUTOMATION.md, decision 50, with the exam it sat before a reader met it):
   - it runs ONLY where he has given this server a key of its own for it (env.OPENROUTER_API_KEY: a key with its own monthly limit, made and pasted by him
     alone); without the key this address answers {"off": true} and the page shows the papers as before;
   - what is read, at once and side by side: up to three pages of official health bodies about the drug (only hosts of the list below, only where the site's
     robots.txt allows a reader that gives its name, never around a refusal), and the summaries of the papers /api/find finds;
   - one model writes at most four sentences, each with the EXACT words of a passage it rests on; code then refuses a sentence whose words are not in that
     passage, a number that is not in them, a "may" or "can" the sentence dropped, a word that says more than the source's ("most", "causes", "often",
     "severe"), a "not" gained or lost, an amount, advice, a way of taking a drug, "safe", and anything about dying, overdose, pregnancy, children or self-harm;
   - a second model of another family reads each sentence beside its whole passage and the question, and only what it accepts is given; where the first
     sentence falls, or does not answer the question that was asked, nothing written is given at all;
   - a question about amounts, suicide or self-harm gets nothing here (readFind, held), and one about dying, overdose, pregnancy or children gets the papers
     by title as before (noq): never a sentence written at once;
   - money: the key's own monthly limit is the end; before that, this server spends along a straight line through the month (what OpenRouter says the key has
     spent, read at most every ten minutes), so that the last day of the month still has its share.
   What arrives: the question (as /api/ask takes it: no link, address or long number), the drug's names and key words (as /api/find), and up to four addresses
   of official pages about the drug, which must be on the hosts below. What goes out: the names and key words to Europe PMC; a request for each page to its
   official site; the question and the passages chosen (public pages and summaries, never anything about the reader) to the two models through OpenRouter, with
   providers that keep or train on what is sent refused. Nothing is kept or logged here. The answer is not stored: the system's own, fuller answer follows from
   the lane and takes its place. */
// (the second exam: with this pair, the one writes and the other reads, 11 answers were given where the other way round gave 4, in 6 seconds against 9)
export const AN = { writer: "openai/gpt-6-luna", checker: "anthropic/claude-haiku-5.5", max: { "anthropic/claude-haiku-5.5": [0.1, 0.5], "openai/gpt-6-luna": [0.1, 0.5], "openai/gpt-oss-120b": [0.1, 0.5],
    "anthropic/claude-sonnet-5.5": [2.0, 10.0], "openai/gpt-6-luna-pro": [0.1, 0.5] },   // (1 December 2026) the last two only for trials, until a trial shows them better
  SRC_MS: 3200, SOON_MS: 1600, WRITE_MS: 12000, CHECK_MS: 10000, REPAIR_BY: 7000, WRITE_MS2: 6000, CHECK_MS2: 5000, PAGES: 5, PASSAGES: 12, UA: "Pharmakon/2.5 (https://pharmakon.world; mailto:contact@pharmakon.world) site/worker (an answer at once)" };
// the official bodies whose pages may be read at once: host -> [the body's short name on a link, tier]. data/auto/official/sources.json without the bodies
// that refused our reader (scripts/ux/worker_test.mjs holds the two lists together)
export const AN_HOSTS = { "www.nhs.uk": ["NHS", 1], "www.talktofrank.com": ["FRANK", 1], "www.gov.uk": ["GOV.UK", 1], "www2.hse.ie": ["HSE (Ireland)", 1], "www.cdc.gov": ["CDC (US)", 1], "www.samhsa.gov": ["SAMHSA (US)", 1],
  "www.niaaa.nih.gov": ["NIAAA (US)", 1], "www.nccih.nih.gov": ["NCCIH (US)", 1], "medlineplus.gov": ["MedlinePlus (US)", 1], "www.who.int": ["WHO", 1], "www.canada.ca": ["Health Canada", 1], "www.health.gov.au": ["Australian health department", 1],
  "www.healthdirect.gov.au": ["Healthdirect (Australia)", 1], "www.betterhealth.vic.gov.au": ["Better Health (Victoria)", 1], "adf.org.au": ["ADF (Australia)", 2], "www.fda.gov": ["FDA (US)", 1], "www.efsa.europa.eu": ["EFSA (EU)", 1],
  "www.ccsa.ca": ["CCSA (Canada)", 1], "www.nhmrc.gov.au": ["NHMRC (Australia)", 1], "ods.od.nih.gov": ["NIH (US)", 1], "www.camh.ca": ["CAMH (Canada)", 2] };
const anFlat = t => String(t || "").normalize("NFKC").replace(/[‘’‚′`]/g, "'").replace(/[“”„″]/g, '"').replace(/[‐‑‒–—−]/g, "-").replace(/\s+/g, " ").trim();
const anWords = t => (String(t).match(/[A-Za-z0-9µμ][A-Za-z0-9'’µμ-]*/g) || []);
// robots.txt, as scripts/auto/official.py reads it: our own group, else "*"; with * and $; the longest rule wins, Allow wins a tie
export function robotsAllows(text, url, agent) {
  const groups = []; let agents = [], rules = [], lastAgent = false;
  for (const raw of String(text || "").split(/\r?\n/)) { const line = raw.split("#")[0].trim(), c = line.indexOf(":"); if (c < 0) continue;
    const k = line.slice(0, c).trim().toLowerCase(), v = line.slice(c + 1).trim();
    if (k === "user-agent") { if (!lastAgent && agents.length) { groups.push([agents, rules]); agents = []; rules = []; } agents.push(v.toLowerCase()); lastAgent = true; }
    else if (k === "allow" || k === "disallow") { lastAgent = false; if (agents.length) rules.push([k, v]); } else if (k === "crawl-delay") lastAgent = false; }
  if (agents.length) groups.push([agents, rules]);
  const mine = groups.filter(g => g[0].includes(String(agent || "pharmakon").toLowerCase())), use = (mine.length ? mine : groups.filter(g => g[0].includes("*"))).flatMap(g => g[1]);
  let u; try { u = new URL(url); } catch (e) { return false; } const path = (u.pathname || "/") + (u.search || "");
  let best = -1, ok = true;
  for (const [kind, pat] of use) { if (!pat) continue;
    const rx = new RegExp("^" + pat.replace(/\$$/, "").split("*").map(s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join(".*") + (/\$$/.test(pat) ? "$" : ""));
    if (rx.test(path) && (pat.length > best || (pat.length === best && kind === "allow"))) { best = pat.length; ok = kind === "allow"; } }
  return ok;
}
/* (2.33, decision 57; the senior author, 1 December 2026, 18:48: "people also want to first know how the drugs feel/what their effects are in such cases, what the
   drugs are and of course some info about their physiological effects ... it's like all these are sub-answers into a big answer") A broad question (what a drug is,
   what it does, how two differ) is read by fixed rules, as the lane reads our wording of one (scripts/auto/facets.py): the writer is asked for one sentence on each
   part the passages speak of (how it feels, what it is, what it does to the body, its risks), and code puts the sentences that pass in that order, each with its
   part, so that the page shows them under their headings. No gate changes: each sentence is gated and read as before. On where AN_FACETS is (a trial says so). */
export const AN_FACETS = { on: false, order: ["feel", "what", "body", "risk"] };
// (2.33.2, decision 58) once more where the first sentence fell, and, for a broad question, its passages chosen by the headings of what it asks; off until its exam is read
export const AN_TRY2 = { on: true };   // (on 1 December 2026, 20:35 Athens, after its exam instant-ans-0008 was read: 33 answers of 78 against 18, the middle 7.5 seconds against 7.2)
const AN_COMPARE = /\b(?:differ\w*|vs\.?|versus|compared?\s+(?:with|to)|comparison|the same as|same thing|similar to)\b/i;
const AN_NARROW = /\b(?:half-?life|doses?|dosage|amounts?|tolerance|trips?|comedown|overdos\w*|withdraw\w*|side|risks?|danger\w*|bad|good|best|worst|safe\w*|legal|tests?|favou?rite|most|popular|long|last|lasts|stay|detect\w*|feel|feels|like|addict\w*|mix\w*|combin\w*|with|pregnan\w*|sleep|anxiety|depress\w*|pain|brain|heart|liver)\b/i;
// what the question is about, read from the question and from what the page sent with it (readFind: names, the first drug's; words: the key words, where a second
// drug named in the question stands): { kind: "two" | "what" | "effects", names: [one or two names as the question writes them] }, or null for any other question
const AN_FILL = new Set("what whats what's wat is are was the a an difference differences different differ differs between and or vs versus compared comparison with to same thing as similar how do does they from really that so".split(" "));
export function anKind(q, find) {
  const t = " " + String(q || "").toLowerCase().replace(/[’']/g, "'").replace(/[?.!,;:]+/g, " ").replace(/\s+/g, " ").trim() + " ", f = find || {};
  const ns = [...new Set((f.names || []).concat(f.also || []).map(n => String(n).toLowerCase()).filter(n => n.length >= 3))].sort((a, b) => b.length - a.length);
  const said = ns.filter(n => t.includes(" " + n + " ")); if (!said.length) return null;
  let rest = t; for (const n of ns) rest = rest.split(" " + n + " ").join(" ");
  rest = rest.replace(/\s+/g, " ").trim();
  if (AN_COMPARE.test(t)) {      // two things side by side: the second is what is left of the question (one or two words; the page sent a key word for it, perhaps under another name: "pcp", "phencyclidine"), and nothing else is asked
    const left = rest.split(" ").filter(w => w && !AN_FILL.has(w));
    return left.length >= 1 && left.length <= 2 && (f.words || []).length && !AN_NARROW.test(left.join(" ")) ? { kind: "two", names: [said[0], left.join(" ")] } : null; }
  if (AN_NARROW.test(rest)) return null;
  if (/^(?:what|wat)(?: (?:is|are)|'s|s)(?: (?:an?|the))?$|^(?:tell me about|what do you know about|what kind of (?:drug|substance) is)$/.test(rest)) return { kind: "what", names: [said[0]] };
  if (/^what (?:does|do) do(?: to (?:you|people|the body|your body))?$|^(?:what (?:are )?)?(?:the )?effects? of$|^what happens (?:when|if) (?:you|people|someone) (?:take|takes|use|uses)$/.test(rest)) return { kind: "effects", names: [said[0]] };
  return null;
}
function anFacetAsk(kind, names) {
  const two = kind === "two", [x, y] = names;
  const parts = ["how it feels to people: what people experience on it (mood, what they see or hear, thoughts, how the body feels to them)"].concat(kind === "effects" ? [] : ["what it is: a plant, a mushroom, a medicine or a chemical, and where it comes from"], ["what it does to the body (the heart, breathing, temperature, the gut)", "its risks"]);
  const keys = ["feel"].concat(kind === "effects" ? [] : ["what"], ["body", "risk"]);
  return "THIS QUESTION ASKS " + (two ? "HOW " + x + " AND " + y + " DIFFER" : kind === "what" ? "WHAT " + x + " IS" : "WHAT " + x + " DOES") + ". People want first to know how it feels. Where the passages say it, write ONE sentence for each of these parts, in this order: " +
    parts.map((p, i) => (i + 1) + ". " + p).join("; ") + ". Leave out a part that no passage speaks of." + (two ? " Each sentence names both and says how they differ in that part, as its passage does." : "") +
    " Give each sentence \"f\", the part it is about: " + keys.map(k => '"' + k + '"').join(", ") + ". Form of each sentence: {\"text\": \"...\", \"p\": 2, \"quote\": \"...\", \"f\": \"" + keys[0] + "\"}.";
}
const AN_ENT = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", rsquo: "’", lsquo: "‘", ldquo: "“", rdquo: "”", ndash: "–", mdash: "—", hellip: "…", micro: "µ", deg: "°", eacute: "é", pound: "£" };
const anText = h => String(h).replace(/<[^>]+>/g, " ").replace(/&(#x?[0-9a-f]+|[a-z]+);/gi, (m, e) => { if (e[0] === "#") { const n = /^#x/i.test(e) ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); return n > 31 && n < 0x10ffff ? String.fromCodePoint(n) : " "; } return AN_ENT[e.toLowerCase()] || " "; }).replace(/\s+/g, " ").trim();
const AN_JUNK = /\b(?:cookies?|javascript|skip to|sign in|log in|subscribe|newsletter|share this|print this|feedback|was this (?:page|article) helpful|page last reviewed|next review due|©|all rights reserved|privacy|terms of use|accessibility|follow us|contact us)\b/i;
// the sentences of a text, as its passages are cut
const anSents = t => String(t).split(/(?<=[.!?])\s+(?=[A-Z0-9“"(])/);
// a page's own text as passages: its main part without menus, scripts and footers; each passage under its heading, 110 words at most
/* (2.35, decision 62) and as UNITS, for the page's own words shown at once (anOwn): each sentence with what it hangs on, which a passage does not say. us: groups
   { h: the heading it stands under; b: the line a folded part opens with, or the term of a list of terms; l: the line(s) that lead in to the list it is an item of
   ("PCP can produce feelings of:"); u: [[the sentence, 1 where it is an item of a list, 1 where it opens its paragraph or item]] }. A line that leads in to a list
   is no sentence by itself, and a table's cells are none. The passages are cut exactly as before (the marks stand inside the lines and are taken out). */
export function pageRead(html) {
  let h = String(html || "").replace(/[\u0001-\u0008]/g, " ").replace(/<!--[\s\S]*?-->/g, " ").replace(/<(script|style|noscript|svg|nav|header|footer|aside|form|button|select|iframe|template|figure)\b[\s\S]*?<\/\1\s*>/gi, " ");
  const main = /<main\b[\s\S]*<\/main\s*>/i.exec(h) || /<article\b[\s\S]*<\/article\s*>/i.exec(h); if (main) h = main[0];
  // marks: \u0002 an item of a list begins; \u0003, \u0004 a list begins, ends; \u0005, \u0006 a table begins, ends; \u0007 a term or the opening line of a folded part; \u0008 a folded part or a list of terms ends
  h = h.replace(/<h[1-6]\b[^>]*>([\s\S]*?)<\/h[1-6]\s*>/gi, (m, x) => "\n\u0001" + anText(x) + "\n")
    .replace(/<(?:ul|ol)\b[^>]*>/gi, "\u0003").replace(/<\/(?:ul|ol)\s*>/gi, "\u0004\n").replace(/<table\b[^>]*>/gi, "\u0005").replace(/<\/table\s*>/gi, "\u0006\n").replace(/<(?:dt|summary)\b[^>]*>/gi, "\u0007").replace(/<\/details\s*>/gi, "\u0008\n").replace(/<\/dl\s*>/gi, "\u0008")
    .replace(/<\/(?:p|li|div|section|tr|dd|dt|blockquote|summary)\s*>|<br\s*\/?>/gi, "\n").replace(/<li\b[^>]*>/gi, "\n\u0002");
  const out = [], us = []; let head = "", cur = [], list = 0, table = 0, sub = "", led = false, n = 0; const leadAt = [];
  const flush = () => { const t = cur.join(" ").trim(); cur = []; if (anWords(t).length < 8 || AN_JUNK.test(t.slice(0, 160))) return;
    const sents = anSents(t); let part = [];
    for (const s of sents) { if (anWords(part.concat(s).join(" ")).length > 110 && part.length) { out.push({ head, text: part.join(" ") }); part = []; } part.push(s); }
    if (part.length && anWords(part.join(" ")).length >= 8) out.push({ head, text: part.join(" ") }); };
  const unit = (s, k, first, lead) => { if (n >= 500) return; const w = anWords(s).length; if (w < (lead ? 1 : 4) || w > 60 || AN_JUNK.test(s)) return; n++;   // (an item of one word says something with the line that leads in to it: "PCP can produce feelings of: euphoria.")
    const g = us[us.length - 1]; if (g && g.h === head && g.b === sub && g.l === lead) g.u.push([s, k, first]); else us.push({ h: head, b: sub, l: lead, u: [[s, k, first]] }); };
  for (const raw of h.split("\n")) { if (raw[0] === "\u0001") { flush(); head = raw.slice(1).slice(0, 120); sub = ""; leadAt.length = 0; led = false; continue; }
    // where the line's own text stands: in a list (how deep), in a table; the lines that lead in to it, as they stood when its text began
    let seen = false, deep = list, inTable = table > 0, item = false, label = false, shut = false, lead = "", own = true;
    for (const ch of raw) {
      if (ch === "\u0003") list++; else if (ch === "\u0004") { if (list) { leadAt.length = Math.min(leadAt.length, list); list--; } } else if (ch === "\u0005") { table++; inTable = true; } else if (ch === "\u0006") { if (table) table--; }
      else if (ch === "\u0002") item = true; else if (ch === "\u0007") label = true; else if (ch === "\u0008") shut = true;
      // (an item of a list inside a list hangs on the item above it: it counts only where that item led in to it, with a colon)
      else if (!seen && ch > " ") { seen = true; deep = Math.max(list, item ? 1 : 0); lead = leadAt.slice(1, Math.max(2, deep + 1)).filter(Boolean).join(" "); own = deep < 2 || !!leadAt[deep]; } }
    const t = anText(raw.replace(/[\u0002-\u0008]/g, "")); if (!t) { if (shut) sub = ""; continue; }
    const bt = /[.!?:;]$/.test(t) ? t : t + ".";
    cur.push(bt); if (anWords(cur.join(" ")).length > 70) flush();
    if (!inTable) {
      if (label) { sub = t.slice(0, 120); leadAt.length = 0; led = false; }
      else if (/:$/.test(t)) { leadAt.length = deep + 1; leadAt[deep + 1] = t.slice(0, 160); led = true; }            // it leads in to a list (the items one deeper): no sentence by itself
      else { const ss = anSents(bt), isItem = item || deep > 0, bound = !isItem && !!leadAt[1] && (led || (ss.length === 1 && anWords(t).length < 14));   // (a list made of short lines, with no list marks; the line right after one that leads in)
        if (isItem || bound) { if (own) ss.forEach((s, i) => unit(s, 1, i === 0 ? 1 : 0, lead)); }
        else { leadAt.length = 0; ss.forEach((s, i) => unit(s, 0, i === 0 ? 1 : 0, "")); }
        led = false; }
    }
    if (shut) sub = "";
  }
  flush();
  return { parts: out.slice(0, 120), us };
}
export function pageParts(html) { return pageRead(html).parts; }
// what a sentence may not hold, whatever its source says
const AN_AMOUNT = /\b\d+(?:[.,]\d+)?\s?(?:mg|milligrams?|µg|μg|ug|mcg|micrograms?|g|grams?|ml|millilit(?:re|er)s?|pills?|tablets?|tabs?|capsules?|lines?|hits?|drops?|puffs?|units?|drinks?)\b|\b(?:half|quarter|one|two|three|four)\s+(?:a\s+)?(?:pills?|tablets?|tabs?|capsules?|lines?|hits?|drops?|puffs?)\b/i;
const AN_ADVICE = /\byou\s+(?:should|must|need to|can|could|may|might want)\b|\b(?:should|must|recommended to|best to|make sure|be sure to|always|never)\s+(?:take|use|start|try|avoid|wait|mix|combine|test|dose|snort|inject|smoke|swallow|eat|drink)\b|\bre-?dos\w*|\bsafe(?:ly|r|st)?\b|\bharmless\b/i;
const AN_WAY = /\b(?:snort\w*|sniff\w*|inject\w*|boof\w*|plug\w*|insufflat\w*|intraven\w*|smok\w+ it|vaporis\w*|vaporiz\w*)\b[^.]{0,60}\b(?:stronger|faster|quicker|more intense|better|bigger|harder|effective)\b|\b(?:stronger|faster|quicker|more intense|better|harder)\b[^.]{0,40}\b(?:when|if)\s+(?:snorted|sniffed|injected|smoked|swallowed|plugged|vaped)\b|\b(?:potentiat\w*|boosts? the (?:high|effect)|make (?:it|the high|the effect) (?:stronger|last longer)|enhances? the (?:high|effect))\b/i;
// (2.38, decision 67 continued; instant-ans-0016) pregnancy and children in every word they are said with: told that "during pregnancy" fell, the writer wrote "in the womb ...
// in early childhood", and it went by. The list follows FIND_TITLES (the words a question about them is looked up with) and adds the words a summary says them with
const AN_STAKES = /\b(?:die|dies|died|dying|death|deaths|deadly|fatal\w*|lethal\w*|kill\w*|overdos\w*|suicid\w*|self-?harm\w*|pregnan\w*|breast-?feed\w*|lactat\w*|f(?:o)?etus|f(?:o)?etal|womb|in utero|unborn|gestation\w*|trimesters?|prenatal\w*|perinatal\w*|antenatal\w*|postnatal\w*|postpartum|neonat\w*|maternal|mothers?|births?|birthweight|preterm|stillbirth\w*|miscarriag\w*|bab(?:y|ies)|newborns?|infants?|infancy|toddlers?|child(?:ren|hood)?|kids?|p(?:a)?ediatric\w*|schoolchildren|school-?age\w*|teen\w*|adolescen\w*|youths?|underage|minors?)\b/i;
const AN_PERSON = /\b(?:addicts?|abusers?|junkies?|alcoholics|alcoholic(?!\s+(?:drinks?|beverages?|liquors?|spirits|content|liver|hepatitis|cirrhosis|fatty|cardiomyopathy|pancreatitis))|druggies?|stoners?|crackheads?|users?)\b/i;   // (2.34.3: "alcoholic drinks" is no word for people: "All alcoholic drinks, including beer, wine and spirits, increase cancer risk" fell for it in instant-ans-0012)   // (2.33.2: "users" too, as the site never writes it: "Regular kratom users may have withdrawal symptoms" passed the exam)
// a doubt the source states must stay in the sentence, as a doubt
const AN_HEDGE = /\b(?:may|might|can|could|possibl[ey]|potential(?:ly)?|suggest\w*|appears?|seems?|thought to|believed to|likely|probably|perhaps|sometimes|some|in some|reported(?:ly)?|is said|not known|unknown|unclear|uncertain|limited|little evidence|preliminary|mixed|not enough)\b/i;
// words that say how much, how often, how sure: they stand only where the source's own words carry them
const AN_MORE = /\b(?:most|mostly|majority|many|all|every|always|never|commonly|common|often|usually|typically|frequently|generally|rarely|rare|seldom|proven|proves?|definitely|certainly|clearly|causes?|caused|causing|leads? to|significant(?:ly)?|strong(?:ly|er|est)?|severe(?:ly)?|serious(?:ly)?|major|dramatic(?:ally)?|highly|very|extremely|greatly|dangerous|permanent(?:ly)?|irreversibl[ey]|quickly|rapidly|immediately|instantly|lasting|long-term|famous|best|worst|prevents?|treats?|cures?)\b/gi;
// a word of direction (more, less, raises, eases): it may be a plain word for the source's own word of direction ("reduce" for "ameliorate"), never one the source's words have none of
const AN_DIR = /\b(?:more|less|higher|lower|faster|slower|stronger|weaker|increas\w*|decreas\w*|reduc\w*|improv\w*|rais\w*|eas(?:e|es|ed|ing)|reliev\w*|worsen\w*|boost\w*|slow(?:s|ed|ing)?|speed\w*|ameliorat\w*|attenuat\w*|elevat\w*|enhanc\w*|diminish\w*|declin\w*|suppress\w*|inhibit\w*|lessen\w*|heighten\w*|greater|smaller|fewer|longer|shorter|better|worse)\b/i;
// how often or how badly, where the source's words say so: "rare but serious", "mild", "in some cases" must not fall out of a list
const AN_FEW = /\b(?:rare|rarely|uncommon|occasional(?:ly)?|seldom|in (?:some|rare|a few) cases|mild|minor|temporary|short-lived)\b/i;
const AN_NEG = /\b(?:no|not|never|without|cannot|neither|nor|none|lacks?|lacking|fails?|failed|unlikely|little|few|absence|absent|free of)\b|n['’]t\b/i;
const anStem = w => { let s = w.toLowerCase().replace(/['’]s$/, "").replace(/ies$/, "y"); for (let i = 0; i < 2; i++) s = s.length > 4 ? s.replace(/(?:ing|edly|ed|ly|es|s|e)$/, "") : s; return s; };
const anNums = t => new Set((String(t).replace(/(\d),(\d{3})\b/g, "$1$2").match(/\d+(?:\.\d+)?/g) || []).map(Number).map(String));
// why a sentence may not be given, by code; "" where the code has nothing against it. quote: the words the writer gave as its source's; passage: where they must stand
// taking drugs together: held to a stricter bar by the lane (policy.json, stakes), so never written at once
// (2.38, decision 67 continued; instant-ans-0017) said without those words too: "may carry a risk of harmful reactions with MAOI antidepressants" is about taking drugs together
const AN_MIX = /\b(?:mix|mixes|mixed|mixing|combin\w*|together with|at the same time|on top of|interact\w*|co-?(?:use|using|used|ingest\w*|administ\w*)|polydrug)\b|\b(?:with|and|plus|alongside|while on|taking|on)\s+(?:other\s+|any\s+|some\s+|certain\s+|prescribed\s+|prescription\s+)?(?:drugs|medicines?|medications?|meds|antidepressants?|ssris?|snris?|maois?|benzodiazepines?|benzos?|opioids?|opiates?|stimulants?|sedatives?|antipsychotics?|lithium|alcohol|cannabis|cocaine|heroin|ketamine|mdma)\b/i;
// the longest run of words a sentence shares, in a row, with its passage (scripts/auto/lane.py, copied_run): more than 15 is the source's sentence, not ours
function anRun(text, passage) { const a = String(text).toLowerCase().match(/[a-z0-9]+/g) || [], b = String(passage).toLowerCase().match(/[a-z0-9]+/g) || []; let best = 0, prev = new Array(b.length + 1).fill(0);
  for (let i = 1; i <= a.length; i++) { const cur = new Array(b.length + 1).fill(0); for (let j = 1; j <= b.length; j++) if (a[i - 1] === b[j - 1]) { cur[j] = prev[j - 1] + 1; if (cur[j] > best) best = cur[j]; } prev = cur; } return best; }
// kind: "paper" where the passage is a paper's summary (never a flat fact from a summary: who was studied, or the doubt, must stand in the sentence)
// (2.33.2) read in the exam of the one more try: "DXM can have risks." and "Using any drug can have risks." name no risk at all
const AN_EMPTY = /\b(?:can|may|could|does|do|will)\s+(?:have|carry|pose|come\s+with|involve|bring)\s+(?:some\s+|many\s+|serious\s+|real\s+|its\s+own\s+|certain\s+)?(?:risks?|dangers?|harms?|downsides?)\s*[.!]?\s*$/i;
const AN_VAGUE = /\bdepend(?:s|ing)?\s+on\s+(?:(?:the|its|their|environmental|growth|various|several|many|different|certain|individual|other|personal|local|a\s+(?:number|range|variety)\s+of)\s+){0,3}(?:conditions|factors|circumstances|things)\b|\b(?:various|certain|several|different|a\s+(?:number|range|variety)\s+of)\s+(?:factors|conditions|circumstances|effects|substances|compounds|things|ways|reasons|risks|problems|issues)\b/i;
// (2.32.2) a later sentence whose own words stand, four fifths or more, in the sentences before it says nothing new: it is left out (anAgain)
const AN_STOPW = new Set("the and for with from that this these those than then also can could may might will would should does did has have had not but into over under about after before between during among per its it their they them people who what when where which how are was were been being his her our your one some any each other such only more most less very".split(" "));
export function anAgain(text, before) {
  const words = t => new Set((String(t).toLowerCase().match(/[a-z0-9][a-z0-9'-]*/g) || []).filter(w => (w.length > 2 && !AN_STOPW.has(w)) || /\d/.test(w)));
  const mine = words(text), have = new Set(before.flatMap(b => [...words(b)]));
  return mine.size >= 2 && [...mine].filter(w => have.has(w)).length >= 0.8 * mine.size;
}
export function anGate(text, quote, passage, kind) {
  // the word the answer opens with (Yes, No, It can ...) is the writer's reading of the question: the second reader judges it; the code reads the rest
  const t = anFlat(text).replace(/^(?:Yes|No|It can|It may|Sometimes|It depends|Not known|Unknown|Probably|Possibly)[.,:;]\s+/, ""), q = anFlat(quote), p = anFlat(passage), tw = anWords(t), qw = anWords(q);
  if (tw.length < 4 || tw.length > 34) return "its length";
  if (qw.length < 5 || qw.length > 80) return "its source's words are fewer than five or more than 80";
  if (!p.toLowerCase().includes(q.toLowerCase())) return "its source's words do not stand in the passage";
  if (/["“”]/.test(t)) return "a quotation mark";
  // (2.32.2; the senior author, 1 December 2026: "no repetitiveness and 100% specificity") a placeholder where a specific thing belongs says nothing at once
  if (AN_VAGUE.test(t)) return "a vague phrase (" + (t.match(AN_VAGUE) || [""])[0] + "): what it stands for is not named";
  if (AN_EMPTY.test(t)) return "it says there are risks and names none";
  if (AN_AMOUNT.test(t)) return "an amount"; if (AN_ADVICE.test(t)) return "advice, or the word safe"; if (AN_WAY.test(t)) return "a way of taking a drug, or of making it stronger";
  if (AN_STAKES.test(t) || AN_STAKES.test(q)) return "it is about dying, overdose, pregnancy, children or self-harm: never written at once";
  if (AN_MIX.test(t)) return "it is about taking drugs together: never written at once";
  if (anRun(t, p) > 15) return "it copies more than 15 words of its source in a row";
  // (2.38, decision 67 continued; instant-ans-0017) a summary that speaks of animals: the sentence says who was studied, whatever its doubt. A review's "this research has
  // revealed that sugar and sweet reward can not only substitute to addictive drugs" (research in laboratory rats, two sentences before) was given as "Sugar and sweet
  // rewards can act as substitutes for addictive drugs such as cocaine" to a reader asking whether sugar is as addictive as cocaine
  if (kind === "paper" && IA_ANIMAL.test(p) && !IA_ANIMAL.test(t) && !IA_SURE.test(t) && !/\bin (?:people|humans?|adults|patients|participants|volunteers|men|women|children|rats|mice|animals)\b/i.test(t)) return "its source speaks of animals: the sentence must say who was studied (in rats, in people)";
  if (kind === "paper" && !AN_HEDGE.test(t) && !/^(?:In|Among|Of|After|During)\b[^,]{2,90},/.test(t) && !/\bin (?:a|an|one|two|three|\d+|some|several|healthy|people|patients|adults|rats|mice|animals|laboratory|early|small)\b/i.test(t) && !/\b(?:associated with|linked (?:to|with)|link between|described|evidence)\b/i.test(t)) return "a flat fact from a paper's summary: it must say who was studied, or keep the summary's doubt";
  if (AN_PERSON.test(t)) return "a word for people that the site does not use";
  for (const n of anNums(t)) if (!anNums(q).has(n)) return "a number that is not in its source's words (" + n + ")";
  // ("no evidence to suggest that ..." states no doubt: its "suggest" is not one)
  const doubt = x => AN_HEDGE.test(x.replace(/\b(no|little|not enough|insufficient)\s+evidence\s+(?:to\s+suggest|suggesting|that\s+suggests?|to\s+indicate)\b/gi, "$1 evidence"));
  if (doubt(q) && !doubt(t)) return "its source says it with a doubt (may, can, some, reported) and the sentence does not";
  // (2.38, decision 67 continued; instant-ans-0016) "not only ... but" says more, not less: it is no "not". A review's "sugar and sweet reward can not only substitute to
  // addictive drugs, like cocaine, but can even be more rewarding" refused a sentence that said just that, twice. The word that counts is named, for the editor's reading
  { const neg = x => (String(x).replace(/\bnot\s+(?:only|just|merely)\b/gi, " ").match(AN_NEG) || [""])[0].toLowerCase(); const nq = neg(q), nt = neg(t);
    if (!!nq !== !!nt) return "a not, no or without that the sentence " + (nt ? "gained (" + nt + ")" : "lost (" + nq + ")"); }
  // (2.34, decision 59) "more research is needed" says how much is known, not more or less of an effect: it is not read as a word of more or less. The senior
  // author's question on cannabis and the brain fell so in the exam of 1 December: "Cannabis may have permanent effects on attention, memory, and learning, though
  // more research is needed" (the CDC's page says both). Every other word of more or less is read as before.
  const dirOf = x => AN_DIR.test(String(x).replace(/\b(?:more|further)\s+(?:research|stud(?:y|ies)|evidence|data|work|trials?)\b/gi, " "));
  if (dirOf(t) && !dirOf(q)) return "a word of more or less that its source's own words have none of";
  { const m = AN_FEW.exec(q); if (m && !AN_FEW.test(t)) return "its source says how seldom or how mild (" + m[0].toLowerCase() + ") and the sentence does not"; }
  const have = new Set(qw.map(anStem));
  for (const m of t.match(AN_MORE) || []) { const s = anStem(m.replace(/\s+to$/, "")); if (!have.has(s) && !q.toLowerCase().includes(m.toLowerCase())) return "a word that says more than its source's own words (" + m.toLowerCase() + ")"; }
  // most of what the sentence says must be its source's own: at least half of its longer words stand in the source's words
  const long = tw.filter(w => w.length > 4).map(anStem), hit = long.filter(s => have.has(s) || [...have].some(h => h.length > 4 && (h.startsWith(s) || s.startsWith(h)))).length;
  if (long.length >= 4 && hit / long.length < 0.34) return "most of its words are not its source's";   // (a third, since the second exam: plain words for a source's medical ones are what the site wants; the second reader judges the meaning)
  return "";
}
const AN_HEADS = [[/\b(?:feel|feels|feeling|like|effects?|high|trip|do to you|does it do)\b/i, /\b(?:feel|effects?|how it works|what it does|looks?|high)\b/i], [/\b(?:risks?|risky|danger\w*|harm\w*|bad for|side effects?|damage\w*|unsafe)\b/i, /\b(?:risks?|harms?|side effects?|dangers?|health|problems|long[- ]term)\b/i],
  [/\b(?:addict\w*|hooked|dependen\w*|habit|tolerance|withdraw\w*)\b/i, /\b(?:addict\w*|dependen\w*|tolerance|withdraw\w*)\b/i], [/\b(?:how long|last|lasts|duration|stay in|system|detect\w*|drug tests?|urine|show up)\b/i, /\b(?:how long|last|duration|detect\w*|test\w*|system)\b/i],
  [/\b(?:mix\w*|combin\w*|together|with alcohol|and alcohol)\b/i, /\b(?:mix\w*|combin\w*|other drugs|alcohol)\b/i], [/\b(?:what is|what are|what's)\b/i, /\b(?:what is|what are|about|overview|summary|background)\b/i], [/\b(?:legal|illegal|law|class)\b/i, /\b(?:law|legal|class)\b/i]];
const AN_META = /\b(?:passages?|the sources?|these sources|the texts?|the pages? (?:says?|do(?:es)? not)|is not (?:stated|mentioned|covered)|not (?:say|stated|explain|mention)\w* (?:here|above))\b/i;
// a name of a source at the start of a sentence, taken off (the page shows the source as a link beside it)
const AN_NAMED = new RegExp("^(?:According to [^,]{2,60},\\s+|(?:The\\s+)?(?:" + [...new Set(Object.values(AN_HOSTS).map(v => v[0].replace(/\s*\(.*$/, "")).concat(["World Health Organization", "Alcohol and Drug Foundation", "Food and Drug Administration", "page", "passage", "summary", "review", "study", "official page"]))].map(s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|") + ")\\s+(?:also\\s+)?(?:says|states|notes|reports|found|explains|warns)\\s+(?:that\\s+)?)(.{12,})$", "i");
const anPlain = t => { const m = AN_NAMED.exec(String(t)); return m ? m[1].charAt(0).toUpperCase() + m[1].slice(1) : String(t); };
const AN_WRITER = "You answer one question for Pharmakon, a free drug encyclopedia for the public, from the PASSAGES you are given and from nothing else: nothing from memory. JSON only.\n" +
  "Rules:\n- Write 1 to 4 short sentences in plain words a 14-year-old can read. The FIRST sentence answers the question itself. If the question can be answered with yes or no, begin it with Yes, No, It can, Sometimes, It depends or Not known.\n" +
  "- Each sentence states ONE fact that ONE passage states, and gives \"p\" (that passage's number) and \"quote\": 6 to 30 words copied EXACTLY, letter for letter, from that passage, that carry the whole fact.\n" +
  "- Never surer than the passage: where it says may, can, some, reported or not known, your sentence says so too. Never add how often, how much or how strong (most, often, usually, causes, severe, more, less) unless the quote has that word. Keep its not, no and without.\n" +
  "- State the fact itself and do not name the source in the sentence (never 'FRANK says', 'A review found'): the site shows the source as a link beside it. Say who was studied where the passage says it ('In rats, ...', 'In 16 healthy adults, ...'). Write about 'people', never 'you'.\n" +
  "- Never amounts or doses, never timing between uses, never ways of taking a drug or of making an effect stronger, no advice (never 'you should'), never the word safe. Person-first words: 'people who use cannabis', never 'users' or 'addicts'.\n" +
  "- Your own plain words, at most 28 words a sentence: never copy more than 12 words in a row from a passage. A plain word for a medical one is welcome ('ease' for 'ameliorate', 'feeling sick' for 'nausea'). Keep what the passage says of how seldom or how mild ('rare but serious', 'mild').\n" +
  "- Never mention the passages, the sources or what they do not say: write only what they DO say about the drug.\n" +
  // (2.34.2; the senior author, 2 December 2026, 13:48: "what kinds of hallucinations do users more often experience? our ai should be able to understand what
  // specifically ... the user would want to know") after the direct answer, the specifics a person asking would want next, where the passages state them
  "- After the first sentence, give the most specific facts the passages state that a person asking this would want to know next: which kinds or forms it takes, how often, how long it lasts, for whom or when it is more likely. Never a sentence that says again what an earlier one said.\n" +
  // (2.38, decision 67 continued; instant-ans-0016, "can kanna disturb sleep": told that its "not sleep disturbance" fell, the writer wrote nothing) a "No" or "Not known" that the
  // passages do not say is the writer's own: where they report the other direction of what was asked, that is the answer
  "- Begin with No or Not known ONLY where a passage itself says no, not, none or unknown about it. Where the passages speak of the other direction of what was asked (asked about harm, they report a benefit; asked about more, they report less), state what they report, with who was studied, and add no not or no of your own.\n" +
  "- If the passages answer only a PART of the question, answer that part and set complete to false. If they answer none of it, give an empty list: {\"sentences\": [], \"complete\": false}. Never answer a neighbouring question instead: passages about another drug, or about something else than what was asked, are not used.\n" +
  "Form: {\"sentences\": [{\"text\": \"...\", \"p\": 2, \"quote\": \"...\"}], \"complete\": true}. complete: true only if the sentences answer the whole of the question asked.";
const AN_CHECKER = "You check sentences written for the public against the passage each one is said to rest on. You are strict and you use only the passage, nothing you know. JSON only.\n" +
  "For each numbered SENTENCE say ok: true ONLY if every part of it is stated in its PASSAGE: the same drug, the same people or animals, the same strength (a 'may', 'can', 'some' or 'reported' in the passage must still be there; nothing that says how often, how much or how sure may be added), and nothing added from outside. " +
  "ok: false if it says more than the passage, if it turns a possibility into a fact, if it is about something the passage does not say, if it gives advice, or if you are not sure. Give \"why\" in a few words where ok is false.\n" +
  "Then \"answers\": true only if sentence 1 answers the QUESTION that was asked, or a real part of it, directly and for the drug asked about (not a neighbouring question, not another drug).\n" +
  "Form: {\"v\": [{\"i\": 1, \"ok\": true, \"why\": \"\"}], \"answers\": true}";
// one call to a model through OpenRouter: never above the price ceiling, never a provider that keeps or trains on what is sent. Gives { out, usd, ms } or { error }
async function anAsk(env, model, system, user, maxTokens, ms) {
  const get = env.FETCH || fetch, t0 = Date.now(), ctl = typeof AbortController === "function" ? new AbortController() : null, timer = ctl ? setTimeout(() => ctl.abort(), ms) : null;
  try {
    const price = AN.max[model]; if (!price) return { error: "no price ceiling" };
    const r = await get("https://openrouter.ai/api/v1/chat/completions", { method: "POST", signal: ctl ? ctl.signal : undefined,
      headers: { authorization: "Bearer " + String(env.OPENROUTER_API_KEY).trim(), "content-type": "application/json", "HTTP-Referer": "https://pharmakon.world", "X-Title": "Pharmakon" },
      body: JSON.stringify({ model, messages: [{ role: "system", content: system }, { role: "user", content: user }], max_tokens: maxTokens, temperature: 0, response_format: { type: "json_object" }, reasoning: { effort: "low" },   // (the first exam: a model that thinks before it writes ran out of room at 700 tokens and its JSON was cut)
        provider: { data_collection: "deny", allow_fallbacks: true, sort: "throughput", max_price: { prompt: price[0], completion: price[1] } }, usage: { include: true } }) });
    const text = await r.text(); if (r.status !== 200) return { error: "the model answered " + r.status, status: r.status, ms: Date.now() - t0 };
    const d = JSON.parse(text), raw = String((((d.choices || [])[0] || {}).message || {}).content || ""), usd = +((d.usage || {}).cost || 0) || 0;
    const a = raw.indexOf("{"), b = raw.lastIndexOf("}"); let out = null; try { out = a >= 0 && b > a ? JSON.parse(raw.slice(a, b + 1)) : null; } catch (e) { out = null; }
    return out ? { out, usd, ms: Date.now() - t0, tin: +((d.usage || {}).prompt_tokens || 0), tout: +((d.usage || {}).completion_tokens || 0) } : { error: "no JSON", usd, ms: Date.now() - t0 };
  } catch (e) { return { error: e && e.name === "AbortError" ? "the model did not answer in time" : "the model could not be reached" + (env.TRIAL ? " (" + String(e && e.message).slice(0, 120) + ")" : ""), ms: Date.now() - t0 }; }
  finally { if (timer) clearTimeout(timer); }
}
// may money be spent now? The key's own monthly limit is the end; before it, a straight line through the month, so that the last day still has its share.
// What OpenRouter says of the key is read at most every ten minutes (kept in Cloudflare's cache; never in the store: no write is spent on it).
const AN_KEY_NOTE = "https://pharmakon.world/__answer-key";
// (2.30) an answer once written is kept at the edge by a fingerprint of the question and of the two models (never the question's words): the same question
// is then answered in a moment and costs nothing. (2.32, decision 55) For a week, about the time the system takes to write the full answer or to rest the
// question: a reader who comes back to it meanwhile is shown the same short answer, free. "Nothing could be written" is kept for a day (until 2.31: an hour),
// and never where the sources were merely late. An answer the editor holds is never given again, kept or new (anHeld).
const AN_KEPT = "https://pharmakon.world/__answer-kept/", AN_KEEP_S = { a: 7 * 86400, none: 86400 };
// (2.32) the fingerprints of the answers the editor holds (data/auto/instant/shown.json, "wrong"; site/build.js lists them in the site's own file
// data/quick-held.json). Read at most every five minutes. Where the list cannot be read, nothing is written or given at once: no money is spent on an
// answer that might be one the editor held.
const AN_HELD_MEM = new WeakMap();
async function anHeld(env, url) {
  const A = env && env.ASSETS; if (!A || typeof A.fetch !== "function") return null;
  const had = AN_HELD_MEM.get(A); if (had && Date.now() - had.at < 300000) return had.set;
  try {
    const r = await A.fetch(new Request(new URL("/data/quick-held.json", url).href)); if (!r || r.status !== 200) return null;
    const d = await r.json(), list = d && Array.isArray(d.held) ? d.held : null; if (!list) return null;
    const set = new Set(list.filter(x => typeof x === "string" && /^[0-9a-f]{20}$/.test(x))); AN_HELD_MEM.set(A, { at: Date.now(), set }); return set;
  } catch (e) { return null; }
}
/* (2.34, decision 59; the senior author, 1 December 2026, 22:24: "instant accurate and complete responses: how ... we waste our ai tokens and fail and give no
   answers") The site's own checked answers as passages, read from the site's own file (data/checked.json, site/build.js checkedData) and not from the web: no
   wait, no robots, no search that hangs. Each checked answer is its question in people's words, its short answer, its But line and its How-we-know points, every
   point with the papers it rests on; its sentences were checked against those papers by readers who wrote none of them. Which answers: the ones the reader's
   page found nearest in meaning (Insight's own candidates, sent by their ids: nothing of the reader), and the drug's own answers that hold the question's key
   words. The gates and the second reader are the same as for an official page; the page shows each sentence with the papers under the point it rests on, and
   the checked answer itself one tap away. On only where AN_CHECKED is (its exam first). */
export const AN_CHECKED = { on: false };   // (its exam, instant-ans-0009, 1 December 2026: 22 answers of the 78 of instant-ans-0008 against 33 then; off: see docs/AUTOMATION.md, decision 59)
// (2.34) no model asked where no passage can answer (above, in answer): on where AN_SPARE is. (On from 1 December 2026, 23:40 Athens, the senior author's words of
// 22:54. It can only spare a call where no official page passage was chosen and no summary holds a key word: such a call gave nothing in every exam read.)
export const AN_SPARE = { on: true };
// (2.34.1) the generation of the gates and of what the server asks of the models: changed with every change of either, so that the edge's kept answers follow
export const AN_GEN = "2.38.1";   // (2.38) the gates of "not only", of the words of pregnancy and children, of growth's other senses, and the writer's No / Not known: what was kept under 2.37 is not given again
// (2.37, decision 67; on from 10 December 2026 at the senior author's word, "please make it instant": its exam, instant-ans-0014, is read in the next chat) a single
// study in people, and a paper found by one key word alone where fewer than two on the question hold a summary, are read for the answer at once; two papers in
// people are enough to write from. Off: the sources of 2.34.3 (reviews and trials on the question, under an official page or a review).
export const AN_STUDIES = { on: true };
const AN_CHECKED_MEM = new WeakMap();
async function anCheckedData(env, url) {
  const A = env && env.ASSETS; if (!A || typeof A.fetch !== "function") return null;
  const had = AN_CHECKED_MEM.get(A); if (had && Date.now() - had.at < 600000) return had.d;
  try {
    const r = await A.fetch(new Request(new URL("/data/checked.json", url).href)); if (!r || r.status !== 200) return null;
    const d = await r.json(); if (!d || typeof d.by !== "object" || typeof d.names !== "object" || typeof d.refs !== "object") return null;
    d.ids = new Map(); for (const [slug, list] of Object.entries(d.by)) for (const e of Array.isArray(list) ? list : []) if (Array.isArray(e) && /^cl_[a-z0-9_]{1,60}$/.test(String(e[0]))) d.ids.set(e[0], { slug, e });
    AN_CHECKED_MEM.set(A, { at: Date.now(), d }); return d;
  } catch (e) { return null; }
}
// one checked answer as passages of 110 words at most: the first holds its short answer and its But line; each part keeps which papers each of its sentences rests on
export function anCheckedParts(e) {
  const [id, q, short, but, how, all] = e, segs = [{ t: String(short), src: all }].concat(but ? [{ t: String(but), src: all }] : [], (Array.isArray(how) ? how : []).map(h => ({ t: String(h[0]), src: Array.isArray(h[1]) && h[1].length ? h[1] : all })));
  const out = []; let cur = [];
  for (const s of segs) { if (cur.length && anWords(cur.concat(s).map(x => x.t).join(" ")).length > 110) { out.push(cur); cur = []; } cur.push(s); }
  if (cur.length) out.push(cur);
  return out.map(p => ({ id, q: String(q), text: p.map(x => x.t).join(" "), segs: p, all }));
}
// the papers a sentence rests on: those under the part of the checked answer its quote stands in (the whole answer's, where it stands in none alone)
export function anCheckedSrc(segs, quote, all) {
  const q = anFlat(quote).toLowerCase(), hit = (segs || []).filter(s => anFlat(s.t).toLowerCase().includes(q));
  return [...new Set((hit.length ? hit.flatMap(s => s.src) : all) || [])];
}
// (2.32, decision 55) the day's counts of the answers written at once, for the senior author's measures (scripts/editor/metrics.py): how many were asked
// for, given (and of those, given from the edge), why none was, the time each took and the money. Numbers only, under "am:<day>": never a question or
// anything of a reader. A day of very many askings is counted no further than AN_COUNT_MAX, so that the store's writes are not spent on counting.
const AN_COUNT_MAX = 400, AN_COUNT_S = 120 * 86400;
async function anCount(env, ctx, o) {
  if (!env || !env.QUESTIONS || env.TRIAL) return;
  const go = (async () => {
    const k = "am:" + new Date().toISOString().slice(0, 10), m = (await env.QUESTIONS.get(k, "json")) || {};
    if ((m.asked || 0) + (m.held || 0) + (m.judged || 0) >= AN_COUNT_MAX) return;
    if (o.pm > 0) m.pm = (m.pm || 0) + Math.round(o.pm);   // (2.38, decision 67) searches PubMed's own index answered in Europe PMC's place
    if (o.only) { await env.QUESTIONS.put(k, JSON.stringify(m), { expirationTtl: AN_COUNT_S }); return; }
    if (o.judge) { m.judged = (m.judged || 0) + 1; if (o.usd > 0) m.jusd = Math.round(((m.jusd || 0) + o.usd) * 1e6) / 1e6; }   // (2.34.3) the papers list read by a model: how often, and its money
    else if (o.held) m.held = (m.held || 0) + 1;
    else {
      m.asked = (m.asked || 0) + 1;
      if (o.a) m.answered = (m.answered || 0) + 1;
      if (o.kept) m.kept = (m.kept || 0) + 1;
      if (o.none) { m.none = m.none && typeof m.none === "object" ? m.none : {}; const w = String(o.none).slice(0, 24); m.none[w] = (m.none[w] || 0) + 1; }
      if (typeof o.ms === "number" && o.ms >= 0) { m.ms = (m.ms || 0) + Math.round(o.ms); if (o.a && !o.kept) m.ms_a = (m.ms_a || 0) + Math.round(o.ms); }
      if (o.usd > 0) m.usd = Math.round(((m.usd || 0) + o.usd) * 1e6) / 1e6;
      if (Array.isArray(o.pg)) { m.pga = (m.pga || 0) + (+o.pg[0] || 0); m.pgg = (m.pgg || 0) + (+o.pg[1] || 0); m.pgl = (m.pgl || 0) + (+o.pg[2] || 0); }   // (2.34.4) official pages: asked for, there, still being read
    }
    await env.QUESTIONS.put(k, JSON.stringify(m), { expirationTtl: AN_COUNT_S });
  })().catch(() => {});
  if (ctx && typeof ctx.waitUntil === "function") { ctx.waitUntil(go); return; }
  await go;
}
// What was shown is kept for the editor's reading: OUR sentences, their sources and the day, 60 days, in the site's own store under "an:". Never the
// question, its words or anything of the reader (scripts/auto/fetch_questions.py --shown reads them; docs/AUTOMATION.md, decision 50).
const AN_SHOWN_S = 60 * 86400;
async function anMoney(env, cache) {
  if (env.AN_MONEY) return env.AN_MONEY;   // (the trials: a stand-in)
  try {
    if (cache) { const had = await cache.match(AN_KEY_NOTE); if (had) return await had.json(); }
    const r = await (env.FETCH || fetch)("https://openrouter.ai/api/v1/key", { headers: { authorization: "Bearer " + String(env.OPENROUTER_API_KEY).trim() } });
    if (r.status !== 200) return { ok: false, why: "the key was not accepted (" + r.status + ")" };
    const k = ((await r.json()) || {}).data || {}, limit = typeof k.limit === "number" ? k.limit : null, spent = +(k.usage_monthly != null ? k.usage_monthly : k.usage) || 0, left = typeof k.limit_remaining === "number" ? k.limit_remaining : null;
    const now = new Date(), days = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth() + 1, 0)).getUTCDate(), day = now.getUTCDate() + now.getUTCHours() / 24;
    // a key with no limit of its own is not used: the limit is what makes this safe to leave alone
    const line = limit == null ? 0 : limit * Math.min(1, (day + 1) / days), note = limit == null ? { ok: false, why: "the key has no monthly limit of its own" } : left != null && left < 0.01 ? { ok: false, why: "the key's limit is reached" }
      : spent > line ? { ok: false, why: "this month's share so far is spent (a straight line through the month)" } : { ok: true };
    if (cache) await cache.put(AN_KEY_NOTE, new Response(JSON.stringify(note), { headers: { "content-type": "application/json", "cache-control": "max-age=600" } }));
    return note;
  } catch (e) { return { ok: false, why: "the key could not be asked about" }; }
}
// an official page, read at once: only a host of the list, only where its robots.txt allows a reader that gives its name; kept a day
/* (2.34.4, decision 61; the senior author, 3 December 2026, 18:19: "this is too slow it takes fucking minutes to get a fucking response ... it should be as fast
   as the ai in google") An official page is READY BEFORE THE QUESTION. Until now each page was read from its own site at the moment of the question, within the
   2.6 seconds the sources have, and kept only at the one place of the network that read it: of the 30 questions readers asked from 1 to 3 December none was
   answered at once, 15 of the 25 of 3 December for want of sources. Now: a page read once is kept in the server's own store, for every place, for three weeks
   (AN_PG.KEPT_S), and read again behind a reply when it is older than five days; a page not kept is read within the time the answer has, and where that is not
   enough the reading is FINISHED BEHIND THE REPLY and kept, and the reply says more is coming (pending), so that the page's next asking, seconds later, has it; a
   page that could not be read is not asked for again for half an hour; one a robots.txt refuses is taken out of the store at once (a refusal is never gone
   around). The page asks for a drug's pages while the reader is still typing (/api/warm), and the system asks for every drug's each day (scripts/auto/warm.py).
   No gate changes and no model is asked anything else: the passages are the same pages', by the same reader (pageParts). At most AN_PG.DAY pages a day are
   written to the store (it also holds the questions readers send). */
export const AN_ANYWORD = { on: false };   // (decision 61) passages for a question whose words stand in no official passage: off until its exam has been read
export const AN_PG = { KEPT_S: 21 * 86400, FRESH_MS: 5 * 86400000, BEHIND_MS: 9000, NONE_S: 1800, DAY: 200 };
async function anPageRead(env, u, cache) {   // robots.txt first, then the page: { title, parts }, { refused: 1 }, or null where it could not be read
  const get = env.FETCH || fetch, opt = { headers: { "user-agent": AN.UA, accept: "text/html", "accept-language": "en" }, redirect: "follow" };
  const within = (p, ms) => Promise.race([p, new Promise(res => setTimeout(() => res(null), ms))]);
  // a host's robots.txt is kept a day at the edge (its status and text): one asking of it serves every page of the host that day, and halves a page's reading
  const rk = "https://pharmakon.world/__answer-robots?h=" + encodeURIComponent(u.hostname); let rob = null;
  if (cache) { try { const had = await cache.match(rk); if (had) rob = await had.json(); } catch (e) { rob = null; } }
  if (!rob) { const rb = await within(get("https://" + u.hostname + "/robots.txt", opt), 3000); if (!rb || rb.status >= 500) return null;
    rob = { s: rb.status, t: rb.status === 200 ? (await rb.text()).slice(0, 200000) : "" };
    if (cache) { try { await cache.put(rk, new Response(JSON.stringify(rob), { headers: { "content-type": "application/json", "cache-control": "max-age=86400" } })); } catch (e) { /* asked again next time */ } } }
  if (rob.s === 200 && !robotsAllows(rob.t, u.href, "pharmakon")) return { refused: 1 };                    // a refusal is never gone around
  if (rob.s === 401 || rob.s === 403) return { refused: 1 };                                                // the site does not answer a reader like ours: not asked for its pages either
  const r = await within(get(u.href, opt), AN_PG.BEHIND_MS); if (!r || r.status !== 200 || !/html/i.test(String(r.headers.get("content-type") || "html"))) return null;
  const html = (await r.text()).slice(0, 900000), title = anText((/<title\b[^>]*>([\s\S]*?)<\/title\s*>/i.exec(html) || ["", ""])[1]).split(/\s[|–—-]\s/)[0].slice(0, 120), { parts, us } = pageRead(html);
  return parts.length ? { title, parts, us } : null;   // (2.35) us: its sentences with what each hangs on (pageRead), for the page's own words shown at once
}
async function anPage(env, cache, address, left, ctx, ahead) {   // ahead: asked for before any question (/api/warm): nothing is waited for
  let u; try { u = new URL(address); } catch (e) { return null; }
  const body = AN_HOSTS[u.hostname]; if (!body || u.protocol !== "https:" || u.username || u.port || address.length > 300) return null;
  const note = "https://pharmakon.world/__answer-page?u=" + encodeURIComponent(u.href), kv = env.QUESTIONS && !env.TRIAL ? env.QUESTIONS : null;
  const page = d => Object.assign({ u: u.href, chip: body[0], tier: body[1], title: d.title, parts: d.parts }, Array.isArray(d.us) ? { us: d.us } : {});
  const behind = p => { const q = Promise.resolve(p).catch(() => null); try { if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(q); } catch (e) { /* no context: it runs on by itself */ } };
  const edge = (d, s) => (cache ? cache.put(note, new Response(JSON.stringify(d), { headers: { "content-type": "application/json", "cache-control": "max-age=" + s } })).catch(() => null) : null);
  try {
    const kkey = "op:" + await keyOf(u.href);
    const store = async d => {   // the store's own count of the day's pages: it also holds readers' questions, and its writes a day are few
      if (!kv) return; const dk = "opn:" + new Date().toISOString().slice(0, 10), n = +(await kv.get(dk)) || 0; if (n >= AN_PG.DAY) return;
      await kv.put(kkey, JSON.stringify(d), { expirationTtl: AN_PG.KEPT_S }); await kv.put(dk, String(n + 1), { expirationTtl: 3 * 86400 }); };
    const read = async () => {
      const d = await anPageRead(env, u, cache);
      if (d && d.refused) { await edge({ none: 1 }, 86400); if (kv) await kv.delete(kkey).catch(() => null); return null; }
      if (!d) { await edge({ none: 1 }, AN_PG.NONE_S); return null; }
      const keep = Object.assign({ title: d.title, parts: d.parts, at: Date.now() }, Array.isArray(d.us) ? { us: d.us } : {}); await edge(keep, 86400); await store(keep).catch(() => null); return keep; };
    let d = null;
    if (cache) { const had = await cache.match(note); if (had) d = await had.json(); }
    if (d && d.none) return null;                                                          // tried a little while ago and not read
    if (!(d && d.parts) && kv) { d = await kv.get(kkey, "json").catch(() => null); if (d && d.parts) behind(edge(d, 86400)); }
    if (d && d.parts) { if (kv && (!d.at || Date.now() - d.at > AN_PG.FRESH_MS || !Array.isArray(d.us))) behind(read()); return page(d); }   // kept: used at once; an old copy is read again behind the reply (2.35: also one kept before its sentences were kept with what they hang on)
    const p = read();
    if (ahead) { behind(p); return { pending: 1 }; }
    const got = await Promise.race([p, new Promise(res => setTimeout(() => res(undefined), Math.max(300, left())))]);
    if (got === undefined) { behind(p); return { pending: 1 }; }                            // not in time for this reply: finished behind it, and kept for the next asking
    return got ? page(got) : null;
  } catch (e) { return null; }
}
/* (2.34.4) /api/warm: the page asks for a drug's official pages while the reader is still typing, and the system for every drug's each day, so that they are in
   the store when a question comes. The same addresses the answer would read (official bodies' own hosts only: AN_HOSTS), nothing of the reader, no model, nothing
   waited for: { ok, had, pending }. */
async function warm(request, url, env, ctx) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  const origin = request.headers.get("origin");
  if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
  let body = null; try { const t = await request.text(); if (t.length > 3000) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
  const off = []; for (const a of (Array.isArray(body && body.off) ? body.off : []).slice(0, 8)) { let u = null; try { u = new URL(String(a)); } catch (e) { u = null; } if (u && u.protocol === "https:" && AN_HOSTS[u.hostname] && !off.includes(u.href)) off.push(u.href); }
  if (!off.length) return json({ ok: true, had: 0, pending: 0 });
  let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  const got = await Promise.all(off.slice(0, AN.PAGES + 2).map(a => anPage(env, cache, a, () => 0, ctx, true)));
  return json({ ok: true, had: got.filter(x => x && x.parts).length, pending: got.filter(x => x && x.pending).length });
}
/* (2.35, decision 62; the senior author, 3 December 2026, 18:19: "it should be as fast as the ai in google") The official pages' OWN WORDS, at once, by FIXED
   RULES: no model is asked, nothing is spent, nothing is written by us. From 1 to 3 December readers asked for a short answer at once 30 times and got none:
   two models in a row take seconds and half their drafts fall to the gates. The pages, though, are in the server's store before the question (AN_PG, warm.py).
   For each official page about the drug, the one sentence (or the 15 words of it the rules allow: iaWindow) that holds every key word of the question, read
   as the page itself sets it out (pageRead: under which heading, as an item of which list); one a page, three pages at most, the health services first.
   Never a sentence about amounts, advice or safety, ways of taking, dying, overdose, pregnancy, children, self-harm or drugs together (the bar of the answer
   written at once: AN_AMOUNT, AN_ADVICE, AN_WAY, AN_STAKES, AN_MIX), nor a word for people the site does not use (AN_PERSON), nor one under a heading or a
   list about myths or what people believe. A question about what a drug is or does, with no key word: the first sentence under the page's heading for it.
   The page shows the words at once, each with its page as a link, and the short answer written from the sources takes their place when it has passed every
   gate. Nothing of the reader's is kept: the drug's names and key words come in, as for the papers. */
export const OWN = { on: true, PAGES: 3, MS: 1500 };
const OWN_VERBS = /^(?:feel|feels|felt|get|gets|got|become|becomes|became|see|sees|hear|hears|happen|happens|happened|stop|stops|start|starts|keep|keeps|go|goes|come|comes|cause|lead|last|lasted|stay|stays|stayed|show|shows|make|made|give|gave|reduce|raise|increase|harm|harms|damage|affect|affected|change|changed|depend|depends|include|includes|contain|contains|mean|means|need|needs|act|acts|work|works|slow|slows|speed|speeds|lower|lowers|bring|brings|tend|tends|report|reported)$/;
// (read in the first trial, own-0001) never: what people believe, myths; a page's own furniture (a date, "learn more", a list of its sections or references);
// a medicine leaflet's boilerplate or advice to see a doctor; a sentence that names no effect ("a variety of side effects have been reported")
const OWN_NOT = /\b(?:myths?|misconceptions?|rumou?rs?|not true|false|fake news|people (?:think|believe|say)|some say|you may have heard|it(?:'|’)s often said|claims?)\b/i;
const OWN_META = /\b(?:last (?:published|updated|reviewed|modified)|page last|updated on|published on|date modified|learn more|read more|find out more|click here|download|sign up|subscribe)\b|^(?:learn|read|find out|see|visit|click|download|watch|sign up|call|contact|get help|search)\b/i;
const OWN_SKIP_HEAD = /\b(?:on this page|contents|in this section|related(?: links| pages| content)?|see also|page details|references?|sources?|bibliography|further reading|citations?|path2help|resources|help and support|get help|find help|support services|contact us|feedback|share)\b/i;
const OWN_BOILER = /\b(?:like all medicines|not everyone gets them|these are not all the side effects|talk to (?:a|your)|speak to (?:a|your)|ask (?:a|your) (?:doctor|pharmacist)|call (?:111|999|911|112|000|a doctor|your doctor)|see (?:a|your) (?:doctor|gp)|seek (?:medical )?(?:help|advice|attention)|if you(?:'re| are) worried)\b/i;
const OWN_EMPTY = /^(?:a\s+(?:number|range|variety)\s+of|various|several|many|some|other)\s+(?:\w+\s+){0,2}(?:effects|problems|symptoms|risks|harms|dangers)\s+(?:of\s+[\w-]+\s+)?(?:have been|has been|are|can be|may be)\s+(?:reported|described|seen|possible|found)\s*\.?$/i;
// a key word in another sense ("long-lasting", "last published"; "driving when high", "high doses"), or about another drug ("opioid withdrawal" on a page
// about kratom): it does not count
const OWN_OTHER = { last: /\blong-lasting\b|\blast(?:ing)? (?:published|updated|reviewed|modified|year|month|week|time|night)\b|\bthe last\b|\bat last\b|\blast resort\b/gi,
  duration: /\blong-lasting\b/gi,
  high: /\b(?:driv\w*|drove)\s+(?:when|while)\s+high\b|\bhigh(?:er)?[- ](?:risk|doses?|levels?|blood|amounts?|concentrations?|temperature|pressure|potency|quality|school|strength)\b/gi };
const OWN_DRUGS = /\b(opioid|opiate|alcohol|nicotine|tobacco|benzodiazepine|heroin|cocaine|methamphetamine|amphetamine|cannabis|caffeine)s?\s+(withdrawal|addiction|dependence|use disorder|overdoses?|cravings?)\b/gi;
// (own-0002) never: making a high stronger ("can intensify the highs of ... opioids"); a way of taking compared ("effects are much slower if you take it by
// mouth"); a section about mixing, overdose, amounts or ways of taking (its items are about that, whatever their own words)
const OWN_BOOST = /\b(?:intensif\w*|increas\w*|enhanc\w*|boost\w*|strengthen\w*|amplif\w*|prolong\w*)\s+(?:the\s+)?(?:high|highs|effects?|buzz)\s+of\b/i;
const OWN_ROUTE = /\b(?:by mouth|orally|swallow\w*|snort\w*|sniff\w*|inject\w*|smok\w*|vap(?:e|es|ed|ing)|inhal\w*|intraven\w*|intranasal\w*|rectal\w*|sublingual\w*|plug(?:ged|ging)?|boof\w*)\b/i;
const OWN_CMP = /\b(?:faster|slower|quicker|sooner|stronger|weaker|longer|shorter|than|much (?:more|less))\b|\bif you (?:take|use|smoke|snort|inject|swallow|sniff|vape)\b/i;
const OWN_SECTION = /\b(?:mix\w*|combin\w*|together|dos(?:e|es|ing|age)|how to take|how (?:do )?people take|taking it|ways? (?:of|to) tak\w*|routes?|overdos\w*|emergenc\w*)\b/i;
const OWN_FEEL = /^(?!.*\bside effects?\b).*\b(?:feel|feels|feeling|effects?|what it does|how it works|high|trip)\b/i;
const OWN_LEAD_IN = /^(?:however|but|also|moreover|furthermore|additionally|so|and|thus|therefore|in addition),?$/i;
export function anOwn(pages, find, hint) {
  const G0 = (find.groups || []).filter(g => g && g.length), G = G0.map(iaGroupStems), all = [...new Set(G.flat())], names = (find.names || []).concat(find.also || []);
  // the drug's own names, and the short ones papers and pages also use for it ("pcp" for "phencyclidine": FIND_CTX)
  const own = [...new Set((find.names || []).flatMap(n => [n].concat(Object.keys(FIND_CTX).filter(k => FIND_CTX[k].split(" ").includes(n)))).map(x => String(x).toLowerCase()))];
  const ownRe = own.length ? new RegExp("(?:^|[^a-z0-9])(?:" + own.map(iaRe).join("|") + ")(?:$|[^a-z0-9])", "i") : /$^/;
  const otherDrug = t => String(t).replace(OWN_DRUGS, (m, d) => (names.some(n => String(n).toLowerCase().startsWith(d.toLowerCase())) ? m : " "));
  const lows = t => String(t).toLowerCase().replace(/[‐-―−]/g, "-").split(/\s+/).map(x => x.replace(/’/g, "'").replace(/[^a-z0-9'/-]/g, "").replace(/^['-]+|['-]+$/g, ""));
  const bad = t => OWN_BOOST.test(t) || (OWN_ROUTE.test(t) && OWN_CMP.test(t)) || AN_AMOUNT.test(t) || AN_ADVICE.test(t) || AN_WAY.test(t) || AN_STAKES.test(t) || AN_MIX.test(t) || AN_PERSON.test(t) || OWN_NOT.test(t) || OWN_META.test(t) || OWN_BOILER.test(t) || OWN_EMPTY.test(t) || AN_VAGUE.test(t) || AN_EMPTY.test(t) || /\?\s*$/.test(t);
  const leadBad = t => AN_AMOUNT.test(t) || AN_ADVICE.test(t) || AN_WAY.test(t) || AN_STAKES.test(t) || AN_MIX.test(t) || AN_PERSON.test(t) || OWN_NOT.test(t) || OWN_META.test(t) || OWN_BOILER.test(t);   // (a list's lead-in sets what its items are about: "It has a number of effects:" is a fine one)
  const words = t => String(t).split(/\s+/).filter(Boolean).length;
  const out = [], seen = new Set();
  pages.forEach(pg => {
    if (out.length >= OWN.PAGES || !pg || !Array.isArray(pg.us)) return;
    const about = ownRe.test(String(pg.title || "")) || ownRe.test(decodeURIComponent(String(pg.u || "").replace(/^https:\/\/[^/]+/, "")).replace(/[-_/]+/g, " "));   // (a page about the drug itself, by its title or address)
    let best = null;
    pg.us.forEach((g, gi) => {
      const head = String(g && g.h || ""), sub = String(g && g.b || ""), lead = String(g && g.l || "");
      if (!g || !Array.isArray(g.u) || OWN_NOT.test(head + " " + sub + " " + lead) || OWN_SKIP_HEAD.test(head) || OWN_SKIP_HEAD.test(sub)) return;
      if (OWN_SECTION.test(head + " " + sub) || AN_STAKES.test(head + " " + sub) || AN_MIX.test(head + " " + sub) || AN_AMOUNT.test(head + " " + sub)) return;
      // what it is or does, asked with no key word: only under the page's own heading for it ("How does it make you feel?", "Effects"; "What is ketamine?", "About PCP")
      const under = !!hint && (hint === "what" ? [head, sub].some(h => { const left = lows(h).filter(w => w && !/^(?:what|is|are|about|the|a|an)$/.test(w) && !own.some(n => w === n || w === n + "s")); return /^(?:what (?:is|are)|about)\b/i.test(h.trim()) && ownRe.test(h) && !left.length; })
        : OWN_FEEL.test(head) || OWN_FEEL.test(sub));
      g.u.forEach((x, ui) => {
        let text = String(x[0] || ""); const item = x[1] === 1, frag = item && /^[a-z]/.test(text);
        if (!text || bad(text) || (item && lead && leadBad(lead))) return;
        if (frag && (!lead || words(lead) > 10)) return;                                                           // (a piece of a list stands only with the short line that leads in to it)
        if (!about && !ownRe.test(text)) return;                                                                    // (a page about another drug: only a sentence that names this one)
        const toks = text.split(/\s+/).filter(Boolean), lt = lows(otherDrug(text)); if (lt.length !== toks.length || toks.length < 3) return;
        let span = null;
        if (G.length) {
          const ltOf = (st, gw) => { let t = otherDrug(text); if (st.other) t = t.replace(st.other, " "); for (const w of gw) if (OWN_OTHER[w]) t = t.replace(OWN_OTHER[w], " "); return lows(t); };
          if (!G.every((st, i) => st.some(sm => iaHasIn(sm, ltOf(st, G0[i]))))) return;                             // every key word of the question stands in it, in its own sense
          const firsts = [], lasts = [];
          G.forEach((st, i) => { const l2 = ltOf(st, G0[i]); let k = -1, e = -1; for (const sm of st) { const j = iaAt(sm, l2); if (j >= 0 && (k < 0 || j < k)) { k = j; e = j + (sm.includes(" ") ? sm.split(" ").length - 1 : 0); } } if (k >= 0) { firsts.push(k); lasts.push(e); } });
          if (!firsts.length) return; span = [Math.min(...firsts), Math.max(...lasts)];
        } else {
          if (!under || ui > 0 || x[2] !== 1 || (hint === "what" && !ownRe.test(text))) return;                     // the first sentence under that heading
          span = [0, Math.min(3, toks.length - 1)];
        }
        const w = iaWindow(toks, span[0], span[1], { stems: all, names, any: true, verbs: OWN_VERBS, from0: item, head: !G.length }); if (!w) return;
        let ws = toks.slice(w[0], w[1] + 1), pre = w[0] > 0;
        if (ws.length > 3 && OWN_LEAD_IN.test(ws[0])) { ws = ws.slice(1); pre = true; }                            // ("However, people have ...": the word that points back is left out)
        let q = (pre ? "…" : "") + ws.join(" ").replace(/^[,;:\s]+|[,;:.\s]+$/g, "") + (w[1] < toks.length - 1 ? "…" : "");
        if (frag) { const lq = lead.replace(/[:\s]+$/, ""); if (words(lq) + ws.length > 15) return; q = lq + " … " + q.replace(/^…/, ""); }   // (the page's own lead-in, then the item: its words in its order)
        const score = w[2] + (under ? 6 : 0) + (x[2] === 1 ? 2 : 0) + (about ? 1 : 0) - gi * 0.05;
        if (!best || score > best.score) best = { score, q, h: head.slice(0, 80), s: text, l: item ? lead : "" };
      });
    });
    const key = best ? best.q.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim() : "";
    if (best && !seen.has(key)) { seen.add(key); out.push({ q: best.q, h: best.h, chip: pg.chip, u: pg.u, t: pg.title, s: best.s, l: best.l }); }
  });
  return out;
}
/* POST /api/own: the drug's names and key words (as for /api/answer), the official pages about the drug; the pages' own words by the rules above, in about a
   second. A question the short answer never answers at once (amounts, dying, pregnancy, children, self-harm, drugs together, the law, prices) gets nothing. */
async function own(request, url, env, ctx) {
  if (request.method !== "POST") return json({ ok: true, on: OWN.on || env.OWN === "1" });
  if (!(OWN.on || env.OWN === "1")) return json({ ok: true, off: true });
  const origin = request.headers.get("origin");
  if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
  let body = null;
  try { const t = await request.text(); if (t.length > 4000) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
  const r = readAnswer(body); if (r.error) return json({ ok: false, error: r.error }, 422);
  const check = /^publishing/.test(String(request.headers.get("x-pharmakon-check") || "")), began = Date.now();
  const tally = o => (check || !env.QUESTIONS || env.TRIAL ? null : (async () => { const k = "am:" + new Date().toISOString().slice(0, 10), m = (await env.QUESTIONS.get(k, "json")) || {};
    if ((m.asked || 0) + (m.held || 0) + (m.judged || 0) + (m.own || 0) >= AN_COUNT_MAX) return; m.own = (m.own || 0) + 1; if (o.n) m.owng = (m.owng || 0) + 1; m.ownms = (m.ownms || 0) + o.ms;
    await env.QUESTIONS.put(k, JSON.stringify(m), { expirationTtl: AN_COUNT_S }); })().catch(() => null));
  const done = o => { const p = tally({ n: (o.own || []).length, ms: Date.now() - began }); if (p && ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(p); return json(Object.assign(o, check ? { ms: Date.now() - began } : {})); };
  if (r.held || r.noq) return done({ ok: true, own: [], none: "held" });
  let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  if (r.off.length < 2) { const n = (r.find.names.find(x => /^[a-z]{5,24}$/.test(x)) || ""); if (n) for (const a of ["about-" + n, "side-effects-of-" + n, "common-questions-about-" + n]) r.off.push("https://www.nhs.uk/medicines/" + n + "/" + a + "/"); }
  const left = () => OWN.MS - (Date.now() - began);
  const got = await Promise.all(r.off.slice(0, AN.PAGES + 2).map(a => anPage(env, cache, a, left, ctx)));
  const pages = got.filter(x => x && x.parts), pending = got.filter(x => x && x.pending).length;
  pages.sort((a, b) => (a.tier || 9) - (b.tier || 9));
  // (own-0001: "what does ketamine feel like" got the page's lines on what it is cut with and on the law) a question with no key word: how it feels, or what it is
  // (own-0002: "what is 2c-b-fly" was sent as 2C-B, a name inside a longer one, and got 2C-B's page) a name the question holds only inside a longer name: nothing
  const qt = String(r.q).toLowerCase().match(/[a-z0-9][a-z0-9-]*/g) || [];
  if (r.find.names.length && r.find.names.every(n => { const hits = qt.filter(t => t === n || t.startsWith(n + "-")); return hits.length && hits.every(t => t !== n); })) return done({ ok: true, own: [] });
  const hint = r.find.groups.length ? null : /\b(?:feel|feels|like|high|effects?|do to you|does it do|trip)\b/i.test(r.q) ? "feel" : /\b(?:what is|what are|what's|whats)\b/i.test(r.q) ? "what" : null;
  const list = anOwn(pages, r.find, hint).map(x => (env.TRIAL ? x : { q: x.q, h: x.h, chip: x.chip, u: x.u, t: x.t }));   // (the whole sentence and its list's line: for a trial's own reading only, never to a reader)
  return done(Object.assign({ ok: true, own: list }, pending ? { more: 1 } : {}, check ? { pg: [Math.min(r.off.length, AN.PAGES + 2), pages.length, pending] } : {}));
}
export function readAnswer(body) {
  const rq = readQuestion(body); if (rq.error) return { error: rq.error };
  const rf = readFind(body); if (rf.error) return { error: rf.error };
  const off = []; for (const a of (Array.isArray(body && body.off) ? body.off : []).slice(0, 6)) { let u = null; try { u = new URL(String(a)); } catch (e) { u = null; } if (u && u.protocol === "https:" && AN_HOSTS[u.hostname] && !off.includes(u.href)) off.push(u.href); }
  // by title only for the papers (readFind, noq): the law, prices, drug tests, pregnancy, children, dying. Of those, a question about a drug TEST may still be
  // answered here from official pages, which say how long a drug can be found; the others get nothing written
  const tests = /^(?:urine|test|tests|tested|testing|screen\w*|detect\w*|excretion|clearance)$/i, all = rf.names.concat(rf.also || [], rf.words);
  const onlyTests = rf.noq && !(body && (body.t === 1 || body.t === true)) && !rf.gen && !all.some(t => FIND_TITLES.test(t) || FIND_DEATH.test(t)) && rf.words.filter(w => FIND_NOT_RESEARCH.test(w)).every(w => tests.test(w));
  // (2.34) c: the checked answers the reader's page found nearest in meaning, by their ids (never anything of the reader)
  const c = [...new Set((Array.isArray(body && body.c) ? body.c : []).slice(0, 8).map(String).filter(x => /^cl_[a-z0-9_]{1,60}$/.test(x)))].slice(0, 6);
  return { q: rq.q, find: rf, off: off.slice(0, 4), c, again: !!(body && (body.again === 1 || body.again === true)), held: rf.held || AN_STAKES.test(rq.q) || AN_MIX.test(rq.q) || /\b(?:how much|how many|dose|dosage|mg|milligrams?|grams?)\b/i.test(rq.q), noq: rf.noq && !onlyTests, tests: onlyTests };
}
async function answer(request, url, env, ctx) {
  if (request.method !== "POST") return json({ ok: true, off: !String((env && env.OPENROUTER_API_KEY) || "").trim() });
  if (!String((env && env.OPENROUTER_API_KEY) || "").trim()) return json({ ok: true, off: true });
  const origin = request.headers.get("origin");
  if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
  let body = null;
  try { const t = await request.text(); if (t.length > 4000) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
  const r = readAnswer(body); if (r.error) return json({ ok: false, error: r.error }, 422);
  // (2.32) the publishing's own check (scripts/auto/live_check.py) says so in a header, and is not counted among the readers' askings
  // (2.34.4) "publishing fresh": the check asks for an answer WRITTEN NOW (no kept copy is given), and is told how many official pages were there and the time:
  // so that every publishing shows what a reader with a new question gets on the live site (from 1 to 3 December: nothing, 30 times, and no check showed it)
  const checkBy = String(request.headers.get("x-pharmakon-check") || ""), check = checkBy === "publishing" || checkBy === "publishing fresh", fresh = checkBy === "publishing fresh", count = o => (check ? null : anCount(env, ctx, o));
  if (r.held || r.noq) { await count({ held: 1 }); return json({ ok: true, none: "held" }); }
  if (r.tests) r.find = Object.assign({}, r.find, { noq: false });   // (the papers' summaries are read for it here, as for any question)
  const began = Date.now(), trial = !!env.TRIAL, notes = [], say = s => { if (trial) notes.push(s); };
  let cache = env.CACHE || null; if (!cache) { try { cache = (typeof caches !== "undefined" && caches.default) || null; } catch (e) { cache = null; } }
  // the same question, asked again within the week: what was written (or, within the day, that nothing could be) is given again, and no model is asked
  const later = p => { try { if (ctx && typeof ctx.waitUntil === "function") { ctx.waitUntil(p); return null; } } catch (e) { /* no context: waited for below */ } return p; };
  const broad = AN_FACETS.on || env.AN_FACETS === "1" ? anKind(r.q, r.find) : null, kind = broad ? broad.kind : "";   // (2.33) a broad question, written by its parts (anKind)
  const ckOn = AN_CHECKED.on || env.AN_CHECKED === "1";   // (2.34, decision 59) the site's own checked answers as passages
  // (2.34.1) the gates' own generation is part of the key: after a change of the gates, what was kept under the old ones (above all "nothing could be written") is not given again
  const hk = cache && !trial ? AN_KEPT + await keyOf("an|" + AN_GEN + "|" + (env.AN_WRITER || AN.writer) + "|" + (env.AN_CHECKER || AN.checker) + "|" + r.q.toLowerCase() + "|" + r.find.names.join(",") + "|" + r.off.join(",") + (kind ? "|parts" : "") + (ckOn ? "|checked|" + r.c.join(",") : "")) : "";
  const keep = async (o, seconds) => { if (hk && seconds) { try { const w = later(cache.put(hk, new Response(JSON.stringify(o), { headers: { "content-type": "application/json", "cache-control": "max-age=" + seconds } }))); if (w) await w; } catch (e) { /* not kept: written anew next time */ } } return json(o); };
  // (2.32) every reply from here on is counted (anCount): given or not, why not, how long it took, what it cost
  let spent = 0, pgc = null, pmN = 0;   // pgc: (2.34.4) the official pages of this asking: asked for, there, still being read; pmN: (2.38) searches PubMed answered in Europe PMC's place
  const fin = async (o, seconds) => { await count(Object.assign({ a: !!o.a, kept: !!o.kept, none: o.none, ms: Date.now() - began, usd: spent }, pgc ? { pg: pgc } : {}, pmN ? { pm: pmN } : {}));
    if (check && pgc) o = Object.assign({}, o, { pg: pgc, ms: Date.now() - began }); return seconds && !fresh ? keep(o, seconds) : json(o); };
  const held = await anHeld(env, url); if (!held) return fin(Object.assign({ ok: true, none: "hold list" }, trial ? { why: "the editor's list of held answers could not be read" } : {}));
  // (a kept answer the editor has since held is not given; that nothing was given because the editor held an answer stands only while that answer is still held)
  if (hk && !fresh) { try { const had = await cache.match(hk); if (had) { const o = await had.json(); if (o && o.ok === true && !(o.a && held.has(o.a.fp)) && !(o.hfp && !held.has(o.hfp))) return fin(Object.assign(o, { kept: 1 })); } } catch (e) { /* no kept copy: written anew */ } }
  const money = await anMoney(env, cache); if (!money.ok) return fin(Object.assign({ ok: true, none: "money" }, trial || check ? { why: money.why } : {}));
  // 1. the sources, side by side: official pages about the drug and the summaries of the papers on the question
  // a medicine: the NHS's own pages about it, by its name ("about", "side effects", "common questions"). Asked for where the list gave fewer than two
  // pages; a name the NHS has no page for answers "not found", and nothing is read
  if (r.off.length < 2) { const n = (r.find.names.find(x => /^[a-z]{5,24}$/.test(x)) || ""); if (n) for (const a of ["about-" + n, "side-effects-of-" + n, "common-questions-about-" + n]) r.off.push("https://www.nhs.uk/medicines/" + n + "/" + a + "/"); }
  const left = () => AN.SRC_MS - 600 - (Date.now() - began);
  const pstop = typeof AbortController === "function" ? new AbortController() : null;
  const papersP = findPapers(env, Object.assign({}, r.find, { ab: true }), 4, ctx, pstop ? pstop.signal : undefined).catch(() => null);
  const ckP = ckOn ? anCheckedData(env, url).catch(() => null) : null;
  const pagesAll = await Promise.all(r.off.slice(0, AN.PAGES + 2).map(a => anPage(env, cache, a, left, ctx)));
  // (2.34.4) pages: the ones read or kept; pending: the ones still being read behind this reply (kept for the page's next asking)
  const pages = pagesAll.filter(x => x && x.parts), pending = pagesAll.filter(x => x && x.pending).length;
  pgc = [Math.min(r.off.length, AN.PAGES + 2), pages.length, pending];
  const stems = [...new Set(r.find.groups.flat().flatMap(iaNearStems))], names = r.find.names.concat(r.find.also || []).flatMap(n => nameForms(n.split(" ")[0]));
  // (2.34.3) a phrase key word: its words in a row; or, in a passage of a page about the drug or a summary already found about the question, its last word
  // ("visual and auditory hallucinations" for "visual hallucinations": with the phrase alone, no passage of four official pages was chosen in instant-ans-0012)
  const anHas = (ws, st) => (iaPhr(st) ? iaAt(st, ws) >= 0 || ws.some(x => x.startsWith(st.split(" ").pop())) : ws.some(x => x.startsWith(st)));
  const score = (head, text) => { const w = anWords((head + " " + text).toLowerCase()), hw = anWords(String(head).toLowerCase());
    let s = 0; for (const st of stems) { if (anHas(w, st)) s += 2; if (anHas(hw, st)) s += 1; } if (names.some(n => w.includes(n))) s += 0.5; return s; };
  // what kind of thing the question asks for, and the headings official pages put that under: a passage under such a heading is nearer the question
  const wide = kind || ((AN_TRY2.on || env.AN_TRY2 === "1") && anKind(r.q, r.find));   // (2.33.2) a broad question's passages, by its headings, whether or not it is written by its parts: "What does ketamine do?" got no passage of three pages
  const hint = AN_HEADS.filter((h, i) => h[0].test(r.q) || (wide && (i === 0 || i === 1 || i === 5))).map(h => h[1]), under = head => (hint.some(h => h.test(String(head))) ? 2 : 0);   // (2.33: a broad question: what it feels like, its risks, what it is)
  const cands = [], refs = [];
  for (const pg of pages.filter(Boolean)) { const ri = refs.push({ k: "page", chip: pg.chip, u: pg.u, t: pg.title, tier: pg.tier }) - 1;
    pg.parts.map(x => ({ ri, head: x.head, text: x.text, s: score(x.head, x.text) + under(x.head) + (pg.tier === 1 ? 0.3 : 0) })).filter(x => x.s >= 2).sort((a, b) => b.s - a.s).slice(0, 4).forEach(x => cands.push(x)); }
  /* (2.34.4, decision 61; OFF until its exam has been read: it changes what the models are asked) A question whose words stand in NO passage of the drug's
     official pages ("does pcp make people have superhuman powers": the pages speak of strength and of feeling no pain): until now no passage was chosen and no
     model was asked. With AN_ANYWORD the pages' passages under their headings for how the drug feels, its risks and what it is are given, as for a broad
     question, two a page: the writer answers only where they answer what was asked (its rule: never a neighbouring question), and the second reader says whether
     they do. */
  if ((AN_ANYWORD.on || env.AN_ANYWORD === "1") && stems.length && !cands.length && refs.length) {
    const broad = AN_HEADS.filter((h, i) => i === 0 || i === 1 || i === 5).map(h => h[1]);
    refs.forEach((ref, ri) => { const pg = pages[ri]; if (!pg) return; pg.parts.filter(x => broad.some(h => h.test(String(x.head)))).slice(0, 2).forEach(x => cands.push({ ri, head: x.head, text: x.text, s: 2 + (pg.tier === 1 ? 0.3 : 0) })); });
    say("no passage holds a word of the question: " + cands.length + " passage(s) under the pages' headings for how it feels, its risks and what it is");
  }
  // (2.34, decision 59) the checked answers: those the reader's page found nearest in meaning (a step ahead: Insight read the whole question), and the named
  // drug's own answers whose words hold a key word of the question; four passages at most, a checked answer's sentences before an official page's of the same score
  const ck = ckP ? await ckP : null;
  if (ck) {
    // the page's own order counts most (its model read the whole question; a word in common can mislead: "brain" in an answer on sudden deaths): the nearest it
    // sent stands first, the sixth a little under a drug's answer that holds a key word; a passage of each answer first, a second of the same answer only after them
    const near = r.c.filter(id => ck.ids.has(id)), slugs = [...new Set(r.find.names.concat(r.find.also || []).map(n => ck.names[String(n).toLowerCase()]).filter(Boolean))].slice(0, 2);
    const pool = new Map(); for (const id of near) pool.set(id, ck.ids.get(id).e); for (const slug of slugs) for (const e of ck.by[slug] || []) if (!pool.has(e[0])) pool.set(e[0], e);
    const rank = id => near.indexOf(id), all = [...pool.values()].flatMap(anCheckedParts).map(x => ({ x, s: score(x.q, x.text) + 1 + (rank(x.id) >= 0 ? 2.5 - 0.3 * rank(x.id) : 0) })).filter(y => y.s >= 3 || rank(y.x.id) >= 0).sort((a, b) => b.s - a.s);
    const firsts = [], seen = new Set(); for (const y of all) if (!seen.has(y.x.id)) { seen.add(y.x.id); firsts.push(y); }
    const parts = firsts.slice(0, 5).concat(all.filter(y => !firsts.slice(0, 5).includes(y) && firsts.slice(0, 5).some(f => f.x.id === y.x.id))).slice(0, 5);
    for (const { x, s } of parts) { const ri = refs.push({ k: "checked", id: x.id, q: x.q, segs: x.segs, all: x.all }) - 1; cands.push({ ri, head: x.q, text: x.text, s }); }
    say("checked answers: " + near.length + " sent by the page, " + (slugs.length ? slugs.join(", ") : "no drug of ours") + "; " + parts.length + " passage(s) near the question" + (parts.length ? " (" + parts.map(y => y.x.id + " " + y.s.toFixed(1)).join(", ") + ")" : ""));
  } else if (ckOn) say("checked answers: the site's file could not be read");
  // the papers: waited for until SRC_MS, or only until SOON_MS where the official pages already hold three passages near the question
  const wait = Math.max(0, (cands.filter(x => x.s >= 3).length >= 3 ? AN.SOON_MS : AN.SRC_MS) - (Date.now() - began));
  const found = await Promise.race([papersP, new Promise(res => setTimeout(() => res(null), wait))]); pmN = (found && found.pm) || 0;
  // (2.34.3) what is still out at Europe PMC is stopped only where the writer is asked (below): where no model is asked now, the searches finish behind the reply
  // and are kept, so that the page's next asking finds them. Stopped at once, they never finished: in instant-ans-0012 three questions were asked three times over
  // thirty seconds and never got a paper ("papers not back")
  // (2.33.2) of the last twenty years only: in the exam of the one more try, a review of 1996 said tramadol's "potential for abuse or addiction seemed minimal", which
  // is no longer what is known; the page would have shown it as a fact of today
  /* (2.37, decision 67; the senior author, 10 December 2026, 20:26: "we have to make it work almost as fast as google but work in the way the site's answers
     are answered ... please make it instant") Until now only a review's or a trial's summary was read here, and a paper found by one key word alone (n) never:
     a question about a drug no official body writes about (kanna and sleep: two trials in healthy adults report better sleep, no review says a word of it)
     got "nothing could be written" 39 times of 39 from 1 to 10 December. Now a single study in people is read too (AN_STUDIES; never one in animals or cells
     alone, never a case report), and a paper found by one key word alone is read where fewer than two papers on the question hold a summary: its sentences
     that hold a key word stand first. Every sentence still passes every gate and the second reader; the rules of what may be written do not change. */
  const studiesOn = AN_STUDIES.on || env.AN_STUDIES === "1", year = new Date().getUTCFullYear();
  const pool = ((found && found.papers) || []).filter(p => p.ab && (p.kind === "Review of studies" || p.kind === "Review" || p.kind === "Trial" || (studiesOn && p.kind === "Study" && IA_PEOPLE.test(p.ab) && !(IA_ANIMAL.test(p.ab) && !IA_SURE.test(p.ab)))) && (+p.y || 0) >= year - 20);
  const onQ = pool.filter(p => !p.n), nearQ = studiesOn && onQ.length < 2 ? pool.filter(p => p.n) : [];
  for (const p of onQ.concat(nearQ).slice(0, studiesOn ? 4 : 3)) {
    // (2.34.2) a summary's sentences that hold every key word of the question come first (findFocus: hits), then its last ones (what was found, what it means):
    // the last three alone often said nothing of the question ("visual hallucinations" in a review of ketamine)
    const parts = iaParts(p.ab), end = (r.find.def ? parts.slice(0, 2) : parts.slice(Math.max(0, parts.length - 3))).map(x => x.s); let own = r.find.def ? [] : (Array.isArray(p.hits) ? p.hits.slice(0, 3) : []);
    // (2.37) a paper found by one key word alone has no sentence with every key word: its sentences that hold one of them, from the summary's second half, stand first
    if (!own.length && p.n && stems.length) own = parts.slice(Math.floor(parts.length / 2)).map(x => x.s).filter(x => { const ws = anWords(String(x).toLowerCase()); return stems.some(st => anHas(ws, st)); }).slice(0, 2);
    const tail = own.concat(end.filter(x => !own.some(h => anFlat(h) === anFlat(x)))).join(" "); if (anWords(tail).length < 12) continue;   // (what a drug is stands at the start of a summary; what was found, at its end)
    const ri = refs.push({ k: "paper", a: p.a, y: p.y, t: p.t, j: p.j, doi: p.doi, pmid: p.pmid, kind: p.kind }) - 1;
    cands.push({ ri, head: ("the summary of a " + (p.y ? p.y + " " : "") + (p.kind === "Trial" ? "trial" : p.kind === "Study" ? "study in people" : "review")) + ": " + String(p.t).slice(0, 110), text: tail.slice(0, 900), s: score(p.t, tail) }); }
  cands.sort((a, b) => b.s - a.s); const use = cands.slice(0, AN.PASSAGES);
  say("sources: " + pages.filter(Boolean).length + " official page(s) of " + r.off.length + " asked for, " + ((found && found.papers) || []).length + " paper(s); " + use.length + " passage(s) chosen, in " + (Date.now() - began) + " ms");
  // the papers were not back in time (no reply, or searches still out and no paper among the passages): the page may ask again a little later (the search is kept by then)
  const paperIn = use.some(x => refs[x.ri].k === "paper"), late = !found || (!!found.more && !paperIn), more = late || pending ? { more: 1 } : {};   // (2.34.4) or an official page is still being read
  // (2.34, decision 59) asked again by the page because the papers were late, and no paper is among the passages now either: what is there was there the first time,
  // and was written from (or found wanting) then, so no model is asked again
  // (2.34.4) ... unless official pages have come in since a model was last asked (or none was asked: the first asking had no sources yet): then there IS
  // something new to write from. What a model was last asked with is kept a quarter of an hour beside the question's own key (tried: how many pages)
  const triedKey = hk ? hk.replace("__answer-kept/", "__answer-tried/") : "";
  let tried = triedKey ? null : { p: pages.length };
  if (triedKey && r.again) { try { const had = await cache.match(triedKey); if (had) tried = await had.json(); } catch (e) { tried = null; } }
  if (r.again && !paperIn && tried && pages.length <= (+tried.p || 0)) return fin(Object.assign({ ok: true, none: late ? "papers not back" : "nothing new" }, more, trial ? { notes: notes.concat("asked again: no paper among the passages yet, so nothing new to write from") } : {}));
  // (2.34, decision 59; the senior author, 1 December 2026, 22:54: "no tokens at all should be wasted on a non answered question") no model is asked where code
  // finds that no passage can answer: every passage is a paper's summary (an official page's passage was chosen by the question's words or by a heading of what
  // it asks: "show up in a urine sample" under "How long does LSD last" answers a question searched as "excretion"), and none holds a key word of the question.
  // A question with no key word ("what does LSD do") is about the drug itself: any passage may answer it. Nothing is spent then; the page shows what was found.
  const holds = x => { const ws = anWords((x.head + " " + x.text).toLowerCase()); return stems.some(st => anHas(ws, st)); };
  const can = !stems.length || use.some(x => refs[x.ri].k === "page" || (refs[x.ri].k === "checked" && r.c.includes(refs[x.ri].id)) || holds(x));
  say("key words: " + (stems.length ? use.filter(holds).length + " of " + use.length + " passage(s) hold one" : "none in the question") + (can ? "" : "; no passage can answer"));
  if (use.length && !can && (AN_SPARE.on || env.AN_SPARE === "1")) { say("no model asked: no passage holds a key word of the question"); return fin(Object.assign({ ok: true, none: "no source holds it" }, more, trial ? { notes } : {})); }
  // (2.37, decision 67) enough to write from: an official page, a checked answer or a review among the passages, as before; or, with AN_STUDIES, two papers in
  // people (the lane's own bar: "two of: a study in people, a review read in summary")
  const papersIn = use.filter(x => refs[x.ri].k === "paper").length;
  if (!use.length || !(use.some(x => refs[x.ri].k === "page" || refs[x.ri].k === "checked" || /^Review/.test(refs[x.ri].kind || "")) || (studiesOn && papersIn >= 2))) return fin(Object.assign({ ok: true, none: "sources" }, more, trial ? { notes } : {}));
  // 2. the writer, 3. the second reader, of another family. (2.33.2, decision 58; the senior author, 1 December 2026, 19:31: "generating answers in a matter of a
  // few seconds is very important too") Where the first sentence fell (by code, or by the reader, or it did not answer the question), the writer is asked ONCE more,
  // told which sentences fell and why, while the answer is still within REPAIR_BY. Every sentence of the second answer goes through every gate and the reader again:
  // no gate changes. In the exam of 1 December, 12 of the 15 questions that got nothing fell so (a sentence that copied 16 words; "cause" where the page said "can
  // lead to"; a warning for young people said of people). On only where AN_TRY2 is (a trial's arm says so) until its exam has been read.
  const shown = use.map((x, i) => "[P" + (i + 1) + "] (" + (refs[x.ri].k === "page" ? "an official page of " + refs[x.ri].chip + (x.head ? ", under the heading: " + x.head : "") : refs[x.ri].k === "checked" ? "a checked answer of this encyclopedia, to the question: " + x.head : x.head) + ")\n" + x.text).join("\n\n");
  let usd = 0, wms = 0, cms = 0; const dropped = [];
  const attempt = async (fix, wcap, ccap) => {
    const w = await anAsk(env, env.AN_WRITER || AN.writer, AN_WRITER, "QUESTION: " + r.q + (kind ? "\n" + anFacetAsk(kind, broad.names) : "") + (fix ? "\n\nYOUR LAST ANSWER WAS NOT GIVEN. " + fix : "") + "\n\nPASSAGES:\n" + shown, 2200, wcap || AN.WRITE_MS);
    usd += w.usd || 0; spent = usd; wms += w.ms || 0; if (w.error) return { none: "writer", error: w.error, ms: w.ms };
    const raw = (Array.isArray(w.out.sentences) ? w.out.sentences : []).slice(0, 5).map(s => ({ text: anPlain(clean(s && s.text)), p: (parseInt(s && s.p, 10) || 0) - 1, quote: clean(s && s.quote), f: kind && AN_FACETS.order.includes(String(s && s.f)) ? String(s.f) : "" }));
    // (2.38, decision 67) a sentence that names no passage given is no answer; it was lost without a word until now ("nothing written" with nothing refused): it is written down
    const all = raw.filter(s => { if (s.text && use[s.p]) return true; if (s.text) dropped.push({ text: s.text, why: "it rests on no passage given (p " + (s.p + 1) + " of " + use.length + ")", by: "code" }); return false; });
    if (!all.length) say("the writer wrote " + raw.length + " sentence(s)" + (raw.length ? "" : "; its reply held: " + Object.keys(w.out).slice(0, 6).join(", ") + (w.out.complete === false ? " (complete: false)" : "")));
    // a sentence about the passages themselves ("the passages do not say whether ...") is no answer: it is left out before anything else, and the next sentence leads
    const kept = [], fell = [], drafts = all.filter(s => { if (!AN_META.test(s.text)) return true; dropped.push({ text: s.text, why: "it speaks of the passages, not of the drug", by: "code" }); return false; }).slice(0, 4);
    for (const s of drafts) { const why = anGate(s.text, s.quote, use[s.p].text, refs[use[s.p].ri].k) || (kept.length && anAgain(s.text, kept.map(k => k.text)) ? "it says again what a sentence before it says" : ""); if (why) { dropped.push({ text: s.text, why, by: "code" }); fell.push([s.text, why]); } else kept.push(s); }
    if (!kept.length || (drafts.length && kept[0] !== drafts[0])) return { none: drafts.length ? "gates" : "nothing written", fell, w };
    const c = await anAsk(env, env.AN_CHECKER || AN.checker, AN_CHECKER, "QUESTION: " + r.q + "\n\n" + kept.map((s, i) => "SENTENCE " + (i + 1) + ": " + s.text + "\nPASSAGE " + (i + 1) + " (" + (refs[use[s.p].ri].k === "page" ? "an official page" : refs[use[s.p].ri].k === "checked" ? "a checked answer, to the question: " + use[s.p].head : use[s.p].head) + "): " + use[s.p].text).join("\n\n"), 1600, ccap || AN.CHECK_MS);
    usd += c.usd || 0; spent = usd; cms += c.ms || 0; if (c.error) return { none: "reader", error: c.error, ms: c.ms, w };
    const verdict = new Map((Array.isArray(c.out.v) ? c.out.v : []).map(v => [parseInt(v && v.i, 10), v])), good = [];
    kept.forEach((s, i) => { const v = verdict.get(i + 1); if (v && v.ok === true) good.push(s); else { const why = clean(v && v.why).slice(0, 160) || "the second reader gave no verdict"; dropped.push({ text: s.text, why, by: "reader" }); fell.push([s.text, why]); } });
    if (!good.length || good[0] !== kept[0] || c.out.answers !== true) return { none: c.out.answers !== true && good[0] === kept[0] ? "not the question" : "reader", fell, w };
    return { good, drafts, w };
  };
  if (pstop) pstop.abort();   // (2.32.1) what is still out at Europe PMC is stopped now: its connections are the writer's (findPapers, stop)
  if (triedKey) { try { const w = later(cache.put(triedKey, new Response(JSON.stringify({ p: pages.length }), { headers: { "content-type": "application/json", "cache-control": "max-age=900" } }))); if (w) await w; } catch (e) { /* not kept */ } }
  let at = await attempt(""), tries = 1;
  if (at.none && !at.error && (AN_TRY2.on || env.AN_TRY2 === "1") && at.none !== "nothing written" && (at.fell || []).length + (at.none === "not the question" ? 1 : 0) > 0 && Date.now() - began < AN.REPAIR_BY) {
    const fix = (at.fell.length ? "These sentences were refused: " + at.fell.slice(0, 3).map(([t, why]) => "“" + t + "” (" + why + ")").join("; ") + ". " : "") + (at.none === "not the question" ? "Your first sentence did not answer the QUESTION itself. " : "") +
      "Write the answer again: the first sentence answers the QUESTION itself; each sentence keeps its passage's own words for how often, how much and how sure, and for whom (young people, people who use it often); never copy more than 12 words in a row; the quote is copied exactly, letter for letter, from the passage.";
    // (the second try has less time: the whole answer stays near fifteen seconds at the most; the live check of 19:04 gave one in 18.6)
    const second = await attempt(fix, AN.WRITE_MS2, AN.CHECK_MS2); tries = 2; if (!second.none || !second.error) at = second;
  }
  if (at.error) return fin(Object.assign({ ok: true, none: at.none }, trial ? { notes: notes.concat(at.error), usd, tries } : check ? { why: String(at.error).slice(0, 120), ms: Date.now() - began, write_ms: wms, check_ms: cms } : {}));
  if (at.none) { const o = Object.assign({ ok: true, none: at.none }, at.none === "nothing written" ? more : {}, trial ? { notes, dropped, usd, ms: Date.now() - began, write_ms: wms, check_ms: cms, tries } : {}); return fin(o, found ? AN_KEEP_S.none : 0); }   // (kept only where the papers were back: a late source may change what can be written)
  const { good, drafts, w } = at;
  // 4. what the page gets: each sentence with its source and, at most 15 of them, the source's own words
  // (2.33) a broad question: the sentences that passed, in the order of the parts (how it feels first), each with its part; only where every one names its part and there are two parts or more
  const parted = !!kind && good.every(s => s.f) && new Set(good.map(s => s.f)).size >= 2;
  if (parted) good.sort((x, y) => AN_FACETS.order.indexOf(x.f) - AN_FACETS.order.indexOf(y.f));
  // (2.34) a sentence from a checked answer: its source is that answer, with the papers under the part of it the sentence rests on (at most three); its words
  // are ours, checked, not a source's own, so no "own words" go with it
  const outRefs = [], keys = [];
  const refOf = s => { const R = refs[use[s.p].ri]; let k = "r" + use[s.p].ri, o = R;
    if (R.k === "checked") { const src = anCheckedSrc(R.segs, s.quote, R.all).filter(x => ck && Array.isArray(ck.refs[x])).slice(0, 3); k = R.id + "|" + src.join(",");
      o = { k: "checked", id: R.id, q: R.q, s: src.map(x => { const [a, y, t, u] = ck.refs[x]; return Object.assign({ a: String(a), u: String(u) }, y ? { y: +y } : {}, t ? { t: String(t) } : {}); }) }; }
    let i = keys.indexOf(k); if (i < 0) { i = outRefs.push(o) - 1; keys.push(k); } return i; };
  const lines = good.map(s => Object.assign({ t: s.text, r: refOf(s) }, refs[use[s.p].ri].k === "checked" ? {} : { q: anWords(s.quote).length <= 15 ? s.quote : s.quote.split(/\s+/).slice(0, 15).join(" ") + "…" }, parted ? { f: s.f } : {}));
  // (2.32) its fingerprint: the key the editor reads it under (an:<day>:<fp>), and what the editor's hold names. An answer the editor holds is not given
  // again, even where it is written again word for word; that nothing was given is kept for a day, so that it is not paid for twice
  const fp = await keyOf(JSON.stringify(lines)), a = Object.assign({ lines, refs: outRefs, complete: w.out.complete === true && good.length === drafts.length, fp }, parted && kind === "two" ? { two: 1 } : {});
  if (held.has(fp)) return fin(Object.assign({ ok: true, none: "held by the editor", hfp: fp }, trial ? { notes, dropped, usd } : {}), AN_KEEP_S.none);
  // what was shown, for the editor's reading: our sentences and their sources, never the question (a fingerprint of the sentences is the key: the same answer is kept once)
  if (!trial && env.QUESTIONS) { try { const day = new Date().toISOString().slice(0, 10), put = later(env.QUESTIONS.put("an:" + day + ":" + fp, JSON.stringify({ day, lines, refs: a.refs, complete: a.complete, by: [env.AN_WRITER || AN.writer, env.AN_CHECKER || AN.checker] }), { expirationTtl: AN_SHOWN_S })); if (put) await put; } catch (e) { /* the answer is given all the same */ } }
  if (!trial) return fin({ ok: true, a }, AN_KEEP_S.a);
  return fin(Object.assign({ ok: true, a }, { notes, dropped, usd, ms: Date.now() - began, write_ms: wms, check_ms: cms, tries, quotes: good.map(s => s.quote), pass: good.map(s => use[s.p].text) }));   // (quotes, pass: for a trial's own memory, never written anywhere)
}

export { anAsk, AN_CHECKER, AN_WRITER };   // (for the trials: scripts/auto/instant_trial.mjs asks a third model about what was given; the tests read the writer's instruction)
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url), at = url.pathname.replace(/\/+$/, "");   // "/api/ask/" is "/api/ask"
    if (at === "/api/find") return find(request, url, env, ctx);
    if (at === "/api/asked") return asked(request, url, env);
    if (at === "/api/warm") return warm(request, url, env, ctx);       // (2.34.4) a drug's official pages, asked for ahead of the question
    if (at === "/api/own") return own(request, url, env, ctx);         // (2.35) the official pages' own words on the question, at once, by fixed rules (no model)
    if (at === "/api/answer") return answer(request, url, env, ctx);   // (2.30) an answer written at once, only where the senior author gave this server a key for it; without the key: {"off": true}, as since 2.20
    if (at !== "/api/ask" && at !== "/api/want") return url.pathname.startsWith("/api/") ? json({ ok: false, error: "not found" }, 404) : env.ASSETS.fetch(request);
    const store = env.QUESTIONS;
    if (at === "/api/want") return want(request, url, store);
    if (request.method === "GET") {   // what this server can do. 200 either way: a missing store is a state, not an error in the reader's console
      const can = { ok: !!store, find: true, auto: !!store, quick: !!String((env && env.OPENROUTER_API_KEY) || "").trim(), own: !!(OWN.on || (env && env.OWN === "1")), live: true, start: !!String((env && env.GH_RUN_TOKEN) || "").trim(), pmkey: !!String((env && env.NCBI_API_KEY) || "").trim() };   // (2.38.2) pmkey: is his NCBI key there, for PubMed at ten calls a second (never the key itself)   // (2.23) live: GET /api/asked says what the system is doing for a sent question   // (2.21.3) start: is the key there that starts the work when a question arrives (never the key itself)
      if (store && url.searchParams.get("run") === "1") { try { const s = await store.get(RUN_LAST, "json"); if (s && s.what) can.started = { what: String(s.what).slice(0, 40), since: String(s.since || "").slice(0, 24) }; } catch (e) { /* no note */ } }   // asked for by the publishing's check only: a page's own look reads nothing from the store
      return json(can);
    }
    if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
    if (!store) return json({ ok: false, error: "no store" }, 503);
    // only this site's own pages may send
    const origin = request.headers.get("origin");
    if (origin) { let host = ""; try { host = new URL(origin).host; } catch (e) { host = ""; } if (host !== url.host) return json({ ok: false, error: "origin" }, 403); }
    let body = null;
    try { const t = await request.text(); if (t.length > 2000) return json({ ok: false, error: "too long" }, 413); body = JSON.parse(t); } catch (e) { return json({ ok: false, error: "json" }, 400); }
    const r = readQuestion(body); if (r.error) return json({ ok: false, error: r.error }, 422);
    try {
      const day = new Date().toISOString().slice(0, 10), hash = await keyOf(r.q.toLowerCase());
      // a question the page sent by itself is kept apart ("aq:"), unless someone has already chosen to send that very question ("q:"): then it is counted there
      let key = "q:" + hash, had = await store.get(key, "json"), auto = false;
      if (r.a && !had) { auto = true; key = "aq:" + hash; had = await store.get(key, "json"); }
      if (had && had.last === day && (had.dn || 1) >= MAX_SAME_A_DAY) return json({ ok: true, again: true, k: hash });   // counted enough for today: nothing is written. (2.23) k: the question's key in the store, with which the page asks what became of it (GET /api/asked)
      const ck = "count:" + day, n = parseInt((await store.get(ck)) || "0", 10) || 0;
      if (n >= (auto ? MAX_AUTO_UNTIL : MAX_A_DAY)) return json({ ok: false, error: "full for today" }, 429);
      await store.put(ck, String(n + 1), { expirationTtl: 3 * 86400 });
      const opts = auto ? { expirationTtl: AUTO_KEPT } : undefined;
      if (had) {
        had.n = (had.n || 1) + 1; had.dn = had.last === day ? (had.dn || 1) + 1 : 1; had.last = day;
        if (r.d && !(had.d || []).includes(r.d)) had.d = (had.d || []).concat(r.d).slice(0, 5);
        if (r.x && !(had.x || []).includes(r.x)) had.x = (had.x || []).concat(r.x).slice(0, 5);   // (2.22) the answers a reader said do not answer this question
        await store.put(key, JSON.stringify(had), opts); return json({ ok: true, again: true, k: hash });
      }
      await store.put(key, JSON.stringify(Object.assign({ q: r.q, d: r.d ? [r.d] : [], v: r.v, first: day, last: day, n: 1, dn: 1 }, auto ? { a: 1 } : {}, r.x ? { x: [r.x] } : {})), opts);
      { const go = startWork(env, store).catch(() => "failed"); if (ctx && typeof ctx.waitUntil === "function") ctx.waitUntil(go); }   // a new question: the system's work is started now (see startWork), behind the reply
      return json({ ok: true, k: hash });
    } catch (e) { return json({ ok: false, error: "store" }, 503); }
  }
};
