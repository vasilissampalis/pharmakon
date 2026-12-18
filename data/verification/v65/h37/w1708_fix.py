"""Writer 1708 fix pass after checker 1718 (batch h37). Edits the staged claims and lines in place."""
import json, sys
ROOT = sys.argv[1]
CF = ROOT + '/data/claims/_incoming/v65_w1708.json'
SF = ROOT + '/data/verification/v65/h37/w1708_simple.json'
TXT = '/home/claude/v65-scratch/h37/text/'
D = '2026-12-18'
claims = json.load(open(CF))
by = {c['id']: c for c in claims}

def rep(c, field, old, new):
    s = c[field]
    assert s.count(old) == 1, (c['id'], field, old)
    c[field] = s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    t = open(TXT + ref + '/pmc.txt').read()
    assert locate in t, locate
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": "AI reader 1708 (v65 writer), from the PMC full text", "located_on": D, "source_read": src}

# --- methylphenidate
m = by['cl_mph_school_learning']
src_m = m['evidence'][7]['source_read']
m['evidence'].append(anchor('pelham_2022', 'sc_pelham_2022', 'Discussion > Future Directions, 3rd paragraph',
    'an increasing proportion of learning occurs at home via independent studying',
    "The authors ask whether the results would apply to teens with ADHD: in middle and high school an increasing proportion of learning occurs at home through independent studying, and since medication improves some processes involved in studying (for example note-taking in class, as others report), it might improve academic learning in teens.",
    'qualifies', src_m))
rep(m, 'statement', 'Children learned the same amount either way: their test scores rose over each unit',
    'No difference in learning was found between the medicine and the dummy pill: their test scores rose over each unit')
rep(m, 'statement', 'They also scored slightly higher on test days themselves, already before the teaching',
    'They also scored slightly higher on the tests themselves, already before the teaching')
rep(m, 'statement', 'that teenagers, who learn more by studying at home, might differ,',
    'that the results might not apply to teenagers, more of whose learning happens by studying at home (where the medicine might help),')
rep(m, 'plain', 'children got much more work done and broke about half as many class rules, every day.',
    'children got much more work done and broke about half as many class rules than on the dummy pill, every day.')
rep(m, 'plain', 'Yet they learned the same amount either way: their test scores went up just as much over each block.',
    'Yet no difference in learning was found: their test scores went up about the same amount over each block either way.')
rep(m, 'plain', 'On the medicine they scored a little higher on the test days themselves, even before any teaching,',
    'On the medicine they scored a little higher on the word test itself, even before any teaching,')
m['grade']['domains']['indirectness']['note'] = m['grade']['domains']['indirectness']['note']  # teenagers now anchored (Future Directions P3)

# --- addict
a = by['cl_gen_addict_word_snap_judgments']
src_a = a['evidence'][7]['source_read']
a['evidence'].append(anchor('ashford_2018', 'sc_ashford_2018', 'Results > Social distance, 1st paragraph',
    'Total social distance scores were not significant for the substance abuser',
    "Social distance scores did not differ across the three stories in the 'substance abuser' group (F(2, 125) = 1.286, p = .280), the 'alcoholic' group (F(2, 197) = 1.001, p = 0.369) or the 'medication-assisted recovery' and 'long-term recovery' group (F(2, 173) = 1.501, p = 0.226).",
    'supports', src_a))
a['evidence'].append(anchor('ashford_2018', 'sc_ashford_2018', 'Discussion > Future directions, 3rd paragraph',
    'primarily in mutual-aid programs such as Alcoholics Anonymous, is used as an act',
    "The authors, citing others, write that calling oneself an 'addict' or 'alcoholic', done mainly in mutual-aid programmes such as Alcoholics Anonymous, is used as an act of catharsis and a kind of identity reclamation, as other marginalized groups have reclaimed stigmatizing labels; they say more evidence is needed that the same is possible with more positive language.",
    'qualifies', src_a))
rep(a, 'statement', 'Limits: volunteers, mostly white women with degrees, placed',
    'Limits: volunteers, mostly white women (40.5% with post-graduate degrees), placed')
