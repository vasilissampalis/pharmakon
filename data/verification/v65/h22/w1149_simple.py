import json
S = {"claims": {
 "cl_gen_iq_childhood": {
  "q": "Is it the 'dumb' kids who grow up to take drugs?",
  "pages": ["general", "cannabis", "cocaine"],
  "short": "No, the opposite. Two British studies of about 14,600 people followed from childhood: kids with higher IQ scores were more likely to have used illegal drugs as adults.",
  "but": "This is about using drugs, not drug problems, and it doesn't show that being clever makes people use drugs.",
  "how": [
   "In people born in Britain in 1970, kids in the top third of IQ scores at 10 had two to three and a half times the odds of having used cannabis or cocaine in the past year at 30, compared with the bottom third. The links were stronger in women.",
   "The gap in scores was a few points: men who had used cannabis in the past year at 30 had averaged about 105 on the IQ test at 10, men who hadn't, about 99.",
   "In people born in 1958, every 15 extra IQ points at 11 went with higher odds of having ever used cannabis, magic mushrooms or any illegal drug by 42, and in women also cocaine and amphetamines.",
   "The links held after counting family class, schooling, income and teen distress. But use was self-reported, people lost along the way had slightly lower IQ, and the authors' ideas about why, like a taste for new experiences or boredom, weren't tested."
  ],
  "how_src": [["white_2012"], ["white_2012"], ["white_2012b"], ["white_2012", "white_2012b"]],
  "rate": "Rated low: two large British studies that followed people from childhood agree, but they show a link, not a cause, rely on what people said about their own use, and come from one research team.",
  "topic": "Myths and facts", "myth_section": "m-stories"
 },
 "cl_meth_prenatal_children": {
  "q": "Are 'meth babies' damaged for life?",
  "pages": ["methamphetamine"],
  "short": "Not as the story goes. A US study followed 412 children from birth: differences by age 7.5 were small and specific, and early hardship explained part of the behaviour gap.",
  "but": "Some differences were real: exposed babies were smaller at birth, and exposed children had somewhat more behaviour and attention problems.",
  "how": [
   "Exposed babies had no more birth defects, breathing problems or withdrawal needing medicine than matched babies. But they were shorter with smaller heads at birth, and stayed shorter to age 3 while growing at the same rate.",
   "At 3 there were no differences in language, movement or mental development. Caregivers rated exposed children higher on anxiety, mood and acting-out problems at 3 to 5, and heavily exposed children did worse on a self-control task.",
   "At 7.5, exposed children scored a little higher on acting-out and rule-breaking, but not on total problems. They had lived through far more hardship as toddlers: 52 in 100 had changed main caregiver, against 6 in 100.",
   "That hardship carried about a third of the acting-out gap, and children in more responsive homes had fewer problems whatever their exposure. Mothers who used meth also smoked and drank more, and only 21 in 100 eligible mothers took part."
  ],
  "how_src": [["smith_2015"], ["smith_2015"], ["eze_2016"], ["eze_2016", "smith_2015"]],
  "rate": "Rated very low: one US study, partly read through its own team's review. Mothers mostly reported their own use, behaviour was rated by caregivers, and tobacco, alcohol and poverty were tangled up with meth.",
  "topic": "Myths and facts", "myth_section": "m-stories"
 }},
 "tf": {
  "general": [
   {"claim": "cl_gen_iq_childhood", "statement": "Children with higher IQ scores were less likely to use illegal drugs as adults.", "answer": False,
    "why": "Two British studies found the reverse: higher childhood IQ went with more adult drug use, more so in women."},
   {"claim": "cl_gen_iq_childhood", "statement": "In these British studies, the IQ link was about using drugs, not about drug problems.", "answer": True,
    "why": "They asked about use. Drug problems were too rare to study in the group born in 1958."}
  ],
  "cannabis": [
   {"claim": "cl_gen_iq_childhood", "statement": "Kids in the top third of IQ scores at 10 were more likely to have used cannabis at 30.", "answer": True,
    "why": "In people born in Britain in 1970, their odds were about two to three times those of the bottom third."},
   {"claim": "cl_gen_iq_childhood", "statement": "Teens with higher childhood IQ were less likely to have tried cannabis by 16.", "answer": False,
    "why": "In a British study of people born in 1970, higher IQ at 10 went with higher odds of having tried cannabis by 16."}
  ],
  "cocaine": [
   {"claim": "cl_gen_iq_childhood", "statement": "In a British study, higher IQ at 10 went with more cocaine use at 30.", "answer": True,
    "why": "In people born in 1970, the top third of IQ scores had higher odds of past-year cocaine use than the bottom third."},
   {"claim": "cl_gen_iq_childhood", "statement": "In British women born in 1958, higher IQ at 11 went with less cocaine use by 42.", "answer": False,
    "why": "Each 15 extra IQ points went with higher odds of having used cocaine. In men, the link wasn't clear."}
  ],
  "methamphetamine": [
   {"claim": "cl_meth_prenatal_children", "statement": "In a large US study, babies exposed to meth before birth had more birth defects than matched babies.", "answer": False,
    "why": "The study found no difference in defects of the face, skeleton or heart. Exposed babies were smaller at birth, though."},
   {"claim": "cl_meth_prenatal_children", "statement": "In a US study, early hardship after birth explained part of the behaviour gap in meth-exposed children.", "answer": True,
    "why": "Hardship from birth to 3 carried about a third of the gap in acting-out problems at 7.5."}
  ]
 }}
json.dump(S, open("data/verification/v65/h22/w1149_simple.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for cid, e in S["claims"].items():
    print(cid, "q", len(e["q"].split()), "short", len(e["short"].split()), "rate", len(e["rate"].split()))
for p, l in S["tf"].items():
    for t in l: print(p, len(t["statement"].split()))
