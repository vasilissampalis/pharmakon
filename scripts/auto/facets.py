#!/usr/bin/env python3
"""facets.py: one big answer made of small checked answers (1 December 2026; docs/AUTOMATION.md, decision 57).

The senior author, 18:48, of the answer to "What is the difference between harmine and harmaline?": "our responses when people ask about what drugs
are/what effects they have/what their differences are and everything relevant you can imagine should be written in the format that we could write about
their physiological effects like here alright but also give insight into their psychoactive effects. how they feel different also in this instance. people
also want to first know how the drugs feel/what their effects are in such cases, what the drugs are and of course some info about their physiological
effects ... it's like all these are sub-answers into a big answer or like we split the question into more than one questions".

A broad question (what a drug is, what it does, how two drugs differ) is read by FIXED RULES, never a model, and split into the parts people want to know,
always in this order: how it feels, what it is, what it does to the body, its risks. Each part is a listed question of its own (id: the big question's id and
the part, "w_a0035_feel"), worded in OUR words with six true rewordings, carrying the big question's names, answered by the lane like any other question with
every gate; the big question is not written itself: the build puts its parts together under it, in that order (site/build.js, AUTO_FACETS).

    python3 -I scripts/auto/facets.py --selftest
"""
import re
import sys

ORDER = ("feel", "what", "body", "risk")
HEAD = {"feel": "How it feels", "what": "What it is", "body": "What it does to the body", "risk": "Risks"}
HEAD_TWO = {"feel": "How they feel different", "what": "What they are", "body": "How their effects on the body differ", "risk": "How their risks differ"}
# what each part is about, for the finders (the words a paper on it uses) and for the writer (what the part must say, and what it must not)
TERMS = {"feel": ["subjective effects", "psychoactive effects", "experience"], "what": ["pharmacology", "chemistry", "source"],
         "body": ["physiological effects", "cardiovascular effects", "adverse effects"], "risk": ["toxicity", "adverse effects", "safety"]}
SAY = {"feel": "This part is about how it FEELS: what people experience on it (mood, perception, thoughts, how the body feels), how strong and how long, from "
               "studies in people or official pages. Not its chemistry, not what was seen in animals or cells.",
       "what": "This part is about what it IS, in everyday words: a plant, a mushroom, a medicine or a chemical; where it comes from; what it is used for; how it "
               "is related to drugs people know. For two drugs: how they are related.",
       "body": "This part is about what it does to the BODY: the heart and blood pressure, breathing, temperature, the gut, the muscles; each with who was studied.",
       "risk": "This part is about its RISKS: the harms the sources name, how common or rare they are, and who is at higher risk. No amounts."}

_NAME = r"([A-Za-z0-9][\w' .()-]{1,60}?)"
_END = r"\s*\??\s*$"
WHAT = [re.compile(r"^\s*(?:what|who)\s+(?:is|are)\s+(?:(?:a|an|the)\s+)?" + _NAME + r"(?:\s+used\s+for)?" + _END, re.I),
        re.compile(r"^\s*(?:tell\s+me\s+about|what\s+do\s+you\s+know\s+about|what\s+kind\s+of\s+(?:drug|substance|thing)\s+is)\s+" + _NAME + _END, re.I)]
EFFECTS = [re.compile(r"^\s*what\s+(?:does|do)\s+" + _NAME + r"\s+do(?:\s+to\s+(?:you|people|the\s+body|your\s+body))?" + _END, re.I),
           re.compile(r"^\s*what\s+are\s+the\s+effects\s+of\s+" + _NAME + _END, re.I),
           re.compile(r"^\s*what\s+happens\s+(?:when|if)\s+(?:you|people|someone)\s+(?:take|takes|use|uses)\s+" + _NAME + _END, re.I)]
TWO = [re.compile(r"\bdifferen\w*\s+between\s+" + _NAME + r"\s+and\s+" + _NAME + _END, re.I),
       re.compile(r"^\s*(?:is|are)\s+" + _NAME + r"\s+the\s+same\s+(?:as|thing\s+as)\s+" + _NAME + _END, re.I),
       re.compile(r"^\s*(?:how\s+(?:is|are|does|do)\s+)?" + _NAME + r"\s+(?:different\s+from|vs\.?|versus|compared\s+(?:with|to))\s+" + _NAME + _END, re.I)]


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
                if x and len(x.split()) <= 4 and not re.search(r"\b(?:of|in|on|for|with|from|between|difference|half-life|dose|doses|amount|tolerance|trip|comedown|overdose|withdrawal|risk|risks|effect|effects|bad|good|best|worst|safe|legal|test)\b", x, re.I):
                    return (kind, [x])
    return None


def parts_of(kind):
    """The parts of a broad question, in the order people want them: how it feels first."""
    return [p for p in ORDER if not (kind == "effects" and p == "what")]