rep(a, 'statement', "The authors note that some people in mutual-aid groups call themselves 'addict' by choice, as a way of reclaiming the word (as they describe others' work).",
    "The authors note, citing others, that people in mutual-aid groups such as Alcoholics Anonymous call themselves 'addict' or 'alcoholic' as an act of catharsis and of reclaiming the label.")
rep(a, 'plain', "In one online study, 1,288 adult volunteers from a US research registry sorted words",
    "In one online study, 1,288 adult volunteers from a US research registry, split into seven groups each given one pair of words, sorted words")
rep(a, 'plain', 'The volunteers were mostly white women with degrees,', 'The volunteers were mostly white women, many with post-graduate degrees,')
g = a['grade']['domains']
g['risk_of_bias']['note'] = "Participants were placed into the seven groups one after another, not at random (the stories within a group were assigned at random); the story test was, by the authors' account, too small and its scale too broad; the tables are not in the text read."
rep(a['grade']['domains']['indirectness'], 'note', 'mostly white women with degrees;', 'mostly white women (40.5% with post-graduate degrees);') if 'mostly white women with degrees;' in g['indirectness']['note'] else None

# --- prison paper
s = by['cl_scb_prison_paper']
rep(s, 'statement', 'it shows that this route is real and that the strength on a sheet is uneven, not how often drugs enter prisons this way.',
    'it shows that drug-soaked paper turns up in prisons and that the amount on a sheet is uneven, not how the paper came in or how often drugs enter prisons this way.')
rep(s, 'plain', 'but the amounts differed hugely, with one square', 'but the amounts varied a lot, with one square')
rep(s, 'plain', 'so two pieces of the same sheet can be very different in strength.', 'so pieces of the same sheet can hold very different amounts of the drug.')
rep(s, 'plain', 'it shows the route is real, not how common it is.', 'it shows soaked paper turns up in prisons, not how common it is.')

notes = {
 'cl_mph_school_learning': ("0.3.0", "Fix pass after checker 1718 (AI reader 1708): 'learned the same amount' made 'no difference in learning was found' in statement and plain; the test-day rise kept to the word test in the plain; the teenagers limit re-anchored at Discussion > Future Directions, 3rd paragraph (new anchor, ai-located); a removed card replaced."),
 'cl_gen_addict_word_snap_judgments': ("0.3.0", "Fix pass after checker 1718 (AI reader 1708): 'mostly white women with degrees' made '40.5% with post-graduate degrees'; no difference in the 'substance abuser', 'alcoholic' and recovery story groups re-anchored at Results > Social distance, 1st paragraph, and the mutual-aid sentence at Discussion > Future directions, 3rd paragraph (two new anchors, ai-located); the under-8% exclusion dropped from the grade note."),
 'cl_scb_prison_paper': ("0.2.1", "Fix pass after checker 1718 (AI reader 1708): 'the route is real' and 'strength' made 'soaked paper turns up in prisons' and 'amounts'; 'differed hugely' made 'varied a lot'; a removed card replaced."),
}
for cid, (v, ch) in notes.items():
    by[cid]['version'] = v
    by[cid]['changelog'].append({"version": v, "date": D, "change": ch})
json.dump(claims, open(CF, 'w'), indent=1, ensure_ascii=False); open(CF, 'a').write('\n')

S = json.load(open(SF))
S['tf']['methylphenidate'].append({"claim": "cl_mph_school_learning",
    "statement": "In one trial, children with ADHD scored a little higher on a word test on methylphenidate than on a dummy pill, even before the words were taught.",
    "answer": True,
    "why": "The authors read it as an effect of being on the medicine while tested, not of learning more. Over the lessons, no difference in learning was found."})
S['tf']['synthetic-cannabinoids'].append({"claim": "cl_scb_prison_paper",
    "statement": "One study found synthetic cannabinoids on about half of 1,250 papers seized in English prisons.",
    "answer": True,
    "why": "At least one was found on 52% of them. The figure is that earlier study's, as a 2025 paper reports it."})
c = S['claims']['cl_mph_school_learning']
assert c['short'].startswith('Not in this trial.')
c['short'] = 'Not in this trial. 173 children with ADHD at a summer camp got more work done on methylphenidate than on a dummy pill, but no difference in learning was found.'
json.dump(S, open(SF, 'w'), indent=1, ensure_ascii=False); open(SF, 'a').write('\n')
print('ok')
