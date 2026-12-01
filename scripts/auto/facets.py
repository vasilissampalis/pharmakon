#!/usr/bin/env python3
"""facets.py: one big answer made of small checked answers (1 December 2026; docs/AUTOMATION.md, decision 57).

The senior author, 18:48, of the answer to "What is the difference between harmine and harmaline?": "our responses when people ask about what drugs
are/what effects they have/what their differences are and everything relevant you can imagine should be written in the format that we could write about
their physiological effects like here alright but also give insight into their psychoactive effects. how they feel different also in this instance. people
also want to first know how the drugs feel/what their effects are in such cases, what the drugs are and of course some info about their physiological
effects ... it's like all these are sub-answers into a big answer or like we split the question into more than one questions".

A broad question (what a drug is, what it does, how two drugs differ) is read by FIXED RULES, never a model, and split into the parts people want to know,
always in this order: how it feels, what it is, what it does to the body, its risks (a question about what a drug does has no part on what it is). Each part
is a listed question of its own (id: the big question's id and the part, "w_a0035_feel"), in OUR words with six true rewordings, carrying the big question's
names, answered by the lane like any other question with every gate. The big question is not written itself (scripts/auto/lane.py, turn_of): the site puts
its parts together under it, in that order, each under its own heading (site/build.js, AUTO_FACETS). A question is split only where every thing it names is
a drug the site knows by name (its page's names, or the names the question came with): "What is the favourite drug among people?" is not split.

    python3 -I scripts/auto/facets.py add w_a0035 w_a0034 ...   the parts of these listed questions (data/auto/wanted-auto.json)
    python3 -I scripts/auto/facets.py add --sent                the parts of every question people sent that is broad
    python3 -I scripts/auto/facets.py --selftest
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUTO = ROOT / "data" / "auto" / "wanted-auto.json"
ORDER = ("feel", "what", "body", "risk")
HEAD = {"feel": "How it feels", "what": "What it is", "body": "What it does to the body", "risk": "Risks"}
HEAD_TWO = {"feel": "How they feel different", "what": "What they are", "body": "How their effects on the body differ", "risk": "How their risks differ"}
# the words research uses for each part's subject: the finders search them with the drug's names (scripts/auto/papers.py, searches: "terms")
TERMS = {"feel": ["subjective effects", "psychoactive effects", "hallucinogenic effects", "experience"], "what": ["pharmacology", "alkaloid", "natural source", "overview"],
         "body": ["physiological effects", "cardiovascular effects", "physical effects", "adverse effects"], "risk": ["toxicity", "poisoning", "adverse effects", "safety"]}
# what each part is about, for the planner and the writer (focus)
SAY = {"feel": "how it FEELS: what people experience on it (mood, what they see or hear, thoughts, how the body feels to them), how strong it is and how long it lasts, "
               "as studies in people and official pages describe it. Not its chemistry; not what was seen in animals or cells, unless nothing in people is given, and then say so",
       "what": "what it IS, in everyday words: a plant, a mushroom, a medicine or a chemical; where it comes from; what it is used for; how it is related to drugs "
               "people know. Never its scientific classification (phylum, order, family)",
       "body": "what it does to the BODY: the heart and blood pressure, breathing, temperature, the gut, the muscles, sleep; each with who was studied",
       "risk": "its RISKS: the harms the sources name, how common or rare they are, and who is at higher risk. No amounts"}
SAY_TWO = {"feel": "how the two FEEL DIFFERENT: what people experience on each (mood, what they see or hear, thoughts), and how strong and how long, as studies in people and "
                   "official pages describe it. Name both in the first sentence. Not their chemistry; not what was seen in animals or cells, unless nothing in people is given, and then say so",
           "what": "what the two ARE and how they are related, in everyday words: plants, a medicine or chemicals; where each comes from; what each is used for. Name both in the "
                   "first sentence and say plainly whether they are the same thing. Never a scientific classification (phylum, order, family)",
           "body": "how the two differ in what they do to the BODY: the heart and blood pressure, breathing, temperature, the gut, the muscles; each with who was studied. Name both in the first sentence",
           "risk": "how the RISKS of the two differ: the harms the sources name for each, how common or rare, and who is at higher risk. Name both in the first sentence. No amounts"}

_NAME = r"([A-Za-z0-9][\w' .()-]{1,60}?)"
_END = r"\s*\??\s*$"
WHAT = [re.compile(r"^\s*(?:what|who)\s+(?:is|are)\s+(?:(?:a|an|the)\s+)?" + _NAME + r"(?:\s+used\s+for)?" + _END, re.I),
        re.compile(r"^\s*(?:tell\s+me\s+about|what\s+do\s+you\s+know\s+about|what\s+kind\s+of\s+(?:drug|substance|thing)\s+is)\s+" + _NAME + _END, re.I)]
EFFECTS = [re.compile(r"^\s*what\s+(?:does|do)\s+" + _NAME + r"\s+do(?:\s+to\s+(?:you|people|the\s+body|your\s+body))?" + _END, re.I),
           re.compile(r"^\s*what\s+are\s+the\s+effects\s+of\s+" + _NAME + _END, re.I),
           re.compile(r"^\s*what\s+happens\s+(?:when|if)\s+(?:you|people|someone)\s+(?:take|takes|use|uses)\s+" + _NAME + _END, re.I)]
TWO = [re.compile(r"\bdifferen\w*\s+between\s+" + _NAME + r"\s+and\s+" + _NAME + _END, re.I),
       re.compile(r"^\s*(?:is|are)\s+" + _NAME + r"\s+the\s+same\s+(?:as|thing\s+as)\s+" + _NAME + _END, re.I),
       re.compile(r"^\s*(?:how\s+(?:is|are|does|do)\s+|(?:is|are)\s+)?" + _NAME + r"\s+(?:(?:really|that|so|very|much)\s+)*(?:different\s+from|vs\.?|versus|compared\s+(?:with|to))\s+" + _NAME + _END, re.I)]
NARROW = re.compile(r"\b(?:of|in|on|for|with|from|between|difference|half-life|dose|doses|amount|tolerance|trip|comedown|overdose|withdrawal|risk|risks|effect|effects|"
                    r"bad|good|best|worst|safe|legal|test|favourite|favorite|most|popular|common|people)\b", re.I)


def _clean(x):
    return re.sub(r"^(?:the|a|an)\s+", "", re.sub(r"\s+", " ", str(x or "")).strip(" .?"), flags=re.I)


def read(q):
    """What kind of broad question OUR wording is, by fixed rules: ("two", [x, y]) / ("what", [x]) / ("effects", [x]), or None for a narrow question (a
    question about one thing a drug does is already one part: "How long does LSD last?" is not split)."""
    q = str(q or "").strip()
    for rx in TWO:
        m = rx.search(q)
        if m:
            x, y = _clean(m.group(1)), _clean(m.group(2))
            if x and y and x.lower() != y.lower() and not re.search(r"\b(?:or|and)\b", x + " " + y, re.I): return ("two", [x, y])
            return None
    for kind, rxs in (("effects", EFFECTS), ("what", WHAT)):
        for rx in rxs:
            m = rx.search(q)
            if m:
                x = _clean(m.group(1))
                # one thing named, not a question about one aspect of it ("What is the half-life of LSD?", "What is a bad trip?" are narrow)
                if x and len(x.split()) <= 4 and not NARROW.search(x): return (kind, [x])
    return None


def parts_of(kind):
    """The parts of a broad question, in the order people want them: how it feels first."""
    return [p for p in ORDER if not (kind == "effects" and p == "what")]


def heads(two):
    return HEAD_TWO if two else HEAD


def wording(part, names):
    """OUR wording of one part, and its six rewordings (true rewordings of the part, as broad as it is)."""
    if len(names) == 2:
        x, y = names
        return {"feel": (f"How do {x} and {y} feel different?", [f"What is the difference between how {x} and {y} feel?", f"Do {x} and {y} feel the same?", f"Which feels stronger, {x} or {y}?",
                                                                    f"How is the experience of {x} different from {y}?", f"What are the psychoactive effects of {x} compared with {y}?", f"Does {x} feel like {y}?"]),
                "what": (f"What are {x} and {y}, and how are they related?", [f"How are {x} and {y} related?", f"Are {x} and {y} the same substance?", f"What kind of substances are {x} and {y}?",
                                                                               f"Where do {x} and {y} come from?", f"Is {x} a form of {y}?", f"How is {x} different from {y} chemically?"]),
                "body": (f"How do {x} and {y} differ in their effects on the body?", [f"What do {x} and {y} do to the body?", f"How do the physical effects of {x} and {y} differ?", f"How do {x} and {y} affect the body differently?",
                                                                                        f"What are the physical effects of {x} compared with {y}?", f"How do {x} and {y} act in the body?", f"Which is harder on the body, {x} or {y}?"]),
                "risk": (f"How do the risks of {x} and {y} differ?", [f"Is {x} more dangerous than {y}?", f"Which is more harmful, {x} or {y}?", f"What are the risks of {x} compared with {y}?",
                                                                       f"Is {x} more toxic than {y}?", f"What harms do {x} and {y} cause?", f"How risky are {x} and {y}?"])}[part]
    x = names[0]
    return {"feel": (f"How does {x} feel?", [f"What does {x} feel like?", f"What is it like to take {x}?", f"What are the psychoactive effects of {x}?", f"How do people feel on {x}?",
                                              f"What is the experience of {x} like?", f"What does {x} do to the mind?"]),
            "what": (f"What kind of substance is {x}, and where does it come from?", [f"What kind of drug is {x}?", f"Where does {x} come from?", f"What is {x} made of?",
                                                                                       f"Is {x} a plant, a mushroom or a chemical?", f"What is {x} used for?", f"How is {x} related to other drugs?"]),
            "body": (f"What does {x} do to the body?", [f"What are the physical effects of {x}?", f"What happens in the body on {x}?", f"How does {x} affect the body?",
                                                        f"What are the side effects of {x} on the body?", f"How does {x} act in the body?", f"What does {x} do to the heart, breathing and temperature?"]),
            "risk": (f"What are the risks of {x}?", [f"Is {x} dangerous?", f"How harmful is {x}?", f"What harms can {x} cause?", f"Is {x} toxic?", f"What are the dangers of {x}?", f"Who is at higher risk from {x}?"])}[part]


ANSWERS = ROOT / "data" / "auto" / "answers"


def urgent(w, by_id=None, today=None):
    """(1 December 2026, 19:35 Athens; the senior author, of a question he had sent: "4-5 minutes have passed! and still 'Reading your question now.'")
    A question a person is waiting for: one people sent, or a part of one whose big question was listed today or yesterday and has no answer shown. The parts
    of older questions (split the same day) had taken the first pass of every run (the finders' and the lane's), and his new question waited behind them."""
    if w.get("from") != "a question visitors sent": return False
    if not w.get("of"): return True
    big = (by_id or {}).get(w["of"]) or {}
    try:
        if json.load(open(ANSWERS / ("au_" + str(w["of"]) + ".json"), encoding="utf-8")).get("status") == "published": return False
    except (OSError, ValueError): pass
    day = datetime.date.fromisoformat(today) if today else datetime.datetime.now(datetime.timezone.utc).date()
    return str(big.get("added") or "") >= (day - datetime.timedelta(days=1)).isoformat()


def newest(w):
    """The number of a question people sent (w_a0036: 36), of its big question for a part: the newest is the one a person is most likely waiting for."""
    m = re.match(r"w_a(\d+)", str(w.get("of") or w.get("id") or ""))
    return int(m.group(1)) if m else 0


def rank(item):
    """Where a part stands among the parts of its question (how it feels first); -1 for a question that is not a part."""
    return ORDER.index(item["facet"]) if item.get("facet") in ORDER else -1


def focus(item):
    """What the planner and the writer are told about a part (scripts/auto/lane.py, make): that it is one part of a bigger answer, what the other parts are,
    and what this one is about. "" for a question that is not a part."""
    part = item.get("facet")
    if part not in ORDER: return ""
    two = item.get("split") == "two"; hs = heads(two)
    others = [hs[p].lower() for p in parts_of(item.get("split")) if p != part]
    return ("THIS QUESTION IS ONE PART OF A BIGGER ANSWER. The other parts (" + "; ".join(others) + ") are written apart, so say nothing that belongs to them. "
            "This part is about " + (SAY_TWO if two else SAY)[part] + ".")


def known_names(big, names=()):
    """The names a big question may be split by: the ones it came with, and every name of the drugs it is about (names: the site's table of names,
    [(name, [slugs])], scripts/insight/build_index.py, names_table)."""
    drugs = set(big.get("drugs") or [])
    return {str(n).lower() for n in big.get("names") or []} | {str(n).lower() for n, ss in names if drugs & set(ss or [])}


def items_of(big, today="", known=None):
    """The listed questions that make up a big question (an item of data/auto/wanted-auto.json), or [] where it is narrow, or where a thing it names is not a
    drug the site knows by name (known: lower-case names; None: the names the question came with). Each part carries the big question's names, drugs and
    where it came from, so that it is searched and placed as the big one is, and has its turn as the big one would."""
    r = read(big.get("q"))
    if not r: return []
    kind, nm = r
    known = known if known is not None else {str(n).lower() for n in big.get("names") or []}
    if not all(n.lower() in known for n in nm): return []
    out = []
    for part in parts_of(kind):
        q, ways = wording(part, nm)
        it = {"id": f"{big['id']}_{part}", "q": q, "ways": ways, "terms": TERMS[part], "of": big["id"], "facet": part, "split": kind}
        for k in ("names", "drugs", "from", "theme", "asked", "visitors", "page"):
            if big.get(k) is not None: it[k] = big[k]
        if today: it["added"] = today
        out.append(it)
    return out


def split(items, ids=None, today="", names=()):
    """(items, the big questions newly split): the parts of each item named (or, ids None, of each question people sent) that is broad and has none yet,
    each part right after its big question."""
    have = {w["id"] for w in items}; out, done = [], []
    for w in items:
        out.append(w)
        if w.get("parts") or w.get("of") or (ids is not None and w["id"] not in ids) or (ids is None and w.get("from") != "a question visitors sent"): continue
        parts = [p for p in items_of(w, today, known_names(w, names)) if p["id"] not in have]
        if parts: w["parts"] = [p["id"] for p in parts]; out += parts; done.append(w["id"])
    return out, done


def main(argv):
    if argv[:1] != ["add"]: sys.exit(__doc__)
    sys.path.insert(0, str(ROOT / "scripts" / "insight"))
    import build_index as bi
    d = json.load(open(AUTO, encoding="utf-8"))
    ids = None if "--sent" in argv else [a for a in argv[1:] if re.fullmatch(r"w_[a-z0-9_]{1,40}", a)]
    d["items"], done = split(d["items"], ids, datetime.date.today().isoformat(), bi.names_table())
    if done: json.dump(d, open(AUTO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("facets: split into their parts: " + (", ".join(done) or "none"))


def selftest():
    assert read("What is the difference between harmine and harmaline?") == ("two", ["harmine", "harmaline"])
    assert read("Is harmine the same as harmaline?") == ("two", ["harmine", "harmaline"])
    assert read("Is meth really that different from Adderall?") == ("two", ["meth", "Adderall"])
    assert read("How is MDMA different from meth or speed?") is None, "a side that is several things is not split"
    assert read("What are Amanita muscaria?") == ("what", ["Amanita muscaria"])
    assert read("What is kratom?") == ("what", ["kratom"]) and read("What is kratom used for?") == ("what", ["kratom"])
    assert read("What does ketamine do?") == ("effects", ["ketamine"]) and read("What are the effects of salvia?") == ("effects", ["salvia"])
    assert read("What is the half-life of LSD?") is None and read("What is a bad trip?") is None and read("How long does LSD last?") is None and read("What is the safest dose of kratom?") is None
    assert read("What is the favourite drug among people?") is None
    assert parts_of("two") == ["feel", "what", "body", "risk"] and parts_of("effects") == ["feel", "body", "risk"]
    its = items_of({"id": "w_a0035", "q": "What is the difference between harmine and harmaline?", "names": ["harmine", "harmaline"], "from": "a question visitors sent", "asked": 1}, "2026-12-01")
    assert [i["id"] for i in its] == ["w_a0035_feel", "w_a0035_what", "w_a0035_body", "w_a0035_risk"], its
    assert its[0]["q"] == "How do harmine and harmaline feel different?" and len(its[0]["ways"]) == 6 and its[0]["names"] == ["harmine", "harmaline"] and its[0]["of"] == "w_a0035" and its[0]["split"] == "two"
    assert its[0]["from"] == "a question visitors sent" and its[0]["asked"] == 1 and its[0]["added"] == "2026-12-01"
    assert all(re.fullmatch(r"w_[a-z0-9_]{1,40}", i["id"]) for i in its), "ids of the form the server and the page take"
    assert "ONE PART OF A BIGGER ANSWER" in focus(its[0]) and "what they are; how their effects on the body differ; how their risks differ" in focus(its[0]) and "Name both" in focus(its[0])
    one = items_of({"id": "w_a0034", "q": "What are Amanita muscaria?", "names": ["amanita muscaria"]})
    assert [i["facet"] for i in one] == ["feel", "what", "body", "risk"] and one[0]["q"] == "How does Amanita muscaria feel?" and "(how it feels; what it does to the body; risks)" in focus(one[1]) and "what it is" in focus(one[0])
    eff = items_of({"id": "w_a0021", "q": "What are the effects of kanna?", "drugs": [], "names": ["kanna"]})
    assert [i["facet"] for i in eff] == ["feel", "body", "risk"] and "what it is" not in focus(eff[0]), eff
    assert items_of({"id": "w_0001", "q": "How long does LSD last?"}) == []
    assert items_of({"id": "w_a0099", "q": "What is a K-hole?", "drugs": ["ketamine"]}, known=known_names({"drugs": ["ketamine"]}, [("ketamine", ["ketamine"]), ("special k", ["ketamine"])])) == [], "a thing that is not a drug's name"
    assert [i["id"] for i in items_of({"id": "w_a0098", "q": "What is kratom?", "drugs": ["kratom"]}, known=known_names({"drugs": ["kratom"]}, [("kratom", ["kratom"])]))][:1] == ["w_a0098_feel"]
    items = [{"id": "w_a0034", "q": "What are Amanita muscaria?", "names": ["amanita muscaria"], "from": "a question visitors sent"}, {"id": "w_a0036", "q": "Is kratom addictive?", "from": "a question visitors sent"}, {"id": "w_g0001", "q": "What is kava?", "names": ["kava"]}]
    new, done = split(items)
    assert done == ["w_a0034"] and [w["id"] for w in new] == ["w_a0034", "w_a0034_feel", "w_a0034_what", "w_a0034_body", "w_a0034_risk", "w_a0036", "w_g0001"] and new[0]["parts"] == ["w_a0034_feel", "w_a0034_what", "w_a0034_body", "w_a0034_risk"]
    assert split(new)[1] == [], "split once"
    assert split(items[2:], ["w_g0001"])[1] == ["w_g0001"], "a question of the system's own is split only where it is named"
    print("facets selftest: ok (broad questions read by fixed rules and split into their parts, how it feels first; narrow ones, and things that are not a drug's name, left whole)")


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    else: main(sys.argv[1:])
