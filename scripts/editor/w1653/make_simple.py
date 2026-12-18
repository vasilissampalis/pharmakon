#!/usr/bin/env python3
"""Writer 1653 (h36): plain lines and myth-or-fact cards, with word-count checks."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
claims = {
 "cl_mph_brain_disease": {
  "q": "Is Ritalin only a medicine for children with ADHD?",
  "topic": "Myths and facts", "myth_section": "m-stimulants", "pages": ["methylphenidate"],
  "short": "No. In 33 trials of people with brain injury, stroke, Parkinson's, Alzheimer's and other brain illnesses, methylphenidate (Ritalin) was linked with small gains in some areas, like attention and mood.",
  "but": "Most trials were small and short, results varied a lot, and the review did not check whether the gains were big enough to matter in daily life.",
  "how": [
   "Compared with a dummy pill or usual care, attention improved, clearly only after brain injury; daily activities improved after stroke and in Alzheimer's; apathy eased in Alzheimer's; low mood eased in Parkinson's, stroke and brain injury.",
   "There was no clear change in overall thinking, planning, consciousness after brain injury, tiredness or quality of life; the gain in movement after stroke was smaller than patients would be expected to notice.",
   "Pulse rose slightly, and trials reported stomach upset, poor sleep and less appetite. In one small Alzheimer's trial some people stopped because of side effects such as hallucinations or an irregular heartbeat, and a larger one saw more falls.",
   "24 of the 33 trials had some concerns about their reliability, and the mood result may be inflated because small positive studies get published more."
  ],
  "how_src": [["park_2025"], ["park_2025"], ["park_2025"], ["park_2025"]],
  "rate": "Randomised trials, but mostly small and short, many with some concerns about their reliability, and results that varied a lot between trials and diseases. The gains were modest."
 },
 "cl_mdma_social_functioning": {
  "q": "Do people who have taken ecstasy end up socially withdrawn?",
  "topic": "Myths and facts", "myth_section": "m-stimulants", "pages": ["mdma", "lsd", "mescaline"],
  "short": "No, on average. In a US survey of 214,505 adults, people who had taken ecstasy reported slightly less social trouble; a small Zurich study found them better at reading others.",
  "but": "In the Zurich study, people with more ecstasy in their hair were worse at reading others, and neither study can show what came first.",
  "how": [
   "In Zurich, 38 people who mainly used ecstasy, checked by hair tests, did better than 56 people who never had at working out what others thought and felt, and felt with others just as much.",
   "In money games with real payouts they kept less for themselves: 53 in 100 chose the only fair split, against 25 in 100 of the others.",
   "Within that group, more ecstasy in hair went with weaker reading of others; the authors think socially skilled people may be drawn to ecstasy, and that heavy use may wear this skill down.",
   "In the US survey, people who had taken ecstasy had slightly lower odds of trouble with strangers and social life in their worst month; LSD went the other way. Nobody tested what they took."
  ],
  "how_src": [["wunderli_2018"], ["wunderli_2018"], ["wunderli_2018"], ["jones_2023"]],
  "rate": "Two studies at a single point in time: one huge survey of what people said, and one small lab study. Neither can show what came first, and the differences are small."
 }
}
tf = {
 "methylphenidate": [
  {"claim": "cl_mph_brain_disease", "statement": "In trials in people with Alzheimer's disease, methylphenidate (Ritalin) eased apathy compared with a dummy pill or usual care.", "answer": True,
   "why": "A 2025 review of trials found apathy scores fell in Alzheimer's. The trials were mostly small and short."},
  {"claim": "cl_mph_brain_disease", "statement": "In trials in people with brain diseases, methylphenidate (Ritalin) clearly improved overall thinking and quality of life.", "answer": False,
   "why": "A 2025 review of 33 trials found no clear change in overall thinking or quality of life. Small gains showed only in some areas, such as attention after brain injury."}
 ],
 "mdma": [
  {"claim": "cl_mdma_social_functioning", "statement": "In a Zurich study, people who regularly used ecstasy were better than people who never had at working out what others thought and felt.", "answer": True,
   "why": "They scored higher on film and picture tasks of reading others. It was a small study at one point in time, so it cannot show ecstasy caused this."},
  {"claim": "cl_mdma_social_functioning", "statement": "Among people who regularly used ecstasy in a Zurich study, those with more ecstasy in their hair were better at reading others.", "answer": False,
   "why": "It went the other way: more ecstasy in hair went with weaker reading of others' thoughts and feelings. This is a link at one point in time, not proof of cause."}
 ],
 "lsd": [
  {"claim": "cl_mdma_social_functioning", "statement": "In a large US survey, people who had ever taken LSD reported slightly more difficulty dealing with strangers than people who had not.", "answer": True,
   "why": "Their odds were slightly higher for difficulty with strangers and with social activities. The survey cannot show whether LSD caused it."},
  {"claim": "cl_mdma_social_functioning", "statement": "In a large US survey, people who had ever taken LSD reported less difficulty with social activities than people who had not.", "answer": False,
   "why": "Their odds of difficulty with social activities were slightly higher, not lower. The survey cannot show whether LSD caused it."}
 ],
 "mescaline": [
  {"claim": "cl_mdma_social_functioning", "statement": "In a large US survey, people who had ever taken mescaline reported slightly less difficulty dealing with strangers.", "answer": True,
   "why": "Their odds of that difficulty were slightly lower; the other three social difficulties did not differ. It is a link from a one-time survey."},
  {"claim": "cl_mdma_social_functioning", "statement": "In a large US survey, people who had ever taken mescaline reported more difficulty with social activities than people who had not.", "answer": False,
   "why": "Their difficulty with social activities did not differ; only difficulty with strangers did, and it was slightly lower. It is a link from a one-time survey."}
 ]
}
w = lambda s: len(re.findall(r"\S+", s))
for cid, c in claims.items():
    assert w(c["q"]) <= 12, (cid, "q", w(c["q"]))
    assert 14 <= w(c["short"]) <= 30, (cid, "short", w(c["short"]))
    assert w(c["rate"]) <= 40, (cid, "rate", w(c["rate"]))
    assert 2 <= len(c["how"]) <= 4 and len(c["how"]) == len(c["how_src"])
    for p in c["pages"]: assert len([x for x in tf[p] if x["claim"] == cid]) == 2, (cid, p)
for p, l in tf.items():
    for x in l:
        assert w(x["statement"]) <= 25, (p, x["statement"], w(x["statement"]))
        assert len(re.findall(r"[.!?](\s|$)", x["why"])) <= 2, (p, x["why"])
out = ROOT / "data" / "verification" / "v65" / "h36" / "w1653_simple.json"
out.write_text(json.dumps({"claims": claims, "tf": tf}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out, {k: w(v["short"]) for k, v in claims.items()})