def wording(part, names):
    """OUR wording of one part, and its six rewordings (true rewordings, for the list Insight looks in)."""
    if len(names) == 2:
        x, y = names
        return {"feel": (f"How do {x} and {y} feel different?", [f"What is the difference between how {x} and {y} feel?", f"Do {x} and {y} feel the same?", f"Which feels stronger, {x} or {y}?",
                                                                    f"How is the experience of {x} different from {y}?", f"What are the psychoactive effects of {x} compared with {y}?", f"Does {x} feel like {y}?"]),
                "what": (f"What are {x} and {y}, and how are they related?", [f"How are {x} and {y} related?", f"Are {x} and {y} the same substance?", f"What kind of substances are {x} and {y}?",
                                                                               f"Where do {x} and {y} come from?", f"Is {x} a form of {y}?", f"How is {x} different from {y} chemically?"]),
                "body": (f"How do {x} and {y} differ in their effects on the body?", [f"What do {x} and {y} do to the body?", f"How do the physical effects of {x} and {y} differ?", f"Do {x} and {y} affect the heart differently?",
                                                                                        f"What are the physical effects of {x} compared with {y}?", f"How do {x} and {y} act in the body?", f"Which is harder on the body, {x} or {y}?"]),
                "risk": (f"How do the risks of {x} and {y} differ?", [f"Is {x} more dangerous than {y}?", f"Which is safer, {x} or {y}?", f"What are the risks of {x} compared with {y}?",
                                                                       f"Is {x} more toxic than {y}?", f"What harms do {x} and {y} cause?", f"How risky are {x} and {y}?"])}[part]
    x = names[0]
    return {"feel": (f"How does {x} feel?", [f"What does {x} feel like?", f"What is it like to take {x}?", f"What are the psychoactive effects of {x}?", f"How do people feel on {x}?",
                                              f"What is the experience of {x} like?", f"What does {x} do to the mind?"]),
            "what": (f"What kind of substance is {x}, and where does it come from?", [f"What is {x} made of?", f"Where does {x} come from?", f"What type of drug is {x}?",
                                                                                       f"Is {x} a plant, a mushroom or a chemical?", f"What is {x} used for?", f"How is {x} related to other drugs?"]),
            "body": (f"What does {x} do to the body?", [f"What are the physical effects of {x}?", f"How does {x} affect the heart?", f"What happens in the body on {x}?",
                                                        f"What are the side effects of {x} on the body?", f"How does {x} act in the body?", f"Does {x} raise blood pressure?"]),
            "risk": (f"What are the risks of {x}?", [f"Is {x} dangerous?", f"How safe is {x}?", f"What harms can {x} cause?", f"Is {x} toxic?", f"What are the dangers of {x}?", f"Who should avoid {x}?"])}[part]


def items_of(big, today=""):
    """The listed questions that make up a big question (an item of data/auto/wanted-auto.json), or [] where it is narrow. Each carries the big question's
    names, drugs and page, and where it came from, so that it is searched and placed as the big one is, and has its turn as the big one would."""
    r = read(big.get("q"))
    if not r: return []
    kind, names = r
    out = []
    for part in parts_of(kind):
        q, ways = wording(part, names)
        it = {"id": f"{big['id']}_{part}", "q": q, "ways": ways, "terms": TERMS[part], "of": big["id"], "facet": part, "two": kind == "two"}
        for k in ("names", "drugs", "page", "from", "theme", "asked", "visitors"):
            if big.get(k) is not None: it[k] = big[k]
        if today: it["added"] = today
        out.append(it)
    return out


def selftest():
    assert read("What is the difference between harmine and harmaline?") == ("two", ["harmine", "harmaline"])
    assert read("Is harmine the same as harmaline?") == ("two", ["harmine", "harmaline"])
    assert read("How is MDMA different from meth or speed?") is None, "a side that is several things is not split"
    assert read("What are Amanita muscaria?") == ("what", ["Amanita muscaria"])
    assert read("What is kratom?") == ("what", ["kratom"]) and read("What is kratom used for?") == ("what", ["kratom"])
    assert read("What does ketamine do?") == ("effects", ["ketamine"]) and read("What are the effects of salvia?") == ("effects", ["salvia"])
    assert read("What is the half-life of LSD?") is None and read("What is a bad trip?") is None and read("How long does LSD last?") is None and read("What is the safest dose of kratom?") is None
    assert parts_of("two") == ["feel", "what", "body", "risk"] and parts_of("effects") == ["feel", "body", "risk"]
    its = items_of({"id": "w_a0035", "q": "What is the difference between harmine and harmaline?", "names": ["harmine", "harmaline"], "from": "a question visitors sent"}, "2026-12-01")
    assert [i["id"] for i in its] == ["w_a0035_feel", "w_a0035_what", "w_a0035_body", "w_a0035_risk"], its
    assert its[0]["q"] == "How do harmine and harmaline feel different?" and len(its[0]["ways"]) == 6 and its[0]["names"] == ["harmine", "harmaline"] and its[0]["of"] == "w_a0035" and its[0]["two"] is True
    assert all(re.fullmatch(r"w_[a-z0-9_]{1,40}", i["id"]) for i in its), "ids of the form the server and the page take"
    one = items_of({"id": "w_a0034", "q": "What are Amanita muscaria?", "names": ["amanita muscaria"]})
    assert [i["facet"] for i in one] == ["feel", "what", "body", "risk"] and one[0]["q"] == "How does Amanita muscaria feel?"
    assert items_of({"id": "w_0001", "q": "How long does LSD last?"}) == []
    print("facets selftest: ok (broad questions read by fixed rules and split into their parts, feel first; narrow ones left whole)")


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
