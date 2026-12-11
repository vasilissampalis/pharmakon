# The site that grows by itself: plan and record

Started 15 November 2026, after the senior author used site 2.3.0. This file is the working record of what he asked for,
what was decided, what is built and what is not. `docs/OWN-AI.md` holds the longer route to our own models;
`docs/STATUS.md` holds each release.

## What the senior author asked for (15 November 2026, his words)

- 17:21: "i just insist if there is a way to make the website more autonomous and make an algorithm/independent hardcoded
  ai for double checking and writing new validated information based on what it can find in what users search (i wonder
  if we can use more platforms and not only github) and write new information immediately and maybe we can check them
  ourselves afterwards and we can write that it has not yet been checked by our editor as a small very discreet disclaimer
  but we have been based on the X validated references".
- 17:21: "WE HAVE TO MAKE THE SITE EXPAND ON ITS OWN OTHERWISE WE REDUCE THE USEFULNESS OF THE WEBSITE FOR THE USERS WHO WANT
  TO LEARN RIGHT NOW."
- 17:21: "the biggest endeavour is to make pharmakon insight automated and self expanding and self developing in the
  smartest way/algorithm possible."
- 17:21, on a visitor's question being answered later: "i wonder also if we can notify them if their answer came up and
  they can just click on it"; the site "should be able to remember 2 or more questions".
- 17:21, on the three questions the editor had put to him (a Send button; a scout on free machines; the opioid pages
  speaking to a friend first): "whatever you think is objectively optimal".
- 17:33, on what the machine may publish (the editor had proposed quoted study findings only): "it should be claims... and
  make them written as good as possible as close to 100% correct as possible and they should also be written in the
  language and format we write the rest of the website so it's like making a hardcode ai right?"
- 17:38: "will it be once a day? if it can be more than once per day we could do it the most times possible. and also i
  wonder if it can upload photos and in general improve the website/see what's missing by itself".
- 17:41: "and every 30 minutes it will find questions about drugs from all relevant big websites online (not only pharmakon
  which has very few users) and update the website? awesome!" The editor corrected this the same hour: the system reads
  only sources that allow it (below). Reddit is closed to it.

- 19:38, to the offer of an application to Reddit's programme for researchers: "okay" (the draft:
  `docs/reddit-for-researchers-application.md`).
- 19:46: "i also wonder if we can make the site understand what the user wants without sending the email and make an
  algorithm to track user usage so as to understand what to update"; 19:48: "i just want the website to be perfect". The
  editor's advice, waiting for his yes: count, never read (which answers are opened; for a search without an answer, the
  drug named and the nearest answers, never the words); say it openly on the site, with an off switch; About's "no
  tracking or analytics" would change to say exactly what is counted.

- 20:13, on the scout reading only the papers on file: "not only the papers we hold but whatever it can find online. i want
  the site to grow itself perfectly, we have to make this a masterpiece, genius. and i tell you there is room for growth if
  we don't depend on the users' emails but make the site understand on its own what the users want added in the website
  in-app and not via email. what's the perfect way to design this?" (Built the same evening as site 2.5.0: "On our list".)
- 20:13, on Reddit for Researchers, after pasting its rules (a university affiliation, an institutional email address, proof
  of ethical review and institutional sponsorship): "i am not affiliated to a university so fuck this". That door is closed.
- 20:29: "pharmakon insight should understand trolling because when i wrote this \"can i die from mosquito bites\" the
  response was ... \"We haven't checked exactly this yet. Ask us to check it\" ... this is a drug website there should be no
  mistakes". (Site 2.5.0: the rule for what is a question about drugs.)
- 20:41: "have you made perfect not only how it understands what users who use the website want but also what drug users and
  people interested in drugs search for online? does it find all legit evidence online? is this as smart as it could be?
  does this work like a perfect ai algorithm that we can depend on?" The editor answered: not yet, part by part.
- 20:58, to the editor's "Until a checker passes that exam, nothing machine-written is published": "no it should be
  published and automatically deployed with a very discreet disclaimer and we should just be able to access everything that
  was automatically written and deployed to check whenever we want".
- 20:58, on finding papers: "yes whatever it can find and if there are paywalled papers and the info for an answer is not
  full we should be able to access which papers pharmakon insight wants to make a complete answer and if the automatic
  answer is not complete it should have a small discreet disclaimer".
- 20:58, on what people search online: "everything we can find automated and free so as to give answers and info every 30
  minutes when github will be regenerated right?! this is TOP OF THE WORLD".
- 20:58: "i want no false negatives"; "if in general we make errors like 1 in 1000 the site would be awesome".
- 21:07: "yes and for the responses it should find more than one sources if they are relevant, whatever is relevant, the
  algorithm has to mimick completely how claude writes answers".

- 21:30: "why did you even stop. don't stop until our drug ai works perfectly and expands the site on its own and thinks
  for itself and the algorithm is perfect and expanding and perfectly written and validated and automatically deployed and
  coherent with the rest of the website and automatically deployed every 30 minutes".
- 22:18, his own account of the system (in Greek): every half hour it searches what people ask about drugs on popular sites
  and forums, finds open-access papers and information from valid sites, writes answers that fit the rest of the site,
  tells him which paywalled papers to send, and publishes by itself, and he polishes. The editor corrected two points the
  same minute: it cannot read the popular forums by itself (Reddit and Google do not allow it), and it read papers only.
- 22:24: "I want it to read official websites too where it can get access and also I like that it reads what people ask on
  pharmakon but it should also search every forum page and in general relevant page that it can learn what people want and
  what interests them wherever it can get access to. We have to make it work, get as much info as possible to build the
  site --- and also if the user asks a question we should like have a small notification that their answer will be
  answered in the following hour and when it automatically gets answered their question should turn green or show that it
  has been answered and this should happen with every pending answered question they have. We have to design everything
  perfectly I tell you: top of the world".
- 22:31: "We have to do everything we can do it finds at least part of the answer like 999/1000 times we have to make it as
  smart as we can. Also users can ask lots of things some parts of the answers could come from official sites like NHS and
  EVERYTHING similar it's so many official sites worldwide. --- for example if I ask \"what dosage is safe in MDMA\" I want
  it to find every protocol of dosages from studies that have written about normal dosages or official websites etc
  everything that answers every drug question the user may have".
- 22:40, to the editor's "the page always points to the nearest part of what we already have, and official pages make many
  more questions answerable": "I think technology is so developed that we can make everything answerable perfectly even
  with paywalled articles and some blocked valid websites". The editor's answer: the limit there is permission, not
  technology; the system does not go around a paywall or a site that refuses it. What it may do: read the summary
  (abstract) of a paywalled paper, which is free to read, and say so on the answer.
- 22:40, to the editor's rule that an answer with amounts waits for his tap: "I want it to appear if it is cited by a valid
  website or scientific articles". 22:46, to the one hold the editor kept (opioids and GHB/GBL, whose treatment amounts
  are written for people with tolerance): "disclaimer then man our site has critical thinking towards drugs from the
  beginning". (Decision 11.)
- 22:54: "pharmakon insight should be able to update or criticize answers and are conflicting with other findings or they
  are wrong and either adjust, delete or add new claims". 22:55: "It should not only add but change towards being
  complete". (Decision 12.)

Earlier the same day: "no i don't want my claude plan to use tokens! we have to automate the ai!", "i want it to be free",
"the perfection of pharmakon insight is my biggest concern".

## Decisions

1. **Visitors can send a question in one tap** ("Ask us to check it"). Built in site 2.4.0; it sends when the store is set
   up (step 1 of the setup below) and opens the email form until then.
2. **The asker is told on their own device.** The start page lists "Your questions"; a question turns green ("Answered") when
   a later version of the site answers it. Built in 2.4.0. Nothing about the asker is kept anywhere else.
3. **A scout runs on free machines, as often as the free allowances permit** (the aim: every 30 minutes). It writes no
   answer by itself in its first stage: it collects what people ask, ranks it, finds which questions the site already
   answers, which it could answer from study cards on file, and which papers could answer the rest; it lists what it could
   not get by itself (papers behind a paywall, photos) for the senior author.
4. **Machine-written claims will be published, with a small label, before a person has checked them.** This is the senior
   author's decision of 17:33; it changes the rule "nothing unverified" for one clearly marked lane, so the protocol
   (`docs/METHODS.md`, to become 0.4.0) and `CLAUDE.md` are amended, in his words and with the date, on the day the lane
   goes live, not before. Until then nothing machine-written is shown.
   **20:58, his decision on the exam:** the lane does not wait for a checker to pass the exam. What passes the hard-coded
   gates is published and deployed by itself, with a very discreet label; the exam stays as the measure of how often such
   an answer is wrong, written into the repository every night and shown on the page below. His goal: 1 wrong in 1,000.
5. **Photos**: the system may find candidate photos (Wikimedia Commons; public domain, CC0 or CC BY only). It publishes one
   by itself only when it comes from an official source whose own caption names the exact form; every other candidate waits
   for one tap from the senior author.
6. **One page lists everything the system wrote and published** (20:58: "we should just be able to access everything that
   was automatically written and deployed to check whenever we want"): each answer, its sources, the day, and whether a
   person has checked it since; one tap takes an answer down.
7. **An answer that is not complete says so, discreetly, and the papers the system still wants for it are listed** for the
   senior author (20:58), in APA 7, as the to-do page lists papers today.
8. **More than one source wherever more are relevant, and the same steps as the checked lane** (21:07: "the algorithm has
   to mimick completely how claude writes answers"): a reader per paper writes a study card; a writer writes the claim from
   the cards; a second reader who wrote none of it checks every passage at the source; the plain lines are checked blind.
   The steps are the protocol's own and can be run by any model. How well they are done depends on the model that runs
   them: with free models the writing and the checking are weaker than Claude's, which is what the label, the page of
   decision 6 and the nightly measure are for.

9. **Official bodies are sources too** (22:24, 22:31). The list is `data/auto/official/sources.json`: health services, health
   ministries and agencies, UN and EU bodies (tier 1), and information services a government pays for (tier 2). The system
   reads a body's pages only where that site's own robots.txt allows a reader that is not a browser, slowly, under the
   site's name; a refusal is never gone around (`scripts/auto/official.py`). A page's reference is made by code from the
   page itself, in APA 7 (a "last reviewed" date is not a date of publication: such a page is n.d. with the day it was
   read). An answer names the body in its text ("The NHS says"), so a reader always knows whose statement it is. Pages of
   law-enforcement bodies are not health sources and are not on the list. English first.
10. **The summary of a paywalled paper may be read** (22:40): it is free to read, the answer says that the paper was read in
   summary only, stays "not complete", and the paper stays on the list of papers wanted. Nothing goes around a paywall or
   a site that refuses: no Sci-Hub, no sign-in, no cache, no mirror. A page that refuses the system can be opened by the
   senior author and sent, as a PDF is.
11. **Amounts** (his decisions of 22:40 and 22:46; before them no machine-written answer could hold an amount, and the
   editor's first rule was that such an answer waits for him). An answer to a question about amounts is published by the
   system when every amount in it is stated by an official page or by a study in people. It gives each amount in its
   source's own words (at most 15 words), with who received it and under what care, and its reference; it is never a
   recommendation and never says how to take a drug, how to make an effect stronger, or which way of taking is stronger.
   Written by code, not by a model, on every such answer: "Amounts reported by studies and official pages, in their own
   words. Not a recommendation." For opioids, first: "These amounts were for people whose bodies were already used to
   opioids, under medical care. The same amount can kill a person who is not used to them." For GHB and GBL, first: "With
   GHB and GBL, the gap between an amount that has an effect and an amount that stops breathing is small. Amounts from
   medical treatment were reached step by step, under care." (He was shown the three lines at 22:46 and may change them.)
   What stays with a person, by the editor's rule: a question that asks which amount kills (the rule for questions about
   dying), and amounts for pregnancy or children. Answers to other questions still hold no amounts. The quiz is unchanged.
   *What the editor's reading of the first real batches added (17 November 2026; lanes 11 and 12, each rule with a test
   in `scripts/auto/lane.py`).* None of it changes what may be shown; it makes the rows exact. Who an amount is for: a
   sentence that states one amount for women and another for men gives a row for each, and each row carries the one
   sex its own part names; an amount is never shown under the other's name; the words that lead into a part ("For
   women, ...") belong to that part. What an amount is called: "low-risk", "safe", "recommended", "a limit" stand in
   a row only where the passage, its heading or the page's title says so; where the system's reader borrowed such a
   word from the question, the code writes what the shown words say and no more ("an amount for a week"). Never
   shown: an amount for each kilogram of body weight, however it is written, and a part that stops just before
   "per". A table is read row by row, and a bare cell ("400 mg") is widened to its row where it stands in one place
   only. The same amount for the same people twice from one source is one row. Abbreviations in who received it are
   written out as the source itself writes them out (or from ten that have one meaning in this field). Up to six
   official pages are read; the second reader is asked about the 20 amounts nearest the question. The record keeps
   every amount the second reader refused, with its reason, and every amount its room did not hold.
12. **The second look** (22:54, 22:55). Its own answers: the system goes back to them. When new papers, summaries or
   official pages can be read for a question, when a source is retracted, or when an answer is "not complete", the answer
   is written again towards being complete, or taken down; what it was before is kept in the record. The checked answers:
   the system criticises, it does not edit. Where it finds research that conflicts with a checked claim it writes the
   conflict down with the sentences on both sides and a proposed change; a checked claim changes only through the checks
   of the checked lane (the editor's decision: an unseen edit by a free model would undo what "checked" means).
13. **What the page promises a reader who sends a question** (22:24): "Our system starts on it within half an hour. If it
   finds research it can read, the answer is usually here within the hour: your question then turns green under “Your
   questions” on the start page." A page says this only once the half-hourly run is on and has been seen to keep it
   (`data/auto/lane/policy.json`, `loop`); until then it says the plain truth ("Sent. We will check it …"). Every kept
   question is asked again at every publishing (each has a stamp of its own, `data/build.json`), and an open page that
   holds a waiting question learns of a newer site and offers to load it.
14. **"At least part of an answer"** (22:31: "like 999/1000 times"). Measured, not promised: how often a real question
   leaves a visitor with nothing is counted on the questions on file before and after each change
   (`scripts/insight/build_index.py --eval`), and the number is written here.

15. **The system decides where new information belongs, and starts the pages that are missing** (16 November 2026,
    13:52, his words: "this way it could also start adding information about other drugs too and make other drug
    categories or taxinomize where the new information belongs, in which drug page, or if it belongs in the statistics
    page, the test kit page, the emergency number, the general drug facts page all the pages that already exist and the
    new pages it understands it should develop"). Built the same hour, as code without a model
    (`scripts/auto/place.py`): every question and answer gets a home (a drug's page; a page to start; mixing;
    statistics; drug checking; law; big questions about drugs) and the other pages that list it. The editor filed each
    of the 272 names the site knew as drug words on a page that exists or on one of 54 pages to start, each under one of
    the site's classes or a new category (`data/auto/filing.json`); a research chemical is filed by the shape of its
    name. `data/auto/pages.json` ranks the pages to start by the questions that ask about them: demand first, a page is
    started because people ask. The editor's limits: the emergency page stays the senior author's own, so the system
    never writes there (a question about an overdose lives on the drug's page, waits for a person and points to that
    page); a number on the statistics page keeps the source rules of METHODS §10; a page the system starts shows a class
    only in a source's own words, and until a person has confirmed the class of a new drug, an answer about its amounts
    waits (the fixed line for opioids depends on the class). Measured on 447 real questions: 325 on a drug's page, 67
    general, 27 on a page to start, 18 mixing, 8 drug checking, 2 statistics; of 60 drawn at random the editor judged
    57 placed right, and the three kinds of miss have a rule now. Not built: the site showing an answer on its home page
    when that is not a drug's page, and the pages the system starts.
16. **A second free model service** (13:53, of the editor's offer of a free Groq key: "let's do whatever is optimal";
    14:05: he will add the key a little later). Looked up the same hour: GitHub's own free models, which would have
    needed no key, were retired on 30 July 2026 (docs.github.com); Groq's free plan, by its own page, still gives
    gpt-oss-120b, gpt-oss-20b and qwen3.8-27b 200,000 tokens a day each. So Groq it is. The lane is ready for the key
    (`team()` in `scripts/auto/lane.py`, `data/auto/lane/models.json`): team A lets the better writer of the trial write
    (gpt-oss-120b at Groq) with a second reader of another family; team B is the pair of lanes 4 to 6 with its second
    reader at Groq; the reader moves to Groq when Cloudflare's day is used up. Which team stands first is decided by
    the exam, which Groq's free tokens can pay for.
17. **"It should work as well as Fable 5.2"** (13:55: "we should make an algorithm so as to make our ai understand how
    to detect what it needs to give answers for questions and how to write these questions perfectly. it should work as
    well as fable 5.2. we can do it"; 13:56: "don't stop until it's finished ... have to be as perfect as absolutely
    possible i don't want limitations"). What the editor holds to: the free models are weaker readers and writers than
    the editor, and no rule makes them equal; what rules can do is make sure that what is shown is right and plain, by
    doing in small steps what the editor does in one, and by measuring against the editor's own reading. The steps, in
    order: (a) a plan before the search: what a question needs answered (for "can you get addicted to ketamine?":
    whether it happens, how often, tolerance, withdrawal, for whom), so that the search, the reading and the writing
    are held to it and the answer is complete when each need is met; (b) the editor's own worked answers as the
    writer's examples; (c) each real batch read by the editor, every fault a rule with a test (lanes 4 to 6 were made so);
    (d) the system's sentences compared with the checked claims of the same page before they are shown; (e) the exam
    for every second reader. The measure the senior author is given: of the sentences shown, how many the editor would
    not have written.

18. **YouTube as a place to learn what people ask** (16 November 2026, 18:56, his words: "also our site could see all drug
    questions and drug themed videos on youtube to get every idea possible! it's an open platform right?" and "or we
    can get access to it through a third site maybe"). Not built, and the editor's answer was no, from YouTube's own
    rules as read that hour (developers.google.com/youtube/terms/developer-policies): YouTube may not be scraped
    "directly or indirectly", so a third site is the same thing and a refusal is never gone around; the official free
    door (the YouTube Data API: 100 searches and 10,000 other units a day) forbids keeping what it returns for more
    than 30 days and using it "to create new or derived data or metrics", which is what a list of questions made from
    titles and comments would be, and it would oblige the site to carry YouTube's terms. What stays open: the senior
    author, as a person, may watch and read anything and paste titles and questions he sees (as with the Reddit pages),
    and the editor lists them the same day; and an open count the system may read by itself, with no key: Wikipedia's
    public page views (which drug articles people read most), to rank the pages to start. That is next after the
    batch of 17 November.

19. **How often people look a drug up** (16 November 2026; the open count named in decision 18). `scripts/auto/wiki_views.py`
    asks two public services of the Wikimedia Foundation (the article a title leads to; that article's views by
    people over the last twelve full months; the counts are CC0) for the titles `data/auto/filing.json` lists under
    "wiki", and writes `data/auto/demand-wiki.json`. Nothing of an article is read. It is used for one thing: the
    order of the pages to start among those our own evidence does not tell apart (`place.py --pages`). For nutmeg the
    article about its active substance is counted, not the spice's.
20. **The system asks by itself** (16 November 2026, 19:04: "site to think and expand"; 13:52: "the new pages it
    understands it should develop"). `scripts/auto/grow.py` lists questions without a model: the questions people ask
    about every drug (`data/auto/grow.json`: each from a ranked theme of `data/verification/demand-themes.md`, in
    people's words, with six true rewordings), for the pages the system should start and for the pages the site has
    where no answer is near. Demand first holds: no question exists because a paper does; themes that wait for a
    person have no template. Never twice, six a run, none while twelve of its own wait (`data/auto/grown.json`). A
    question about a drug without a page carries the page and the names papers use, and both finders search by them.
    Listing a question publishes nothing.
21. **"As Fable 5.2 would generate answers"** (16 November 2026, 21:11; and 13:55, decision 17). What was measured that
    evening (the exam, `data/auto/exam/`): the free second reader, asked with the right effort, catches about half of
    the small faults a careful reader catches; rules in code add a little; asked piece by piece it stops everything.
    The editor's answer: the route stays rules and measurement, and the step that is left is a stronger model that
    checks (and writes), free ones first (Mistral's free mode, Google's free tier, OpenRouter's free models: three
    keys asked of the senior author), then, if he chooses to pay, a top model through its API (prices read that hour
    and given to him). Every candidate sits the exam before it writes or checks anything. Open until he answers.
22. **The pages the system starts are shown as such** (site 2.8.0). An answer whose home is a page to start stands on
    that page, at an address of its own, listed under "All drugs" apart from the 30 checked pages and on "Written by
    our system". The page's first line says that our system started it and that a person has not checked it. A class
    is not shown on such a page (a class is a person's judgment, or a source's own words; neither is there yet). The
    emergency page is never written by the system.

23. **Our own models** (16 November 2026, 22:04: "this is why i wanted us to make our own ai. can we make the algorithm
    to read and write and that can be automated? ... if we can make our own ai we should that's what i was trying to do
    from the beginning, our own autonomous self expanding ai"; 22:15, of the editor's three steps: "make this perfect
    and finalized i want us to start this and it to work with no errors and outmost smartness"). He chose this over a
    paid key for an outside model. What it is: small models of our own for the steps where correctness is decided, run
    on GitHub's machines with no key and no service, like the search model (Pharmakon Insight).
    1. *A checker* ("does this passage support this sentence?"): first the open models made for that question sit the
       whole exam (`scripts/auto/nli.py`: MiniCheck, LettuceDetect); the best joins the lane as a second judge that
       must also accept every sentence; then it is trained on our own checked record (the cards our blind checkers
       passed, stopped and corrected; the editor's readings of the lane's own sentences; made-up wrong sentences of the
       kinds we have seen).
    2. *A reader* (which sentences of a source answer the question, word for word), measured and trained on our own
       claims and the passages they rest on.
    3. *A writer* (a source's sentences into our plain style), trained on our checked answers and on drafts of the free
       models that our own checker accepted; until it is good enough the free open models write.
    The rule that holds for every one of them, in code: a model replaces the one in use only if it does better on the
    exam (fewer wrong sentences let through, no more good ones stopped), and every trial's numbers are kept in the
    repository. What the editor told him is not possible: a model built from nothing that writes as the editor does;
    and "no errors" is not promised by anyone: the error rate is measured, shown and pushed down. Things fetched from
    outside (open models, their packages) run only in a job that may read the repository and holds no key
    (`.github/workflows/own.yml`, "Workshop": the job `make` reads and runs, the job `keep` writes and runs nothing from
    outside).
    How it is built (16 November 2026): a model of our own is a file of numbers (ONNX, 8-bit weights) with its
    tokenizer's table, kept among this repository's release files (`own-models`) and named with its SHA-256 and its
    numbers on the exams in `data/auto/own/candidates/`; the lane refuses a file whose SHA-256 is not the one written
    down (`scripts/auto/own.py`). A candidate is made in the workshop (`scripts/auto/workshop.py`), sits the exams as
    that very file with the lane's own code, and becomes the model in use (`data/auto/own/models.json`) only through
    `own.py adopt`, by the rule above. In the lane it is one more judge: every sentence a model wrote must score at
    least the candidate's threshold against the words it rests on (`lane.own_word`; a How line that fails is dropped,
    a short answer or a But is written again). If the model in use cannot be run, the lane publishes nothing by itself.
    Step one, measured the same evening (`data/auto/exam/nli-*.json`): the open models as they are tell a faulty
    sentence from a good one poorly (MiniCheck on RoBERTa: 65 times in 100, where 50 is chance; on Flan-T5, on the part
    it sat: 72). Where such a model earns a place is at a very low threshold: at 0.05 MiniCheck on RoBERTa caught 3 of
    the 22 faulty sentences and stopped 4 of 742 good ones; at 0.5 it caught 5 and stopped 78. So our own checker gets a
    small budget (it may stop one good card in twelve at most), because it is one judge of several and what each judge
    wrongly stops adds up. The gain has to come from step two, the training on our own record.
24. **Only free models, and two more free services** (16 November 2026, 22:34, with the keys he made from the
    editor's prompt: "Keys done: MISTRAL no, GEMINI yes, OPENROUTER yes ... Important: Pharmakon must use only free API
    models, with no billing, paid subscriptions, credit purchases or unexpected charges"). In code, not in a setting:
    at OpenRouter a model whose name does not end in ":free" is never asked, whatever a file names
    (`llm.never_paid`); a model of Google's whose free allowance is not written in `data/auto/lane/free-limits.json` is
    never asked; the paid interface in the client (`claude:`) has no key and no price file. What he read on Google AI
    Studio's own page is in that file, model by model: the two Gemma 4 models 30 calls a minute and 14,400 a day each;
    Gemini 3.1 and 3.5 Flash Lite 15 and 500; the other Flash models and Gemini 4 Hydrogen 5 and 20. We stop at nine
    tenths of a day's calls; Google's refusals for a minute are waited out, and its word that a day is used up is
    believed. OpenRouter's free models share about 50 calls a day (we stop at 45). Mistral gives no free access to its
    interface now: not used. What may be sent to these services is what may be sent to Groq: our own wording of a
    question and passages of public sources, never a visitor's words. Google's terms for the free tier (read on 16
    November 2026) say that paid services must be used "when making API Clients available to users" in the European
    Economic Area, Switzerland or the United Kingdom. The editor's reading, which is not a lawyer's: the lane is a
    program the senior author runs for himself; no visitor of the site ever reaches Google's interface, and what the
    lane sends is public text. He was told this in plain words and can end the use of Google's models with one word.
    Nothing of these services is used by the lane until a model has sat the exams.
25. **Three exams, and a panel of judges** (16 November 2026; decisions 17, 21 and 23). No single judge we have is good
    enough, so they are measured, alone and together, on our own checked work, and a sentence is kept only if every
    judge of the team accepts it.
    - *The cards* (`data/auto/exam/cards.json`, since 15 November): 318 quiz cards beside the lines they were written
      from, 31 of them wrong by a blind checker's word. `cards-where.json` (the editor, from each checker's words):
      in 21 of the 31 the fault sits in a sentence of the card's true part; in 10 it does not (a myth's own statement,
      the card as a whole, or a sentence that stands word for word in the lines), and a reader of sentences cannot see
      it.
    - *The lane's own sentences* (`lane-sentences.json`; `scripts/editor/label_auto.py`): every sentence the system
      wrote that the editor has read against the words it rests on, by the blind checkers' standard. 29 so far: 20
      good, 9 not (lanes 1 to 8: 9 of 25; lane 9: 0 of 4). It grows with every batch the editor reads; a verdict is
      never changed silently, and a rewritten sentence is a new item.
    - *Plain lines* (`lines.json`; `scripts/auto/exam_lines.py`; `labels-lines.json`): 488 plain lines beside the
      checked claims they were written from, with the blind checkers' verdicts: 432 good, and 56 that a checker changed
      because they said something the claim does not carry (the editor sorted every changed line from the checker's
      reason; 33 changed for form only are left out). This is the lane's own kind of task: a technical source, a plain
      line.
    The judges: the rules in code; the open models at the free services, each asked the lane's own question
    (`scripts/auto/exam_models.py`, `"exam": "cards" | "lane" | "lines" | "both" | "all"`); our own models. What every
    panel of them would have done on the items all its judges saw is counted from the results on file, with no model
    asked (`scripts/auto/panel.py`). A team may name further second readers (`"also"` in
    `data/auto/lane/models.json`): each is another model than the writer and than the second reader, needs a key and
    room, and its word counts like the second reader's; a team that names them is that team only with all of them.
    What the lane's own sentences asked of the rules in code the same evening: "causes" had stopped two good sentences
    and caught nothing (it now knows more of the ways a source says that one thing brings another); a ceiling said as
    the size ("by as much as 2 to 5 times" written as "2 to 5 times") is a kind of its own; "statistically
    significant" is a term; a denied word of sureness claims less. On the plain lines the rules catch 1 of 56: with a
    long source nearly every word is carried somewhere, so there the judges must be readers.
    *17 November 2026.* What the lane does NOT keep is on file from lane 11 on: every draft that was written again
    (each sentence with who refused it and why), every line that was dropped, every amount that was refused. The
    editor judges those sentences for the exam as well, so the exam can say two things about the lane as a whole
    (`python3 -I scripts/editor/label_auto.py rate`): of the sentences a lane KEPT, how many are not good (what a
    reader would have been shown wrong before the editor's reading: lane 10, 1 of 5), and of the ones it did not keep,
    how many were good (what it lost). A reader whose free plan gives 20 calls a day sits the lane's exam an answer
    at a time, in the lane's own call (`"how": ["together"]`: about seven calls for 34 sentences). Our own checker is
    asked in the lane with the passage around each quote; the exam keeps no passage (no page's text is kept), so the
    record now holds its score against the quotes alone as well, and the two are compared on real answers.
    A fourth exam, of ROWS: every row of an answer about amounts that the editor has read, with a verdict
    (`data/auto/exam/lane-rows.json`; `scripts/editor/label_rows.py`, which can read the records as they stood at a
    commit). After the night of 17 November: 90 rows, 9 not good; by lane 10 to 14: 2 of 19, 0 of 19, 5 of 28, 2 of
    14, 0 of 10. Lane 11 read clean and lane 12 did not on the same three questions, because the reader copies
    differently each time: a clean batch on questions the rules were mended on proves little, and the switch for
    publishing answers about amounts by themselves waits for a clean batch of questions the lane has never seen.
    For that the lane has a trial (lane 15): a request may hold questions that are NOT on the site's list
    (`"trial": [{"id": "t_...", "q": "...", "drugs": ["lsd"]}]` in a `lane-*.json`); the lane finds, reads, writes and
    checks them like any other, and what it makes is written to `data/auto/trial/` and can never be shown, placed or
    counted as an answer. The editor reads those records like the others (`read_auto.py --trial`,
    `label_rows.py --trial`), and their rows go into the exam of rows.
    - *Lane 16* (17 November 2026, after the editor read what lane 15 wrote for the senior author's own two questions; 22
      sentences judged, 18 good, 4 not good). Three faults, each with its rule and test. (1) The second reader refused
      the opening word "It depends." as "not stated in any passage"; the writer then left the word out and broke the
      rule that asks for it: no answer, and a good draft lost. The opening word is now taken out of the sentence the
      readers set beside the passages (`opener_of`) and judged apart, as the answer to the question (the checker's
      "opening"). (2) "A 2026 review found ... long-term use and testicular tumors": the review only cites an earlier
      meta-analysis for that, and the second reader accepted it twice. `second_hand()` reads from the passage whether a
      finding is reported from another study ("A meta-analysis in 2019 ... found", "According to a study", "However,
      ..." after such a sentence); the writer is told, and a sentence that says its source found such a thing breaks a
      rule. (3) "wax and flower forms linked to higher satisfaction": true to its source, and a comparison of the forms
      of a drug for a wanted effect, which the site keeps for the section the senior author approves; a rule stops it.
      Also: where a team names several models for one further reader and the first cannot be asked (its day's free
      calls used up), the next is asked in the same answer instead of leaving the answer to wait.

26. **The page reads a question in more ways, and the aim is one error in a thousand** (17 November 2026, 10:39 to
    11:11, his words: "it should understand and correctly diagnoze every instance and meaning of human language"; of
    "We have no answer to this. Pharmakon answers questions about drugs" under his unfinished "can i die from " and
    under "can a gay man go to the court": "this is pathetic it has to have 1/1000 error rate"; "ignore some questions
    as irrelevant to drugs at a 1000 to 1 accuracy rate"; "if a user makes a question about a different drug our ai
    should create that drug page"; "i want us to invlolve everything human language can consist of taken from every
    instance of how people actually write on the internet"; and of his two sent questions: "i cannot click on them to
    see the answer").
    - *What site 2.9.0 does* (words only, the same on the page and in the build; `site/insight/scope.json`,
      "unfinished"; `insUnfinished`, `Ranker.unfinished`). A question is read as **not finished** when its last word
      cannot end a question ("can i die from"), when a drug is named and only function words are said of it ("is
      cocaine"), when no drug is named and every word could be asked of any drug ("is it addictive", off a drug's
      page), or when its last word is the beginning of a drug's name or of a known word ("can i die from coc"). It gets
      no verdict and no way to send it: "Which drug do you mean? Finish your question with its name and we will look."
      or "Go on. Finish your question about cocaine and we will look.", and what was found stands under "You may mean"
      (never as a best match). `scripts/auto/ask.py` never lists such a question. A question that is **not about
      drugs** by its words is told what the page read: "This does not look like a question about drugs. ... If yours is
      about one, name the drug, or send it to us."; where one word the model does not know stands among words that
      could be asked of any drug ("is tusi dangerous"): "We do not know “tusi” as a drug. If it is one, send us your
      question and we will look into it." Both keep the way to send, because the rule reads words and a drug question
      in everyday words must not be lost ("no false negatives"). In "Your questions" a question that waits can be
      opened (it is asked again in the box), and a sent question that is now on our list says so.
    - *Measured* (`python3 -I scripts/insight/build_index.py --words`, no model needed; on the questions the lists
      were written with, so this is not a fresh measure): of 1,021 real forum questions none is called unfinished; of
      165 questions about other things, 1 ("why is this not working"); of forum questions cut after a word that cannot
      end a question, 1,119 of 1,176 are caught (the others are finished: "What is tramadol like"); cut just before
      the drug's name, 276 of 399 (the rest end on a word of content: "Is smoking or snorting"); cut in the middle of
      the name, 331 of 474. `scripts/insight/parity.js` holds the page to the build on 1,325 cut questions.
    - *What "one in a thousand" asks, and where we are.* The scope rule (is it about drugs?) took 94 in 100 fresh
      forum questions before their misses were added and none of 165 questions about other things. To say "at most 1
      wrong in 1,000" for a class needs about 3,000 fresh questions of that class with no error. So the number is
      measured and stated, never promised, and the firm line ("This is not a question about drugs", with no way to
      send) waits for it.
    - *The plan, in this order.* (a) A large open table of drug and medicine names with their other names (open data,
      fetched on GitHub's machines), so that an unknown name is recognised and gets its page to start (decision 15).
      (b) Misspelt names read as the drug they mean, where the word is not a word of its own and stands one letter from
      a name. (c) Real language in bulk: open collections of what people actually typed (search questions, forum
      questions), only where a licence allows it, fetched in the job that holds no key; never a visitor's words. A
      small reader trained on them for the page (about drugs or not, finished or not, which drug), on top of the model,
      with the words rule kept as a second check. (d) Fresh test sets of thousands of real questions for each class,
      and the measured error rate written here. "Every instance" of how people write cannot be had; millions of real
      examples and a measured error rate can.
    - *What stays as it is.* Free models only; a visitor's words are never shown on the site as typed (the list is in
      our own words) and go to no model service but Cloudflare's; the system starts pages and writes, rewrites and
      takes down its own answers, and never edits a checked claim.
    - *An open point, put to the senior author on 17 November 2026.* The scout keeps the questions people sent, cleaned
      of links, addresses and long numbers, in its working files (`data/auto/questions.json`, `data/auto/report.json`,
      `docs/MISSING.md`), and this repository is public. So far those files hold two questions, both his own tests. The
      privacy text says what is sent and kept, not that the kept words can be read in a public repository. Either the
      text says so, or the words stay in the store alone and the repository keeps our wording, the counts and a
      fingerprint. Not changed until he decides.

27. **Insight answers from every section, and every circumstance has its response** (17 November 2026, 12:56 to
    13:45. The senior author typed "do gay people", was told "This does not look like a question about drugs", sent it,
    and wrote: "we have to include our site responding perfectly to every circumstance this is what smartness is
    about". Then: "are drugs legal in greece" got "We haven't checked exactly this yet" while the site has the answer
    on its page of treaties: "pharmakon insight has to incorporate all information from the website from all
    sections"; "it should be apparent that the best way to use the website is Pharmakon Insight"; of "what is mytragina
    javanica": "hardcode is not enough our ai has to correct and update itself with all possible relevant online
    searches"; "i want the site to work perfectly without us"; "our search engine has to feel like a drug".)
    - *Site 2.9.2.* (1) Two more ways a question is not finished, by grammar and not by topic
      (`site/insight/scope.json`, "unfinished"): **open**, nothing but function words and words for people ("do gay
      people", "why do women"); **verb**, a helper verb and no main verb after it ("does smoking weed", "how long does
      the high", "can dogs"). Both are told "Go on. Finish your question and we will look." and have nothing to send;
      "Which drug do you mean?" is kept for a question that calls for a drug ("is it addictive", "can i die from").
      (2) The short forms people type are read as their words ("u", "ppl", "wat", "gonna"). (3) A name of two or three
      words that we do not know is named ("We do not know “mytragina javanica” as a drug"), not called "not about
      drugs". (4) **Routes to the site's other sections, by country**: the law ("are drugs legal in greece" opens
      Greece on the page of treaties and says what it has joined; "is weed legal in greece" opens cannabis' law part
      for Greece, without changing the reader's own country), the emergency numbers ("In Greece, call 112"), drug
      checking ("3 drug checking services in Spain"). A question of the law that the law part does not answer by itself
      keeps the line and the way to send it. (5) A question that is not in the Latin alphabet is asked for in English
      (and in Greek, for Greek). (6) An entry of one or two words that is a beginning ("can i") is told to go on, in
      place of "No match … Ask us". (7) A question already sent says so when opened again; a beginning that was sent
      is listed as "Not a whole question"; the list of the reader's questions shows the newest first.
    - *Measured* (`python3 -I scripts/insight/build_index.py --words`). The two new readings call none of the 1,021
      forum questions unfinished, none of the 165 questions about other things, and none of **2,324 question sentences
      the rules were not written with** (the first fresh measure of step d). On those 2,324 the older readings erred
      before this version (32 called unfinished) and were corrected with what the fresh set showed (stranded endings:
      "what do you use it for", "…looked down on", "…kick in", "tried this before"); 18 are still called unfinished, 13
      of them the site's own questions that are asked on a drug's page ("How do people take it?": off the page "which
      drug?" is the right reading). Questions cut as a reader who is still typing leaves them: before the name 292 of
      399 (2.9.1: 276), inside the name 350 of 474 (331), after a word that cannot end a question 1,115 of 1,176
      (1,119; four that end "…days after" now read as finished). The page and the build read 1,370 cut questions the
      same way (`scripts/insight/parity.js`). Not yet a fresh measure of the new readings' misses: fragments are made
      by cutting, and a cut is not always a fragment.
    - *What he asked for next, in this order* (`scripts/editor/next-steps.md`). (a) **Names the system does not
      know**: looked up in open name services that allow it (species, medicines, chemicals), on GitHub's machines in
      the job that holds no key, and kept in a table the build reads, so that "mytragina javanica" becomes *Mitragyna
      javanica* without a list written by hand. (b) **Pages for drugs without one** (kanna, *Mitragyna javanica*):
      the system's pages of decision 22, in the form of the site's own pages, with pictures only under an open licence
      and a line where a picture was not checked by a person; pictures also where an existing page lacks them. (c)
      **One list on phone and desktop without an account**: a private link or QR code, the list encrypted on the
      device so that the store holds what it cannot read; "as easy as it is now". (d) **Insight looks like what it is**:
      the way to use the site, not a search box. (e) **What the site needs, found by itself** ("it has to think about
      what the site needs objectively even before us").
    - *Step a, built (site 2.9.3, 17 November).* What the probe found (`data/auto/names/probe.json`): GBIF's species
      matcher, RxNorm's approximate match and PubChem's name completion allow programs and answer ("Mytragina javanica"
      came back as *Mitragyna javanica*, a plant; "xanex" as Xanax; "mesembrin" as Mesembrine). NCBI's spelling
      suggestion, Wikipedia's search, Wikimedia Commons' search, iNaturalist's and Openverse's addresses are not allowed
      by their robots.txt and were not asked. GBIF's records with pictures are allowed (for step b). The lookup
      (`scripts/auto/names_open.py`, learn) runs in the half-hourly run after the scout: only the unknown word or words
      of a sent question go out (`build_index.stranger`; from a file of the run, never the repository, never the
      question); two words go to GBIF (plants and fungi), one word to RxNorm and then PubChem; an answer is taken only
      when it is the typed words with a letter or two wrong. A species or a chemical counts as a drug when Europe PMC
      holds two papers or more that name it with a word of drug use, a medicine when RxNorm puts it in the nervous
      system group. `data/auto/names/learned.json` keeps the name, its kind, the service's record and what was typed
      for it; a word that led nowhere is kept only as a mark made from it. The build reads the table: a learned drug's
      name is the name of a drug the site does not cover yet, and what was typed for it is read as the name on the page
      and in the run alike ("We read “mytragina javanica” as Mitragyna javanica"); a question set aside as not about
      drugs is looked at again once its name is known (`scripts/auto/ask.py`), and a new name is a reason to publish
      (`scripts/auto/tick.py`). The privacy text says so. Not measured yet on real traffic: how often a service's answer
      is wrong although it is close; every learned name is in the table to be read by the editor.
    - *Step b, built (site 2.12.0, protocol 0.5.4, 17 November).* **Pages people asked about are shown before there is
      an answer, in the form of a drug's page.** A page the system should start (`data/auto/pages.json`) is shown as soon
      as a listed question belongs to it: six on this day (kanna and *Mitragyna javanica*, which he asked about;
      nootropics and supplements, anabolic steroids, NBOMes and ketamine analogues, from the forums' questions and the
      system's own). The page (`site/src/app.insight.js`, autoPageHtml; `#auto/p-kanna`, its parts
      `#auto/p-kanna/part-p-looks`) has a drug page's header and a drug page's menu of parts: what it looks like, what
      people ask (each listed question in our words, "Not answered yet", "Tell me when it is answered"), and what our
      system wrote. Its first line: "People asked about kanna, and the site had no page. Our system started this one by
      itself. It has not written an answer yet. A person has not checked this page." It shows no class; for a plant or a
      fungus, the species' name and the word "Plant" or "Fungus", where GBIF matches the name exactly. **Pictures**
      (`scripts/auto/pictures.py`, in the job that holds no key): from GBIF's records of what people saw, only CC0 and
      CC BY, each with its maker, licence and record (49 on file for 11 pages; 12 fetched, web copies in
      `site/photos-auto/`); under them: "Our system found these pictures by itself. They come from GBIF, an open record
      of plants and fungi that people saw and named. A person here has not checked them yet. A picture cannot tell you
      what you have."; each is also named among the site's photo credits. The editor looked at the twelve
      (`looked_by_editor`): kanna's three are shown; six are held with their reasons (a dead winter plant, one leaf on
      the ground, two plants in one picture, a pale cap that does not show the look people know) and a fetch was asked
      for in their place; three wait for their pages. The site's rules for photos stand for these pictures too
      (`docs/WRITING-RULES.md`, his words of 18 October: never people or hands, the thing itself as people meet it,
      nothing else that takes the eye), and no program can judge that yet: so a fetched picture is shown only after the
      editor has looked at it, and carries the line he asked for ("if the pictures have not been verified … a small
      disclaimer") until a person has. A judge of pictures that is measured first is what would let this run without
      the editor.
      **Insight**: a question that names such a drug is shown the way to its page first ("can i get high with kanna":
      "A page our system started · Kanna: pictures and what people ask"), keeps "We haven't checked exactly this yet"
      and the way to send it, and is no longer shown answers about other drugs that the word search found by a stray
      word; the very question a page lists is told "Not answered yet. A question like yours is on our list"; "what
      does kanna look like" goes to the pictures; the name alone finds the page, also with a letter wrong. The
      half-hourly run publishes when the pages, their listed questions or the pictures change (`scripts/auto/tick.py`).
      Checks: auto 96, insight 157, site24 108 (a started page is walked through like every page), parity, smoke 9;
      they go by whatever pages the build shows that day. *Not built*: pictures of other forms (the dried plant, a
      powder, capsules: GBIF holds the living plant, and the other open picture stores do not allow a program);
      pictures for pages that are not a plant or a fungus; a judge of what a picture shows (today the editor looks);
      a question on a started page's list found by meaning (today only by the same words: the system's own list is
      not in the page's index of listed questions; to be measured first); a question asked on a started page read as
      a question about that page.
    - *What stays.* Free models only. A refusal by a site is never gone around. The Section 7 gate and the rule on
      amounts stand as written. Nothing new that the lane writes is shown until it reads clean (`hold_new`); a started
      page's questions and pictures are shown by their own rules, each with its line.
28. **Places by meaning, figures by question, the lane running again, and a school for the system's language**
    (17 November 2026, 16:33 to 17:26 Athens). His words: "our ai system has to always improve how it understands human
    language by learning from the language people use online and from the language people use in our website. it has to
    always improve by itself"; "it should not depend on us to get better"; "like the best apis in the world". Of "how
    can i use test kits at home", which got "We haven't checked exactly this yet" above a list of rows: "i think i should
    be answered and be given links etc and i think we already have info about that on the website. man we have to
    incorporate every instance of human language it is still stupid". With a picture of Chrome offering his saved
    addresses over the box: "i don't want any browser specific recommended choices only what the site recommends". Of the
    rows under "How many people die from methamphetamine": "completely irrelevant ... this creates visual clutter". Of
    "How many people die from heroin": "it should be much easier to find what I want this is so confusing I read so many
    things I don't want to read"; the Statistics page it sent him to showed "irrelevant" figures; "this is such a simple
    question ... our site is very lacking". Of his own sent questions still waiting: "why aren't they being automaatically
    answered? this should be done as fast and good as possible"; "the site should be as full as it gets as soon as possible
    it has not got answers for very basic questions it should develop so much".
    - *A place of the site is found by the meaning of a question* (site 2.13.0). The routes were patterns of words:
      "how can i use test kits at home" matched none. Now every place of the site (28 of them; `site/insight/places.json`)
      is described by questions it truly holds something on (344 ways), each read by the same small model that reads a
      visitor's question, on the visitor's device. Near enough (0.80), the place is the answer; nearer than 0.66, it is
      offered as a place to look; a drug page's own part (test kits, the law, doses, looks, mixing) where one drug is
      named. Measured (`build_index.py --places`): of 89 questions written apart from the ways
      (`data/verification/insight/places-gold.json`) 79 are sent to the right place and none to a wrong one; of 1,021
      forum questions 43 are sent to a place and 85 held back; of 165 questions about other things, none. Rows found by
      words alone stay only when near in meaning (0.4), and the rest wait behind "More results (N)". The box says in
      every way a browser and a password manager read that it is a search box with its own list; this could not be
      tried here (a browser without a window has no saved addresses): his own look decides.
    - *A question that asks for a count is answered from the official figures* (site 2.14.0). "How many people die
      from heroin" now gets, first, the figures for that drug and that kind of count (deaths, treatment, use, disorder,
      harm) from the checked rows of the Statistics page, the lowest and the highest as one line with place and year, and
      the link opens the Statistics page on that drug and that kind. Only rows whose own label names the drug; deaths
      only where the row counts deaths.
    - *The lane.* It had been paused by the editor since 16 November; a question without an answer was tried again after
      a week; kanna and *Mitragyna javanica*, which have no page, were searched without their own names as a required
      word. All three changed at 15:59 UTC: the pause is lifted, a question is tried again the next day, a drug without a
      page is searched by its names (`papers.page_names`). "Does cannabis make sex better?" passed the models and waited
      for a further reader; the editor read it: it said as an effect what its sources report as people's own accounts, so
      it is held (`data/auto/held.json`). "Does cannabis cause cancer?" disagrees with a checked answer that is a Section
      7 answer and is not shown: it waits for his "approve". **What limits a day is the free allowance**: on 17 November
      14 questions could be tried, and by 16:15 UTC no team had room (Cloudflare 8,781 of 9,000 neurons, 6,770 of them
      the reader's; Groq's strongest model 178,071 of 200,000 tokens). The allowances are new at 00:00 UTC (Google's at
      08:00). Of 64 listed questions 46 had never been tried. So: team I, first in `data/auto/lane/models.json`, lets
      Google's free Gemini 3.5 Flash Lite read (500 calls a day), so that Cloudflare's day goes to the second reader; no
      gate changes (a reader only copies, and code checks every quote against its passage). Team K (Google's Gemma 4
      reads, plans and writes; the second reader stays) stands last and is to be tried by name. Read on the services'
      own pages the same evening: Cerebras gives its free trial "after adding a verified payment method": not used
      (decision 24); Mistral as before. The two small jobs of the half-hourly run (the look, the start of a publishing)
      ran on GitHub's small runner, which did not start twice within an hour (16:15 and 16:33 UTC; both runs were
      cancelled): they run on the usual runner now.
    - *The school: the design.* A daily run without any key (`scripts/auto/language.py`, in the Official
      workflow): it fetches open collections of questions people really typed (first: Natural Questions "open", the
      questions of Google Search users that Google published under CC BY-SA 3.0, 3,610 and 87,925 questions, from
      raw.githubusercontent.com, which has no robots.txt), asks the page's own reading of each (is it a whole question?),
      and counts how many finished questions per thousand it calls unfinished. What it may learn by itself, by evidence
      only: a verb it does not know (seen as a base form after "to" or a helper verb at least three times, and in at
      least two other forms), kept in `data/auto/language/learned.json` and read by the next build; nothing is kept
      unless the measure on the site's own sets (`measure_words`) is no worse. The same frame is to take the site's own
      questions next (a sent question that the site answered only after a second wording: the wording is learned, in our
      words), then spellings and street names. Each lesson: a source, a measure, a rule for what may be learned, a gate,
      a report. It needs no editor.
    - *The school: built the same evening, and its first two days* (`scripts/auto/language.py`; every day at 03:23 UTC in
      the Official workflow, which holds no key; `data/auto/language/`: `sources.json`, `learned.json`, `report.json`).
      It read 65,508 questions that people typed into Google (Natural Questions "open", CC BY-SA 3.0; the web client
      reads the first 6 MB of the large file) and let the page's own reader read each. **What it found was not what the
      design expected**: no finished question was called unfinished for want of a verb (one verb was learned: "snow");
      2,019 were called unfinished because they end on a word a question "cannot end on" ("how many super bowl games
      has the patriots played in"). So the same evening it got a third lesson, endings: two last words that end at
      least five different real questions which begin as a question does, the last a preposition. The pairs join the
      reader's own patterns as one pattern, the same string for the page and the build (`ending_pattern`). The measure
      now counts only what begins as a question does (57,973 of the 65,508): a search query that is a sentence to be
      completed ("the outer layer of the skin is the") is rightly called unfinished. **Second run: 19.9 of every
      thousand finished questions were called unfinished before, 13.4 after**; 31 endings learned ("stand for", "named
      after", "come from", "known as", "come on", "made of" ...); one refused by the gate ("made from": four cut-off
      drug questions of the site's own set would have passed as finished). On the site's own sets nothing moved (no
      whole forum question called unfinished; the cut-off ones caught as before). "what does thc stand for" and "how
      long until shrooms come on" are now read as finished; "can you die from" and "is it safe to mix weed with" are
      still read as unfinished. The questions visitors send (`data/auto/questions.json`) and the site's own question
      texts count as evidence beside the open collections; a visitor's question is only counted, never kept by this
      tool, never part of the measure. What it cannot learn yet, by its own report: 63 questions made only of everyday
      words that it takes for "which drug?" ("who has the most number one single hits"), 14 whose last word it takes
      for a word still being typed ("... on psych"), and the endings seen fewer than five times. Next lessons, in this
      order: everyday words with a letter wrong ("is ketmine adictive" finds nothing: only drug names are corrected
      now), the rest of the large file and further open collections (each needs its licence read first), the two
      smaller errors above.
29. **Simple first, the science one quiet tap away** (17 November 2026, 17:04 to 17:20 Athens). His words, of an
    answer's "Researchers disagree" box: "I think the users should get much faster answers to these with citations
    still but the answers for researchers should be very discreet and hidden our website should first be able to answer
    to every common simple human in a sense that makes the users it's easy and fast to understand the information";
    "the (Launiainen & Ojanperä, 2014) citation in the 'strongest evidence for no' has not a link to it every citation
    should have a link to it"; "when I click on the links of the in text citations I get lost because I can't find
    easily where I was before I shouldn't just scroll down I should continue being in the point where I was reading
    at"; of the list of sources: "the information that comes up is too research based and it's difficult for the casual
    user to find this interesting users should be able to find quick simple answers and only if they are crazy they
    should click to the scientific details"; "**This is how our website should be designed in general and what
    principles our ai should use**". Of a drug page's part: "I feel like all questions look the same and I don't want to
    read none this is an endless sea of questions ... find exactly what you want without reading so many words". Of
    Insight: "the search engine should be more apparent not only in the landing page but in all other pages of the
    website too, it should not just be a search engine"; "more consistent throughout the website"; "when you jump to
    another page because of a search while navigating it should be super easy to go back"; "the user should never feel
    lost and 'where am i' in the website".
    - *The principle, for every page and for everything the system writes* (also `docs/WRITING-RULES.md`, "Simple
      first"): (1) what a reader sees first answers the question in plain words, in a line or two, and says where it
      comes from; (2) the research (methods, numbers with their intervals, page numbers, quotations, references in full,
      the researchers' own arguments) is always there, one tap further, behind a quiet label, and never between a reader
      and the answer; (3) nothing opens somewhere else when it can open where the reader is, and a reader can always see
      where they are and how to go back; (4) a long list is led by its signposts (topics, counts), and each row shows only
      what tells it from the others; (5) the same thing looks and works the same on every page. Nothing checked is
      removed or reworded for this: only its place and its order change.
    - *Site 2.15.0, the evidence of an answer.* **Every citation is a link.** The text was escaped before it was read
      and the list in brackets was cut at every semicolon, also at the one that ends "&amp;": no citation of two authors
      in brackets was ever a link, on any answer. Now a reference is found in every form the checked texts use ("Hall &
      Degenhardt, 2009", "Hall and Degenhardt (2009)", "Zhao et al. 2023", "Poole et al. (2017, corrected in 2018)", the
      second year of "(Hughes & Stevens, 2010, 2012)", "Volkow 2014" where one source of the answer fits, "de la
      Torre" for "De La Torre"). Counted over the 2,768 texts the evidence shows for the 374 answers: 2,251 linked
      mentions before, 2,725 now; none of an answer's own sources is left unlinked in its canonical forms (a check now).
      Four mentions are left that code cannot decide (two works of the same authors and year named without their letter:
      "Hollander et al., 1995"; a relayed study; two whose anchors were removed): the editor's to settle in the text. A
      study we know only through another source ("Mittleman et al., 2001, as relayed by ...") has no reference of ours:
      the source that relays it is its link. A study card's own number in the researchers' text ("sc_...") opens that
      card. **A source opens where the reader is**: its card unfolds under the line being read, the line does not move,
      a second tap folds it away. **A source says in plain words** what it adds to this answer (the checked plain lines
      that rest on it) and what kind of study it is (twenty plain names for the study cards' designs), then "Open the
      paper"; the findings as recorded, with their places, the quotation, the APA reference and the study card are under
      "Scientific detail". **"Researchers disagree"** starts in plain words; the researchers' question and the five full
      texts are under one fold, "Both sides in full, for researchers". Where the two sides are written in plain words
      and blind-checked (`data/site/simple.json`, a claim's "sides": yes, no, read, and their sources), the box shows one
      line for each side with its sources and one for our reading: the place is ready, none is written yet (32 debates).
    - *Site 2.15.0, the pages.* **A closed answer is its question and the first line of its answer**, with the bars
      (their words are read aloud and shown when it opens): the cards of a part are half as tall. The topics of a part
      are its signposts, each with its count, and a part with eight answers or more and three topics or more starts with
      its topics in a row, each a jump to its answers. **Insight looks the same on every page**: the capsule of the
      start page, smaller, in the top bar, and it says so ("Ask Insight about cannabis"); before a word is typed it
      offers what people ask most about the drug whose page it is on. **The bar says where the reader is** ("Heroin ›
      Risks"). **The way back is always in reach**: at the top of a page it is the Back line, as before; once that line
      is out of sight the bar holds a Back button, named ("Back to Cannabis"). On a phone the bar's first row scrolls
      away and its second row stays: Insight and the way back, 58 px. The Menu button keeps its place.
    - *What a reader gave up.* A closed answer no longer shows its whole short answer: one tap opens it. This changes
      "redesign 2" of 13 November at his word.
    - *Not done yet.* The plain lines for the two sides of the 32 debates (to be written from the checked texts, read
      blind by readers that wrote none of them, and adjudicated: the checked lane's rule for plain lines). A plain line
      for what each source found, where no plain line of the answer rests on it. The same order on the old research
      page of an answer.
    - *Site 2.15.1, old phones.* Safari before 16.4 (every iPhone that stopped at iOS 15, and those not updated since
      early 2023) cannot read a look-behind in a pattern. Two were written as literals in the page's script, and a
      literal the browser cannot read stops the whole script: such a phone showed nothing at all, since before this
      version. Now no pattern of the page has one (`insNb` asks the browser first and uses the plain word edge where it
      cannot; the spelling pass takes the character before a word with it); `liveCites`, no longer called, is gone; the
      build refuses a look-behind anywhere else. Tried with every look-behind refused, as such a phone refuses it:
      Insight answers the same. Not tried on a real old phone: none is at hand.

30. **Something real within seconds for a question the site does not know** (17 November 2026, 22:11 and 22:14
    Athens). His words: "a big problem is that answers take too long to get responses and people are used to get
    responses instantly. We have to make an ai which is able to do that for questions it does not know"; "it feels
    stupid and slow our ai should be able to find answers almost instantly". With three pictures from his phone: "I
    asked 'how many people die from heroin' and it was 'answered' I got sent into the statistics and no statistic is
    about deaths from heroin... Our ai is stupid"; "'Statistics' with the back arrow is in front of the menu and covers
    a word behind it that I may want to read"; "I may want to read the history of questions I made somewhere although
    it has to be discreet"; of the kanna row on his list: "has words in front of its text too ... bad design"; "when I
    click on 'see the evidence' I see the answer again and I have to scroll down to see the sources the sources should
    just come down and when I click on 'See the evidence' again they should hide. That way I would not feel lost";
    "these should be removed from the landing page 'Try is ketamine addictive ...'".
    - *Site 2.15.3, the faults.* A figure has its own address (`#numbers/part-n-europe/f-death-heroin`): it opens the
      place on that drug at that kind of count however it is reached (the "Answered" row of his list held only the
      place). The page's name at the start of a row of parts no longer stays in front of the row. A waiting row is one
      flow of words. "The evidence" on an answer unfolds the sources under it, plain words first; a second tap folds
      them; "All the scientific detail" opens the whole research view. No example questions on the start page. Past
      searches: the last thirty, on the device only, folded under one quiet line, **off until the reader turns it on**
      (the site keeps nothing typed unless the reader chooses so, and a phone is often shared; a list of questions about
      drugs is not for everyone who picks it up); turning it off clears it. Found on the way: in the results a
      machine-written answer's line squeezed the drug's name into a column one letter wide on a phone.
    - *Site 2.16.0, at once.* An answer of ours takes a day or two, because papers have to be found, read and checked.
      What has been published on a question can be looked up in seconds. When a reader sends a question, the page asks
      the site's own server (`/api/find` in `site/worker/_worker.js`) for the papers on its drug and its key words in
      Europe PMC, the open index of medical research, and shows up to six under the "Sent" line: title, kind of paper,
      year, journal, free to read or not, and the link. With them: "We have not read these yet, and a title is not a
      finding. Our own answer follows." What leaves the device for it: the drug's names (a page's names; a started
      page's names; a word the model's list does not hold, for a drug we do not know) and up to five plain key words;
      never the sentence. What the server sends on: those terms, from itself. Nothing is kept or logged; Cloudflare may
      keep Europe PMC's reply for a day. **No model reads anything, so nothing is said that is not a record of a
      paper**, and it costs none of the free model allowance. Not looked up: a question about dying, overdose, amounts,
      pregnancy, children or an emergency (the lane's own list of what waits for a person), in the page and again in
      the server; a question that names no drug. Checks: the server's own test 57 (10 new), layout 137, Insight 177.
    - *What it is not, and what a written answer within seconds would take.* It is the sources, not an answer in plain
      words. A written answer at once means a model reading those papers while the reader waits. Two things stand in
      the way, and both are his to decide. (1) **The server has no model**: Cloudflare's Workers AI has to be bound to
      the site (in Cloudflare: Workers & Pages, pharmakon, Settings, Bindings, Add, Workers AI, variable name `AI`). (2)
      **The checks**: the lane's answer passes a reader, a writer, a second reader, further readers and our own checker,
      about 1,200 neurons and several minutes; the free day leaves about 1,000 neurons beside the lane, so a few answers
      a day at that price, or many with fewer checks. The step the editor proposes, which loosens nothing: with the
      binding, the server asks the model for **one fragment of each paper's own summary, at most 15 words, that bears on
      the question**, and code checks that every fragment stands word for word in that summary before it is shown. The
      reader then sees within seconds what the research says in its own words, with its link; nothing is written by a
      model that a reader could take for our finding. About 50 neurons a question.

31. **By itself, at once, and understood** (17 November 2026, 23:17 to 23:57 Athens). His words, in the order he wrote
    them. Of the line under the box on the start page ("Insight answers on your own device, from research we checked,
    each country's law, emergency numbers, drug checking and what is known about mixing"): "this is limiting Pharmakon
    insight ... it's about everything there are no limits". With a picture of unrelated rows under "does kanna help with
    anxiety": "did you make insight more stupid?"; then: "oh it loaded"; "for a few seconds it didn't and i thought it
    was stupid". Of the answer within seconds (decision 30): "we have to make instant as good as getting answers from a
    very good claude api. whatever it takes. you can give me a prompt with steps that i can do with chatgpt". Of the
    research list that came only after "Send": "it should automatically search the user should not even have to click
    it"; and, typing a question he had already sent: "now when i type it again the sites do not show". With a picture
    of "how many heroin deaths in america" answered by the figure for the European Union: "the ai should understand
    what i mean! it should send the question immediately in every instance and the user should be notified make it
    ... smart always". And: "Pharmakon Insight under Pharmakon is a bit redundant it is the same logo and the same
    first word. although i like the name Pharmakon Insight i don't know ... how we should include it".
    - *Site 2.16.1 (18 November, 00:12 Athens).*
      **The research comes by itself, every time.** Whenever Insight has no answer of ours to a whole question about a
      drug (not answered; a question like it on our list; a word we do not know as a drug), in the results and in the
      sheet, sent or not, the page looks the published research up (`insAuto`, `/api/find`) and puts it under the line
      that says so. In the results it waits 0.7 s so that nothing is asked while the reader types; on Enter at once;
      what it found is kept for the visit, so the same question is not asked twice. What leaves the device is what
      left it in 2.16.0: the drug's names and up to five plain key words, never the sentence. The quiet line at the
      head of the results now says exactly that ("With no answer of ours, only the drug's name and a few key words go
      out, to look up research"), and About us, Privacy has a switch for it on the reader's own device
      (`pk-auto`): off, one quiet button looks it up on a tap. The page learns from its one question to the server
      (`GET /api/ask`: `find`) whether research can be looked up at all, so a copy of the site without the server asks
      nothing.
      **The place a count names is read.** "how many heroin deaths in america" was answered with the EU's 1,600: the
      figures were chosen by drug and kind and the place asked for was not read. `insFigPlace` reads it (the world,
      Europe, a country by any of its names, "americans", "here" for the reader's own country) and `insFigures` marks
      the figures from it. The site has no count of heroin deaths in the United States; so the page now says "We have
      no checked figure on this for the United States yet", the question stays open (it can be sent, and the reader's
      list does not call it answered), and the EU's figure stands under "Figures from other places", never as the
      answer. "heroin deaths in the us", "cocaine statistics in europe": a few words with the place after them are a
      count too.
      **The seconds while Insight gets ready.** The unrelated rows were the plain word search, shown while Insight was
      starting (it has to be started on every opening of the page). A device that has fetched Insight before now starts
      it when the page opens (`pk-ins-had`; nothing is downloaded for it: the files are in the browser's cache; a first
      visit still fetches them on first use, and a connection that saves data only when asked). While it gets ready a
      whole question gets one calm line, "One moment: Insight is getting ready to read your question…", and no row
      found by a word in common (a drug's own page stays; a name alone keeps its rows); on a slow first download the
      rows come back after eight seconds under a line that says what they are. When Insight cannot start, the page
      says so and offers to try again: it no longer fails without a word.
      **The start page.** The line under the box is "In your own words. No judgement." (the box itself says "Ask
      anything about drugs"): nothing lists what Insight is "about". Under the bar that already says Pharmakon, with
      the mark, the name is said by its own word alone, "Insight", in the site's colour: no second mark and no second
      "Pharmakon". The whole name stands where nothing around says Pharmakon (the box's label for a screen reader,
      "This is Pharmakon Insight.", About us).
    - *Site 2.17.0 (18 November, 00:49 Athens): the question, sent by itself, and the reader told.* His words: "it
      should send the question immediately in every instance and the user should be notified".
      **What the reader sees.** A whole question about a drug that Insight has no answer to no longer has a button.
      Once it has stood unchanged for 2.5 seconds in the results (so that a sentence still being typed is not sent
      piece by piece), or at once on Enter, the page sends it and says so in the same place: "Sent to our system, so
      that it gets answered. It turns green under 'Your questions' on the start page when it is." with one quiet way
      out beside it, "Don't send mine", which switches it off on that device. The question is put on the reader's own
      list like one they sent themselves; a beginning that went out a moment before the whole question leaves that
      list; a question the reader took off the list is not put back in that visit. The line at the head of the results
      says what is true now: "A question we have no answer to is sent to our system by itself, so that it gets
      answered: no name, no address." A count asked for a place we hold no figure for is sent in the same way (so the
      system learns that the United States' figures are wanted).
      **What is not sent by itself.** A beginning; a question that is not about drugs (its quiet "send it to us"
      stays); what the site does not answer; a question Insight answers. A word we do not know as a drug is sent by
      itself only when research is published under that name (the lookup found papers): then it is most likely a drug
      the system has yet to learn. For a question like one on our list nothing of the reader's is sent: the device
      counts the listed question by its number, as before, and the LISTED question (the list's words) is put on the
      reader's list by itself, so that they are told when it is answered.
      **The editor's own rule for these, which he did not ask for and which stands unless he says otherwise.** Nobody
      pressed anything to send such a question, so its words are never written into the public repository. The server
      keeps it apart (`aq:` keys, 180 days; counted with the question somebody chose to send when it is the very same
      one; at most 250 a day, so that such questions can never crowd out one that somebody sent). The half-hourly run
      reads them into a file of the run's own temporary folder (`fetch_questions.py --auto`), the scout's second pass
      writes everything there (`--out`, `--report`), and `ask.py --report` makes the item on the system's list from
      it: OUR wording, and a fingerprint of the visitor's words in its state, as for every question. The questions
      people chose to send before are still in `data/auto/questions.json`, `data/auto/report.json` and
      `docs/MISSING.md`: whether those stay public is still his to say ("keep them private").
      **The switch.** About us, Privacy: "Send unanswered questions and look up research by themselves" (`pk-auto`).
      Off: the button to send by hand is back, saying what it sends, and one quiet button looks research up.
      **Not tied to the browser's "do not track" wish**, unlike the counting of listed questions: nothing here follows
      a person (no name, no address, no cookie, no number for the device), and a reader whose browser sends that wish
      would otherwise meet a site that looks broken. The notice and its own way out are what the reader gets.
    - *The written answer within seconds (site 2.18; the server's part is in 2.17 and does nothing until the binding
      exists).* `POST /api/answer` in `site/worker/_worker.js`: for a question about a drug that the site has no
      answer to, the summaries of the papers Europe PMC finds are read by one model run by Cloudflare itself (Workers
      AI: `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, the lane's writer, which keeps to a form), which writes one to
      three sentences, each saying what ONE paper found, each with that paper's own words (at most 15, copied) and
      its link. The code decides what is shown, not the model; a sentence that fails any of these is thrown away:
      its quoted words stand in its paper's summary, character for character; it names the kind of paper it rests on
      as Europe PMC files it, and no other year; every number in it is in that summary; no amount, dose or timing, no
      advice, nothing on making an effect stronger, no way of taking compared with another; a word that makes a
      finding bigger or surer only where the summary has that word; a summary about animals or cells says so; it
      bears on the question. Not answered there: dying, overdose, amounts, pregnancy, children, suicide (they wait for
      a person, as in the lane), and what research summaries cannot answer (the law, prices, drug tests).
      It is shown under its own label and is never an answer of ours: nothing of it enters the site's data; the
      question still goes to the lane, which reads the papers themselves.
      **Why not the lane's own checks.** The lane's exam (decision 23) measured the free models as judges: the best of
      them let through as many wrong cards as chance. What worked there was a model that copies the source's words and
      code that decides. The answer within seconds is built on exactly that and on nothing a model judges.
      **What it costs.** Cloudflare's free allowance is 10,000 neurons a day for the whole account. The answer within
      seconds stops by itself at 3,500 a day and 60 new answers (`IA` in the worker; counted in the store under
      `ian:<day>`); the lane now stops at 6,000 (`OUR_LIMIT` in `scripts/auto/llm.py`, was 9,000). About 100 neurons
      an answer: some 30 new questions a day; an answer once written is kept for 30 days and given again without a
      model. On the free plan a used-up day ends in an error, never in a charge (Cloudflare's pricing page, read on
      18 November 2026: "further operations will fail with an error"); the page then shows the papers as before.
      **What is kept.** The drug's names, the key words, the sentences that passed with their papers, the model and
      the time (`ia:` keys, 30 days); never the reader's sentence: so that the editors can read everything the system
      wrote this way. Reading them into the editors' view is the next step (`scripts/editor/next-steps.md`).
      **His step.** Cloudflare, Workers & Pages, pharmakon, Settings, Production, Bindings, Add, Workers AI, variable
      name `AI`; then one publishing. Given to him on 17 November at 23:45 with a prompt for ChatGPT that asks for no
      token, key or account number.
    - *Site 2.18.0 (18 November): the page's part.* Where the server says it can (`GET /api/ask`: `quick`, asked once
      on every opening of the page now, not once per tab, so that a tab left open learns of the binding), a question
      that is sent by itself also gets its few sentences: asked for 1.2 s after the result stands (at once on Enter),
      once per question per visit, shown right under the line that says we have no answer of ours and above the list
      of papers, as "In short, from the papers' own summaries": each sentence, then its paper as a link (kind, year,
      journal) and "The paper's own words: ...". Last, the line that says who wrote it and what was not read: "Written
      just now by our system from the summaries of these papers. It has not read the papers themselves, and no person
      has checked it. Our own answer follows when it is ready." (an answer given again from the store says the day it
      was written). With the reader's switch off, one quiet button asks for it. The site says how it is made under
      "Answers written by our system" (Methods) and what goes where under Privacy.
      **How the editor sees it work.** The workspace cannot reach the site, so every publishing run now asks the live
      server three things and writes the replies into its notes (`scripts/auto/live_check.py`; lines that begin
      "server:" in `data/auto/deploy/_last-run.txt`): what the server can do, the research it finds for the editor's
      own test question ("does kanna help with anxiety"), and the answer within seconds with every sentence that
      passed. No key, no visitor's words; the server keeps an answer for 30 days, so the test costs the free allowance
      once.
      **What it is not, said plainly.** It reads summaries, not papers; it says what single papers found, not what the
      evidence as a whole shows; a free model writes it and rules in code decide what may be shown, so it will often
      show one sentence, or none, where a strong model with the papers in hand would write a rounded answer. That
      rounded answer is the lane's, and the checked one is the editors'. The free allowance holds some 30 new
      questions a day; beyond that the reader gets the papers, as in 2.16.
      **Tried with the real model before a reader meets it (site 2.18.1).** The editor's workspace can reach neither
      the site nor the model, and on the site the model answers only once he has bound it. `scripts/auto/instant_trial.mjs`
      (the lane's workflow, a request `instant-*.json`) runs the very file the site's server runs, on GitHub's machine,
      with the model asked through Cloudflare's own API with the repository's key (the same model, account and free
      day; what it uses is written into the lane's ledger) and the real Europe PMC, on the editor's own questions. It
      writes `data/auto/instant/trial-*.json`: the sentences kept, the ones the checks refused with the reason, the
      model's raw words, the time taken. The server now keeps the refused sentences with their reasons beside each
      answer too (`drop`; never given to the page), and a number the summary writes as a word counts for its figure.
      **What is looked up, made more exact (site 2.18.2).** The editor printed what twenty real questions sent to the
      lookup and found five faults, mended in `insFindTerms` and `findQueries`: a question about a drug we do not know
      took a second everyday word as a drug's name ("is tianeptine addictive" searched for every paper with
      "addictive"): now only the first word that is no everyday word, nor made from one; the name the reader wrote was
      lost where a page stands for several drugs ("xanax" searched as benzodiazepines only): it now goes first, unless
      it is an everyday word ("weed", "acid", "speed" would find every paper that holds them); "GHB / GBL" was one name
      and found nothing: two names; a street name's own word counted as a key word ("magic" of "magic mushrooms"): the
      key words are read with the names taken out; words that stand in every summary were key words ("cause",
      "study", "time", "same"): left out. An everyday word now goes with the word papers use ("hungry": appetite;
      "nosebleeds": epistaxis; "concentrate": attention), and a key word is asked for in its one and its many
      ("migraines", "migraine").
      **Two small things with it.** "us heroin deaths": "us" is read as the country where it stands first or last in
      a few words that ask for a count ("how many of us use heroin" is not). The heading over the figures of other
      places is now "Figures we do have": for a country inside the EU, the EU's figure is not from another place.
      **What the papers say, in their own words (site 2.19.0, 18 November 2026).** The first trial with the real
      model ran at 02:05 (Athens) on 18 of the editor's own questions (`data/auto/instant/trial-20261118T0005-0001.json`:
      1,472 neurons; 4 to 17 seconds a question, of which the model took 4 to 13). Read line by line by the editor:
      (a) of 19 sentences that passed the rules of 2.18, about six said more than their paper: "may ameliorate
      laboratory stress/anxiety responding" became "ameliorates anxiety"; "GHB/GBL" became "GHB and GBL are used
      together"; a review of microdosing became "LSD caused no lasting personality benefits"; what a paper said of
      one benzodiazepine was said of them all. That is the rate the lane's exam found for free models (decision 23),
      and it is not one this site shows a reader, under any label;
      (b) 18 of the 52 quotations were one to three words: copied words that prove nothing;
      (c) the rule "bears on the question" refused true findings ("antidepressant" for depression, "dependence" for
      addiction);
      (d) the search was the weakest part: it asked for papers with ANY key word, the newest first, so "does
      modafinil improve memory" read reviews of sleepiness and of stroke.
      So 2.19 changes what the thing is. **The reader is shown the paper's own words, not the model's.** The model
      chooses up to three papers and, in each, the sentence that carries the finding, and points to words in it. Code
      then chooses at most 15 words of that sentence, in a row, that hold the words pointed to (`iaWindow`): from the
      start of the sentence or of a part of it to its end where that fits, and never leaving out a word the sentence
      turns on. "There was no evidence that the extract reduced anxiety" is shown with its "no evidence", or not at
      all; the same holds for a question or an aim before the words ("we examined whether"), for what sellers say
      ("is claimed to"), for a "may" that the 15 words do not hold themselves, and for a "no", a question or a "but"
      after them. "No" is read widely: not, never, without, fail, lack, non-significant, insufficient, unproven,
      little, few, weak, rarely, only, contrary, myth, false. Where 15 words cannot hold such a word together with
      the words pointed to, nothing of that sentence is shown. A sentence is not cut after "vs.", "e.g." or "et al."
      (cut there, a "no" could fall into another piece than the words it governs). No link is ever shown. Words that hold an amount, or dying, overdose, pregnancy or children, are never shown. A sentence that
      speaks of animals and of people at once is not shown in part. A line says "in animals or cells, not in people"
      where its sentence or its whole summary is about those, and "its summary covers work in animals or cells too"
      where a summary covers both and the sentence does not say which. The label of a summary's section ("RESULTS:")
      is not part of the paper's words.
      **The model's own sentence** is still written, and kept beside the line (`plain`: the sentence, the code's
      verdict, the reason; never given to the page), under a far stricter rule than 2.18's (`iaPlain`): every word of
      it must stand in the very sentence it rests on or in the paper's title, a "may" is kept, a "no" is neither
      gained nor lost. It is shown only where `IA.plain` is set, and that is set only after an exam: the editor reads
      the sentences this rule calls sound, from trials with the real model, against the papers' words, and counts.
      Until then the reader gets the papers' words, which cannot say more than the paper.
      **The search** (`findQueries`, `findPapers`): every key word must stand in a paper's title or summary; a key
      word and the word papers use for it are one thing asked two ways ("appetite|hungry"); a word is asked for in
      its one and its many and in its other spelling ("colour", "color"; "-ise", "-ize"); the most cited reviews on
      the very question come first, then the papers Europe PMC ranks first, then the other reviews; the wider
      searches (any one key word; reviews of the drug itself) only where that found fewer than three papers. Words
      every question holds are no key words ("improve", "lower", "change", "affect", "damage", "loss"); a few short
      ones are ("eye", "gut", "eat"); an organ goes with the word papers use ("heart": cardiac; "kidneys": renal).
      On a page that stands for several things ("Cannabis (THC, CBD)") the search is for the one the reader named
      ("does cbd help with sleep" is about CBD), and for all of them where the reader named none ("weed"). "Bears on the question" is now asked of the paper: a key word, or a word papers use for it
      (`IA_NEAR`), stands in the sentence, in the title or elsewhere in the summary; which of the three is kept, so
      that the editor can read how the lines found by title or summary alone look.
      **What a reader sees:** the heading "What the papers say, in their own words"; each line the paper's words in
      quotation marks, and under them the kind of paper, its year and its journal as the link; then "Chosen just now
      by our system from the summaries of these papers: the words are the papers' own. It has not read the papers
      themselves, and no person has checked its choice. Our own answer follows when it is ready."
      **Checks:** `scripts/ux/worker_test.mjs` (156: the choice of the 15 words on hard sentences, the model's
      sentence one fault at a time, the search) and `scripts/ux/site24_check.js` (the page, with a stand-in model).
      The trial script now writes, for each line, the shape of the rest of its sentence (little words only, every
      other word a "_"), so that a turning word left outside the 15 can be seen without copying a summary into the
      repository. A second trial follows this publishing (`data/auto/requests/instant-0002.json`).
      **Said plainly to the senior author.** He asked for "instant as good as getting answers from a very good claude
      api". For WRITTEN answers that is not reachable with free models at this site's bar: the trial measured it.
      What is reachable, and built: within seconds the reader gets the most cited papers on the question and their
      own words on it, with nothing of the system's said in between, and the written answer follows from the lane. A
      fluent instant answer at the site's bar needs a strong model, and those are paid: his rule ("only free") stands
      until he changes it.
      **No model: each paper's own words by fixed rule (site 2.20.0, 18 November 2026, 03:15 to 05:30).** The
      second trial ran right after 2.19 was published (`data/auto/instant/trial-20261118T0112-0002.json`: 26 of the
      editor's questions, the real model, 1,941 neurons, five seconds at the median). The paper's own words could no
      longer say more than the paper; what the model added was still wrong:
      (a) it chose sentences about aims and methods ("Comprehensive literature reviews of ... have been conducted"
      was shown as "evidence supporting cannabis/cannabinoids in the treatment of pain") and lists of what a
      questionnaire asked ("better able to concentrate ... after EC use") as if they were findings;
      (b) words were cut loose from what they were about: under "does cocaine cause nosebleeds", "Bleeding occurred
      in 32 patients receiving cocaine (60.4%)", from a trial of cocaine as a medicine against bleeding at
      intubation; "improvements in appetite", from a case report on a horse;
      (c) of its own 18 sentences that the strict rule of 2.19 called sound (every word in the source sentence), the
      editor found eight that said more or other than their source ("Preclinical research has generally supported
      anecdotal claims that ibogaine ..." became "A 2013 review says ibogaine attenuates withdrawal symptoms");
      (d) the most cited papers that only MENTION a drug read as answers: for "GHB", a meta-analysis on diabetes
      (GHb is glycated haemoglobin); for amphetamine, the phencyclidine model of schizophrenia.
      So the model is taken out. **What a paper found stands at the end of its summary, in words that hold the
      question's key word: a rule can find that**, in a fraction of a second, for nothing, the same every time, and
      with the reader's sentence sent to nobody. `/api/find` now gives each paper with, where the rules find them,
      at most 15 of its own words (`iaPick`, `iaWindow` in `site/worker/_worker.js`); `/api/answer` answers that it
      is off; the page shows the words in quotation marks under the paper's title (so they are always read in their
      paper's frame: the cocaine trial's words stand under "Cocaine versus xylometazoline to prevent epistaxis after
      nasotracheal intubation"), and the separate block of 2.18 and 2.19 is gone.
      **The rule, as it stands after seven trials without a model** (trials 3 to 9, on GitHub's machines with the
      real Europe PMC, free; 44 and then 56 of the editor's own questions each; every line read, the rule mended,
      a test written; `data/auto/instant/trial-*-0003.json` to `-0009.json`; `iaPick`, `iaWindow`):
      which sentence: one under a label for results or conclusions, or, in a summary without labels, in its later
      half; that holds a key word of the question or a word papers use for it (`IA_NEAR`: "5-HT" for serotonin,
      "dependence" for addiction); with every key word in the sentence or the title; that NAMES THE DRUG, or, in a
      paper about the drug, says "the extract", "this compound", "its use", "regular consumption" (trial 6: of
      twelve shown sentences that named neither, ten were about something else: "Chronic METH use was ..." in a
      paper on MDMA and methamphetamine, "His epistaxis was successfully treated", "Genetic testing ... was also
      undertaken"). Never a sentence about aims or methods ("We also review ...", "We then estimated ..."), one
      that says what should be looked at next ("may be warranted", "are pending", "is critical", "highlight
      potential intervention targets"), an editors' note, or any sentence of a paper whose title is about what
      waits for a person;
      which words: a whole part of that sentence, at most 15 words. The run ends where the sentence ends, or at a
      comma after which the sentence only adds something (", with ...", ", which ...", ", suggesting ...", a new
      clause after ", and"), or before brackets after which it ends or only adds (never "... 40 of 52 | (76.9%) of
      cases"); it begins where the sentence or a part of it begins (also after ", but"), or after words that only
      lead in ("We found | no evidence that ...", "there was | no ..."), never after the words that say whom it is
      about ("Carriers of the allele were | most likely to ... if they used cannabis"), never with a word that
      hangs on what was cut ("which", "characterized by", a preposition) nor inside a part that begins with a
      preposition ("..., for | the prevention of epistaxis ..."), never with the items of a list or cut inside
      one, never after brackets in the middle of what the sentence is about. THE RUN ITSELF NAMES THE DRUG or
      says "the extract" (trial 7: "... these results suggest that | some panic disorder patients may have
      abnormalities in neuronal systems involving adenosine", of a sentence that named caffeine elsewhere); the
      name counts inside a joined word ("MDMA-assisted therapy"). No word the sentence turns on is left outside
      the run (as in 2.19, and the kind of evidence before it: "in case reports", "an open-label pilot"), nor the
      part that says of whom or when the sentence holds ("Among adults with treatment-resistant depression, |
      ...", "When used daily, | ...", "During withdrawal, | ..."; not the study itself, "In this trial of sixty
      adults, ...", nor "After the drug, ..."), nor words that point back to another sentence ("these effects",
      "in this context"). A clause that opens the sentence with "Although ..." does not govern what follows its
      comma;
      never shown: a sentence that holds an amount, a dose or timing, how strong a product is ("high in
      cannabidiol", "potency"), dying, overdose, pregnancy, children, taking drugs together, making an effect
      stronger, or ways of taking compared (such a word often carries the condition or the people a finding is
      about: cut around it, the rest would say more); advice and promises of safety ("should", "avoid", "safe",
      "well tolerated": the words go around them, and nothing after them is shown); links; statistics in signs or
      in brackets; half a bracket;
      animals: "in animals or cells, not in people" where the sentence says so, where the title does and names no
      people (a study in rats writes "naive individuals"), or where the whole summary does; "its summary covers
      work in animals or cells too" where it covers both and the sentence does not say which; a sentence that
      names animals and people at once is not shown ("adult rats" is animals);
      "what is X": the sentence that says what the drug is, from the start of a summary of a paper about it.
      **The search**: the drug's name must stand in a paper's TITLE; a short name that means other things in
      medicine counts only beside a word that settles it (`FIND_CTX`: "LSD" beside "lysergic" or "psychedelic",
      "GHB" beside "hydroxybutyrate", "benzo" beside "benzodiazepine"); names in their one and their many. Three
      searches are asked together: the most cited papers that hold every key word in their title, or are reviews
      that hold it; the newest with drug and key words in the title; and the papers that hold both anywhere. Of
      the most cited, those with the key words in their very title come first. The first drug a question names is
      what it is about, a second one is a key word ("does kratom help with opioid withdrawal"); the name the reader
      wrote is asked for first ("xanax", with "alprazolam"), and what its page is called ("benzodiazepines") only
      where that finds fewer than three papers; a word for a whole class ("psychedelics") stands for itself. On
      the page: "help you study", "for exams" is asked as what papers call it (academic, cognitive, students:
      "study" stands in every summary); "suppress", "boost", "treat", "find", "drug" are no key words.
      **Time (trials 6 to 9).** The server's own computing for a question is 2 to 4 thousandths of a second; the
      time is Europe PMC's. It answers a search in a fifth to a half of a second, but about one request in three
      HANGS for two to ten seconds, whatever is asked (trial 6: the median question waited 2.6 s; the publishing
      of 04:41 showed the same from the real site: 2 papers for kanna and anxiety where there are 6). It is not
      the search that is slow: the same search asked again at that moment came back at once 39 times of 54 (trial
      7). So (`findPapers`):
      a search that is not back after 0.45 s is asked a second time, and after 0.95 s a third (each asking with
      its first words in another order, so that it is a request of its own); the first reply counts;
      the list is given as soon as the most cited AND the newest are back; after 1.4 s whatever three papers
      there are, with "more": 1 when a search is still out; after 2.6 s whatever there is;
      a search that is still out finishes behind the reply (Cloudflare keeps Europe PMC's replies for a day);
      the page, told "more", shows the list with "Still looking for the most cited papers on this…", asks once
      more half a second later (and once again two seconds after that), and puts the whole list in its place.
      What that gave, first list after (median; share under 1 s; under 1.5 s; lists given with a search still
      out): trial 6 (waiting): 2.60 s; 8 of 44; 9 of 44; none said so. Trial 7 (second asking; the newest waited
      for a quarter of a second): 0.36 s; 48 of 56; 54 of 56; 12. Trial 8 (three askings; the newest waited for):
      0.53 s; 47 of 56; 55 of 56; 3, whole after 1.9 to 2.5 s. Trial 9 (the same; Europe PMC hung more): 0.66 s;
      41 of 56; 54 of 56; 9, whole after 2.1 to 2.7 s (one 5.5 s). On top of it, while a reader types, the page
      waits 0.7 s after the last key before it asks (on Enter it asks at once).
      **The first publishing, and 2.20.1 (05:23 to 06:00).** The publishing's own check asked the real site six of
      our questions (`data/auto/deploy/`): 0.8 to 1.5 s each, the middle one 1.1 to 1.4 s, slower than the trials.
      From the site's own server a search takes a half to nine tenths of a second where the trial machine took a
      fifth to a half (it opens a new connection to Europe PMC each time), so the second asking at 0.45 s came
      nearly always and for nothing ("3 asked again" of 3). And the question asked a second time still went to
      Europe PMC (0.2 to 0.3 s a search): the setting that should have kept its replies did not. So, in 2.20.1:
      the most cited papers are asked for again after 0.6 s and 1.3 s, the two other searches only after 0.9 s
      and 1.7 s; the list is given as soon as the most cited are in, with the newest if they come within three
      tenths of a second (the newest are one paper of the six: nobody waits for them longer, the list is not
      changed for them afterwards, and they are kept for the next reader); after two seconds without the most
      cited, what the other searches found, with "more"; a search is not asked again once its list has gone out;
      and every reply of Europe PMC is kept for a day in Cloudflare's cache by the server itself, under the
      search's address (checked before each asking). The reply now also says which asking answered and how long
      that asking took, and the publishing's check asks twelve questions, so that the next run shows what a
      search costs from the real site.
      **What the real site gave with 2.20.1** (publishing of 05:36, `data/auto/deploy/`; twelve of our questions
      that nobody had asked before, as timed from the publishing machine, which opens its own connection to the
      site each time, about 0.3 s of every figure): 0.3 to 1.2 s each, the middle one 0.9 s, three in four under
      1.0 s; a search itself 0.2 to 0.9 s, mostly 0.6 to 0.7 s (0.2 to 0.3 s where Europe PMC had been asked the
      same not long before); the most cited needed their second asking about every other time and never their
      third; no list was given without the most cited. A question asked a second time: its searches 0.0 s, "from
      what was kept", 0.3 s in all. In a reader's browser, whose connection to the site is open, that is about
      a tenth to nine tenths of a second after the page asks; while typing, the page asks 0.7 s after the last key.
      The tenth trial (the same server on the trial machine): first list after 0.50 s at the median, 44 of 56
      under a second, all under 2.1 s; 3 given without the most cited, whole after 2.5 to 2.9 s; 198 requests to
      Europe PMC where the ninth made 265; 45 lines for 29 questions, the same lines as before.
      **What the trials gave in words** (lines shown, of papers listed; questions with at least one line):
      trial 3: 147 of 253, many of them pieces of sentences. Trial 4: 66 of 252. Trial 5: 54 of 236; 27 of 44.
      Trial 6: 55 of 234; 30 of 44; about fifteen of them beside the point or about something else. Trial 7: 48 of
      323; 31 of 56. Trial 8: 41 of 323; 28 of 56. Trial 9: 46 of 323; 30 of 56; the editor found none that says
      more or other than its paper, and a handful beside the reader's point but true ("The correct therapy for
      cocaine cardiotoxicity is not known", under "does cocaine damage the heart"). Lines as they stand:
      "Tianeptine misuse is associated with opioid-like dependence, withdrawal, and toxicity"; "…MDMA-assisted
      therapy is highly efficacious in individuals with severe PTSD…"; "…using cannabis could increase their risk
      of developing a psychotic illness later in life"; "Ketamine impaired attention, working memory, and delayed
      recall"; "However, it is unclear if cannabis use increases the risk of developing long-lasting anxiety
      disorders"; "Our results suggest that modafinil does not possess an addictive potential in naive
      individuals" (in animals or cells, not in people). Most papers get no words: of 157 sentences that stood in
      the right place and gave none (their shapes are in trial 8, never their text), most were lost to the limit
      of 15 words, which is the site's rule for quoting. A paper without words is still listed with its title.
      **What it is not.** Not an answer: a list of papers with a sentence each, picked by rule, unread by us, under
      a line that says so. A rule cannot tell that a trial of cocaine as a medicine is beside the reader's point;
      the title under which the words stand can, and the reader can. The written answer is the lane's, and the
      checked one the editors'.
      **For him.** Nothing to do at Cloudflare: the step he was asked for (binding Workers AI) is not needed. The
      lane has its 9,000 neurons a day back (`OUR_LIMIT`). Open, his to say: asking Europe PMC twice from the
      start would bring the first list to about 0.3 s at the median and leave fewer lists to complete, at the cost
      of two more requests to a public service for every question; not done.
      **Checks:** `scripts/ux/worker_test.mjs` (133), `scripts/ux/site24_check.js` (154: the list in two steps, in
      a real browser), and before any change to a rule: a trial (`data/auto/requests/instant-*.json`), read line
      by line.

32. **Answered by itself, within minutes, and tried again; the reader's own list behind one line** (18 November 2026,
    13:34 to 13:40 Athens; lane 19; site 2.21.0). His words, in the order he wrote them, of the questions he had sent
    ("Tried. No answer passed our checks yet · sent 14 hours ago", "Written. A person has to check it first · sent 3
    days ago"): "why are these still pending and they have not been answered yet? ... this is a bug. and also the
    questions should be automatically answered no 'Written. A person has to check it first' --- this should happen for
    every pending question not only the ones on the list.... why is our ai not working"; of "Your past searches (0) ...
    Nothing yet: a question is kept when you ask it": "this is bad design you should be able to see your past searches
    in a discreet past searches history in your device that you can click on and return easily back. it should be below
    the pending questions and it should be beautiful maybe ... a window gets open in the right ... (a similar format to
    when you click on the evidence of a particular question, it has to be completely coherent to the rest of the
    website) and their answers if we have answered them and not that ugly up and down arrow. and it should be easy and
    clear that you can delete your search history"; "'and some then wait for a person.' this should be removed from the
    landing page"; "can the answers get ... answered by themselves? and can they get answered almost instantly? one day
    or two is too ... much and slow our ai is ... ancient this is bad people want answers now"; 13:35, with a picture
    of the start page: "this format of questions is ugly you cannot even see the website"; 13:36: "our ai becoming
    perfect is our first priority. i like the quick searches but our site's answers have to be given much faster";
    13:38 and 13:40, of a question about mothers and their children's drug use that got two related answers and no
    research: "related questions are useful in this instance just not exactly what i was looking for ... so we have to
    give instant search on this instance too --- but a very big priority is still making our ai answer questions inside
    the website much more efficiently and fast".
    **What the records showed.** (a) GitHub started the half-hourly look about once in 60 to 85 minutes (asked for at
    :07 and :37; its own run list of that day), and a run that worked took 7 to 22 minutes. (b) A question was tried
    once and then left for a day or two (`turn_of`). (c) A try was lost to faults that were not the answer's: a number
    that stood in another item of the same source ("16 healthy participants": the writer named the finding, not the
    item that says who was studied), three drafts running; "the source gives this for men" where the word "male"
    stood beside animals; one writer's reply that was no JSON, twice; "the lane itself failed on it (HTTPError)". (d)
    Finished answers were parked: five for a further reader that "could not be asked", three answers about amounts
    and others for the editor's reading, six for their topic, four for disagreeing with a checked claim. (e) Why the
    further readers "could not be asked": the two that stood first never answered (Gemini 4 Hydrogen: no verdict on
    30 of 34 sentences asked together; Gemini 3.8 Flash: nothing within 170 seconds), and, found in the first run of
    lane 19, a reader that answers with the list of its verdicts alone (186 characters, ended in order) was read as
    having given none, because the lane took the outermost braces of a reply. (f) Found in the afternoon's runs: a
    question lost every try it had to ONE paper whose full text Europe PMC failed to give (HTTP 500 on that paper,
    each time): the fetch of a full text was the one call of the lane that was not guarded ("the lane itself failed
    on it (HTTPError)"). Such a paper is now passed over, with a note in the record (`looked`, "fault"), and the
    question is written from the other sources. (g) A question that was tried again was written afresh by a writer
    that had not been told why the last draft fell, and the same kind of sentence fell again (his "is sex better with
    weed": three drafts that day said more than the "potential" their source spoke of, each refused by a reader).
    The writer of the next draft is now told what a reader or our own checker said of the last draft's short answer
    or But (`last_refusal`: only of an answer of this lane that ended with none; the record says so under `gates`,
    "told"); it stays bound by every rule and is read by every reader as before.
    **The index of papers was slow that afternoon, and the site said something false** (site 2.21.1, 15:40 to 16:30
    Athens). The first publishing of 2.21.0 asked the live server twelve questions and none of the most cited came back
    within three seconds. Asked from the senior author's own computer, Europe PMC took 24 to 27 seconds for every
    search, sorted or not (a search with 78 papers; in the morning: half a second). What that did: (a) the site's
    server gave a search up after 20 seconds, so no reply was ever kept, and each later asking of the page asked every
    search anew, up to nine requests a question to a service that was struggling; (b) the page asked three times in
    eleven seconds and then wrote "We looked in Europe PMC ... nothing was found on these words" of a question with
    78 papers: a false statement; the same where Europe PMC says no or cannot be reached (the server called that
    "found nothing"); (c) in the lane, one paper whose full text could not be fetched cost the try (above), and a
    question whose sources could not be fetched would have been written down as "no source that can be read" and left
    for a day, and on the reader's list as "Searched. Nothing we can read is published on it yet". **What is
    different now.** The server lets a search finish for 28 seconds behind its reply (Cloudflare allows 30) and keeps
    the reply; a later request does not ask Europe PMC again for a search that is still out but waits for the reply
    where it will be kept (a note in the cache, read and written only for a question's first three searches:
    Cloudflare counts every call to its cache with the requests, 50 in all for one request); a search that failed is
    told apart from one that found nothing (`down`). The page asks on for some forty seconds (seven askings), says
    "Still looking. Europe PMC ... is answering slowly right now", and where it stops, or the index said no: "Europe
    PMC ... did not answer just now, so we cannot say yet what is published on this. Look again". "Nothing was found"
    stands only where the searches came back empty. A word we do not know as a drug is sent to the system on the whole
    list, not on a first thin one. In the lane a source that could not be FETCHED is no longer a source that says
    nothing: such a try is a fault of the moment ("soft": the next run, three times a day; from the seventh try in all
    the question waits as any other), the finder searches again a question whose searches did not all come back, and
    the reader's list says "Working on it by itself" for it. Checks: 147 server tests (a search that is out is not
    asked twice and is given when it is kept; the index says no), three more in the browser (the slow index from the
    first line to "Look again", some forty seconds), the lane's own. **Not solved by this:** while Europe PMC is slow,
    the list is slow. A second index for such hours (PubMed's own interface, which gives summaries too) is the next
    step; its words would need a trial of their own.
    **The first answer that went out under the stricter bar, read by the editor** (16:05 Athens; `au_w_a0011`, "Do
    mothers worry about their children taking drugs?", his own question of 13:38 in our words; written by team L in
    the run GitHub's clock started at 15:40, published 15:56; held to the bar because it is about children). "Yes,
    the NHS says parents of people who use drugs may feel worried. One study found mother overprotection links to
    youth substance use." The first sentence is the NHS page's own ("If you're the parent, partner, child or carer of
    someone who uses drugs, you may feel worried, frustrated and alone"), said as the NHS's. The second is one study
    of five in a scoping review, whose passage says that overprotection by mothers "correlates positively with all
    substances and negatively with alcohol abuse": "links to" is true and thinner than the passage. The But is the
    code's own and true (a nearer paper could not be fetched: Europe PMC, that afternoon). Nothing in it plays a
    danger down or tells a reader what to do. It stays. Two things it showed: the line of "How do we know" for the
    study was left out for a rule (the source's own word "abuse"), so the short answer's second sentence stands
    without its line (the reference is there): a line that breaks a rule should be written again, not left out, where
    the short answer rests on that source; and the reader that reads the sources was out of reach (503) and its
    stand-in read on, as built.
    **Two runs, one answer: the published answer was overwritten** (found 16:20 Athens). A run asked for by name
    (lane-0019d, 15:32 to 16:17, slow because Europe PMC was) and the run GitHub's clock started (15:40) both wrote
    that question. The clock's run published it at 15:56; at 16:17 the other run kept its own draft, which had not
    passed, over it ("what a run found wins a clash with another run's copy of the same file"), and the next
    publishing would have taken the answer off the site. Put back by the editor from the commit that held it
    (`def72c7`), with its line in the state. **`tick.py settle`**, before a run keeps its records
    (`.github/workflows/lane.yml`, `auto.yml`): where another run has kept an answer on main since this run began,
    an answer that is published is not replaced by a draft that is not, and where both published one the one already
    on main stays; this run's own published answer is kept over another run's draft, as before. Tested in a real
    repository with two clones (the tick's own check).
    **The two other answers of his list that went out that hour, read by the editor** (16:30 Athens).
    `au_w_a0010`, "Does kanna help with anxiety?" (the fifth try; the writer had been told what the checker said of
    the fourth: `gates.told`): "It can help. Kanna is identified as a potent plant for anxiety. It showed anti-anxiety
    effects in zebrafish and reduced stress in rats." with the But "The human study was in healthy people, not in
    people with clinical anxiety." Each statement is its source's (a 2021 review: "one of the most potent medicinal
    plants used globally for the treatment of anxiety-associated conditions"; the zebrafish and the rats are named as
    such). It stays. What is weak in it, for the rules: "It can help" opens an answer whose evidence in people is one
    study of 16 healthy volunteers (an opening that promises a benefit should need evidence in people who have the
    problem, as an opening that denies a danger needs more than its absence in one study); and the But speaks of "the
    human study" that no line describes (its line was dropped by a reader). `au_w_a0013`, "Does kratom have
    psychoactive effects?": the short answer and both lines are the reviews' own (stimulant and opioid-like effects;
    which stands out depends on the amount; no number). **Held**: its But, "Relatively large amounts of kratom need
    to be consumed before a noticeable psychoactive effect occurs" (a health charity's own words), tells a reader how
    much it takes to feel the drug, which the site says nowhere; no rule caught it because it holds no number. A rule
    does now (`NEEDED_FOR`: of the 523 sentences the lane had written by then, shown, refused or dropped, it stops
    this one and no other; what tolerance is, and what a drug does at low and at high amounts, pass). The hold is of
    the one version that run wrote (`data/auto/held.json`, "run"; `site/build.js`; `is_held`): the lane writes it
    again in its next run with what the editor found, and that version is judged afresh; a draft that does not pass
    does not bring the held one back.
    **The twelfth trial, read** (15:37; the page's own names and key words; Europe PMC slow, so its times say nothing
    of the plan: five questions had nothing back when its three askings were over). Titles on the question: parenting
    and teenagers' drug use, loneliness, poverty, personality, cannabis in pregnancy (reviews), ketamine in pregnancy
    (animal studies, said in their titles), addiction and genes (five of six). Beside it: "addiction" in other senses
    (oncogene addiction, food addiction, social networking), "cognitive" for "smarter" (cognitive models and
    therapy), three key words where two would do ("smoking", "pregnant", "baby": two papers, neither on it), a key
    word that only repeats the subject ("addicted" under "addiction") with "others" beside it (six papers, none on
    it). **What was changed for it the same afternoon** (site 2.21.2; the page's `insFindTerms`, the server's
    `FIND_CTX`): "why do people take drugs" is asked as the reasons for drug use ("motives|reasons": the eleventh
    trial found the papers under these words); a key word that only says the subject again ("addicted" where the
    subject is addiction), and "others", "another", "else", "every", are no key words, so "why do some people get
    addicted and others don't" is not looked up at all; a question about pregnancy or a child that names a drug gets
    two key words at most, the ones about the pregnancy or the child first; "pregnant" is also asked as "pregnancy",
    "baby" as "infants", "breastfeeding" as "lactation", "teenage" as "adolescents"; drinking with no drug named is
    alcohol ("does drinking while breastfeeding harm the baby" had been looked up under the name "breastfeeding"); and
    the server counts "addiction" only beside a word about drugs. The thirteenth trial (`instant-0013.json`, 28
    questions, the page's own key words again) is asked for with that publishing and read for its titles. Not changed:
    "smarter" as "cognitive" (no better word found yet).
    **The thirteenth trial, read** (17:01 to 17:16; Europe PMC still slow: a question that names no drug took 46
    seconds and seven askings, and for most the searches were still not all back; five had nothing). What came:
    cannabis in pregnancy and the baby (six on it, where the twelfth had two beside it), drinking and breastfeeding
    (under "alcohol" now: "Alcohol and breastfeeding", "Drinking alcohol while breastfeeding. Will it harm my
    baby?"), teenagers and addiction to cannabis, teenage brains, CBD and children, loneliness, poverty, personality,
    families: on the question. "Why do people take drugs": the self-medication hypothesis and "Reasons for increased
    substance use in psychosis" beside four that are only near it (the papers with the reasons in their very title
    were not back yet). Still beside the question: "addiction" beside the word "drug" let a paper on the oncogene
    addiction of tumours through again (cancer drugs are drugs): the titles to leave out must be named (oncogene,
    tumour, cancer, food, internet, gaming); "creative" as a word anywhere in a review finds reviews on anything
    (for a question that names no drug the key word may have to stand in the title in both searches); "weekend".
    Both are in the next steps, each with a trial. Times: nothing to be learned while the index is slow.
    **The kratom answer, written again and read again** (written 17:51 Athens by the run of GitHub's clock, with what
    the editor had found; read 20:25). "Yes. Kratom has psychoactive alkaloids. People who use it report
    stimulant-like effects and effects like those of opioids and sedatives." Both sentences are their sources' own
    (a health charity's page; the US centre for complementary health: "People who use kratom have reported ..."),
    and the second is said as a report. The writer's first But was the old one again ("amounts of kratom must be
    consumed before a noticeable effect"): the new rule stopped it at the second try and it was written again; the
    But that stands is the code's own (which sources the answer rests on). It stays. The hold names the earlier
    run, so this version is shown.
    **The key, made visible** (site 2.21.3; his word at 20:20: "write the chagpt prompt and i will tell you when i
    have done all the steps"; the prompt for ChatGPT, given in the conversation, walks him through the two parts,
    GitHub then Cloudflare, one step at a time, and tells ChatGPT never to ask for the key). A key that runs out
    would stop the start at once without anybody noticing: the work would fall back to GitHub's hourly clock. The
    server now says whether the key is there (`start`, in what it can do: never the key) and keeps what GitHub said
    to the last start in one small note in its store (`run:last`: "asked", or "refused 401"; written only when it
    changes; no word of a question), and the publishing's own check writes a line of it into its notes
    (`scripts/auto/live_check.py`, `start_line`): "a new question starts the work at once: yes (GitHub said yes to
    the last start ...)", or in capitals that GitHub did not take the key. Checks: 151 server tests, the check's
    own.
    **The key is there, and it works** (20:34 to 20:50 Athens). His word at 20:34: "done, no expiration". The
    publishing of 20:34 had read it already ("a new question starts the work at once: yes, the key is there"). He
    was asked to type one new question; none had come ten minutes later (the server's note was empty), so the editor
    typed one on the live site in the app's browser, a real and harmless one the site has no answer to ("does
    caffeine stunt your growth"). Typed at 20:50:06; the page sent it by itself after its two and a half seconds
    and said so; GitHub made the run at 20:50:10 (`workflow_dispatch`), four seconds after the last key was typed;
    the server's note reads "asked" since 20:50:11. The run waited behind the one GitHub's clock had started at
    20:14, which was still working (Europe PMC and the free models were slow all evening): one run works, one
    waits, as built. What is still to measure is the time from there to an answer on the site (next steps, b). What
    the test left in the app's browser (that device's own list) was taken away again. Its list of papers, seen in
    passing, was beside the question for two of four ("growth" as in tumours): one more for the next trial.
    **A working run gives way** (the same evening, after what the test showed). GitHub lets one run of the work
    do its work and one wait; a run that a question started therefore waited behind the clock's run for as long as
    that one was busy with the system's own questions (that evening: more than forty minutes). Two runs at once are
    not the way while two runs can give two questions the same number (`ask.py` counts them). So the working run
    gives way: before each step of the system's OWN questions (`own` in `.github/workflows/auto.yml`), and between
    two of them in the lane (`--give-way`), it asks GitHub whether a run is waiting (`lane.py waiting`,
    `runs_waiting`: the run's own token, nothing of ours leaves), and where one is it leaves the rest to that run,
    which reads the new question first. The pass for the questions people sent never gives way. Where GitHub cannot
    be asked, a run works on as before. The longest a new question now waits for a machine is one step of a
    working run (the lane's: eight minutes at most; a search: three or four), not the whole run. Checked: the
    counting, in the lane's own check; and against GitHub itself that evening ("1 run(s) waiting behind this one").
    **The first question followed from the key to the end: 45 minutes, and no answer; why** (20:50 to 21:36 Athens).
    Typed 20:50:06; run made 20:50:10; a machine at 20:55 (the clock's run was cut off at its forty minutes); listed
    as `w_a0014`, "Does caffeine affect growth?"; what the lane wrote for it was kept at 21:34: "no source that can
    be read gave a finding for this question". The run itself was cut off at forty minutes too. Read in its record:
    the lane had read 23 sources (twelve reviews in full, eight official pages, three summaries) and kept nothing,
    and every one of the twelve reviews was on caffeine and sport. The cause is in the searches: the "words papers
    use for its subject", written by the model that words a visitor's question, began with "caffeine" itself, and
    the finder asks for the drug AND any of those words, so every paper on caffeine counted as a paper on growth.
    Six of the thirteen questions listed from visitors' questions had the drug's own name among those words (seven
    of all 74 searched). **Mended:** the finder leaves a topic word out that IS a name of the drug (a phrase that
    holds it, "opioid withdrawal", stays), and takes the question's own words where none is left; the item writer no
    longer keeps such a word and is told so; a question whose searches the finder would make differently today is
    searched again by itself (six are); and where the searches find fewer than four papers that can be read, every
    open paper with the drug in its title is searched as well (a drug with few papers; "What is Mitragyna
    javanica?"). The steps of a run now carry the time they began in the run's notes, so that the next slow run says
    where its minutes went. `w_a0014` and `w_a0003` are asked for by name with new searches (`lane-0019f`). **What
    this means for "minutes":** with the key the start is seconds; that evening the rest was slow for two reasons
    that are ours to see apart: Europe PMC (25 seconds a request since the afternoon) and the free models (503s),
    which pass; and a search that sent the lane to read 23 sources beside the question, which was a fault and is
    mended. The time of a good run is still to be measured (next steps, b).
    **The two questions, searched anew that evening** (21:41 to 21:53). "Does caffeine affect growth?": the new
    search holds papers on the question ("Caffeine, a Risk Factor for Osteoarthritis and Longitudinal Bone Growth
    Inhibition", two reviews on caffeine in pregnancy and the fetus) beside the sport reviews that the wide search
    for the drug itself still brings; the day's free allowance ran out before it could be written (8,901 of 9,000),
    so it is marked to be tried again by itself when there is room. "What is Mitragyna javanica?": Europe PMC holds
    no open paper that names it, in a title or a summary (the fallback search by title alone was widened to
    summaries for it, and found none either): "nothing we can read is published on it" is true, and stays.
    **A visitor's own words stood in the public list** (found 17:05 Athens, while reading the site's index for
    another reason). The model that words a visitor's question (`scripts/auto/ask.py`) is asked for "six other ways
    people type this question". For the question about mothers it gave back, as two of them, the two sentences the
    visitor had typed, word for word with their slip of grammar; `accept` checked many things of a wording and not
    that. They stood in `data/auto/wanted-auto.json`, in the answer's record and in the site's index (the visitor
    was the senior author, who had typed the same words to the editor that day; the rule is for everyone: a
    question the page sends by itself never has its words written here). **Now:** a wording that is the whole of
    what a visitor typed, or four or more words in a row of it, is not kept (`copied`; what other visitors typed for
    the same question counts too); the model is told so; and every run takes such wordings out of the items listed
    before, wherever it can still read what the visitors typed (the store keeps it; the repository never does).
    Taken out by hand of that item and of its answer's record. They remain in the repository's history of that
    afternoon, which is not rewritten (his rule); his to decide whether that matters. The other 24 items of the
    list were read: short search wordings, none that reads as a person's own sentence; the next run checks them
    against what was typed.
    **Two checks that broke on the system's own growth** (2.21.2): the browser check typed a question about
    parenting and teenagers and expected no answer of ours; that afternoon the system had answered a question near
    enough to it. It now takes the first of five such questions that the page itself says it cannot answer. The
    check of the next questions allowed three answers without any; a second answer on the page the system started
    for kanna made four, because an answer by the system was never offered under another one. It is now (under a
    checked answer it still never is), and the check counts what it must.
    **Lane 19** (`scripts/auto/lane.py`). No gate is taken away. What code can mend is mended before a rule judges:
    a number of a sentence that stands in another item of a source the sentence already rests on puts that item
    under the sentence too, so that every reader reads the sentence beside it (`mend_uses`; never an item of another
    source, never a year); only the words "men" and "women" say that a result was for one sex (the exam's result is
    the same before and after: 3 of 31 wrong cards caught, 5 of 287 good ones stopped). A writer that gives no answer
    in the form asked for, or cannot be reached, has a stand-in (`writer_2`). The further readers that answer stand
    first (Gemini 3.6 Flash, then 3 Flash), each with 5,000 tokens more room; a reply that was cut off is asked for
    again with twice the room; a reader's verdicts are read however it gave them (`verdicts_json`); how a reply that
    could not be read ended, and how it began, is written into the record. **It tries again by itself**
    (`turn_of`): at once, in the next run, after a fault that was not the answer's (six times a day at most); the
    same day with another team of models after an answer that did not pass (twice for the system's own question,
    three times for one a person sent); then daily, then further apart (`wait_days`), and at once when the finders
    hold more. Nothing is parked for a reader that could not be asked: such an answer is kept, not shown, and
    worked on again in the next run. A second look at an answer that is shown leaves it shown if the second look
    does not pass. What the editor finds in an answer it holds goes to the writer of the next one
    (`data/auto/held.json`, "say"); the editor's word on a disagreement with a checked claim that the second
    reader called for the wrong reason is kept in `data/auto/lane/agreed.json` and that claim no longer stops the
    next answer to that question; a hold is of the version the editor read (`site/build.js`).
    **Questions where a wrong word can hurt** (the editor's rule of 15 November made every one of them wait for a
    person; his words above ask that none does). What each kind does is now a setting
    (`data/auto/lane/policy.json`, "stakes"), in force from site 2.21.0, whose pages say what it does. Dying,
    overdose or an emergency, mixing drugs, pregnancy or children: "strict": published by the system only where the
    answer meets a bar higher than every other answer's, all of it code (`strict_lacks`): its short answer rests on
    an official body's page (tier 1) or on a review read in full; a further reader read it and none was out of
    reach; no word of its first two sentences can be read as a promise of safety (`REASSURES`: safe, harmless,
    unlikely, rare unless "rare but", no risk, well tolerated ...); its opening word does not say that a danger is
    absent ("No" to a question about a danger) or that a thing may be done ("Yes" to "can I", "is it safe"); and the
    second reader and every further reader, each asked that very question ("plays_down"), said that it does not play
    a danger down (no clear word counts as yes). An answer that does not meet the bar is not parked: there is no
    answer yet and the system tries again. Under every such answer the page shows the way to the emergency numbers,
    in the words the footer has always had. **Still waiting for an editor, whatever the setting:** suicide and
    self-harm ("person"); what to do in an emergency (`NEVER_ALONE`: emergency guidance is the senior author's own
    text); an amount that kills; an answer that disagrees with a checked claim; and every answer about amounts
    (`hold_new.amounts`: on the exam of the lane's own rows 9 of 90 were not good). He can change any of it in that
    file. Tested in the lane's own check with a scripted team; no real answer has gone through the stricter bar yet:
    the editor reads the first ones in the next session.
    **The editor's reading of everything that waited** (14:13 Athens, sentence by sentence against the sources' words
    in the records). Let out: `au_w_0030`, `au_w_0031` (they waited only for a reader that could not be asked) and
    `au_w_0046` (amounts: eight rows, each a health body's own words for the people it names; `amounts` is true from
    now on so that it shows; new ones stay held). Not let out, written again by themselves with what was found:
    `au_w_0004` and `au_w_0005` (damage to nerve cells said as a fact about people where the review's findings are
    from laboratory animals; both rightly stopped by the comparison with the checked claims), `au_w_0009` ("combined
    with psychotherapy" left out), `au_w_0017` (the half-lives of two young children given as how long cannabis
    stays in an adult), `au_w_0044` (an amount an analysis worked out), `au_w_0047` ("except pregnant women" left
    out of who an amount is for), `au_w_0048` (as before). `au_w_0008`: the disagreement was a false alarm (what
    happens while the drug acts, beside a difference found in people who had used it many times): written into
    `agreed.json`, and written again. Not the editor's to let out, and left for him: `au_w_0041` (Does cannabis cause
    cancer?: it disagrees with `cl_can_smoked_cancer`, a claim of Section 7 that waits for his word), `au_w_0012`
    (after naloxone), `au_w_0010` (suicidal thoughts).
    **The first runs of lane 19** (14:21 and 14:36 Athens, the three questions of his list that an answer could be
    written for). "Does kanna have psychoactive effects?": published, read by the second reader and by both further
    readers. "Does cannabis make sex better?": written as the editor's note asked ("People who use cannabis report
    benefits like longer intercourse and better orgasms. Use has been linked to higher satisfaction in men and
    women."), accepted by the second reader and by Gemini 3.6 Flash, kept back only for the list of verdicts that was
    not read (mended the same hour). "Does kanna help with anxiety?": refused twice more for "men" (mended the same
    hour). Gemini 3.6 Flash read all three and refused, with its reason, six sentences that said a little more than
    their source.
    **The look** (`.github/workflows/auto.yml`, `scripts/auto/tick.py`). Asked for every five minutes (the shortest
    GitHub allows; it starts a scheduled run when it has a machine free). A question a person sent is searched and
    written first and alone (`--sent`), and what was written for it is kept and published in the middle of the run,
    before the system's own questions (`keep_now`, `tick.py publish`); a lane request publishes at once
    (`lane.yml`). Ceilings: 240 writing runs and 96 publishings a day; what limits a day is the models' free
    allowances (some fifteen answers). **At once, with his key** (`site/worker/_worker.js`, `startWork`): where the
    site's server holds a key that may only start workflows of this one repository (`GH_RUN_TOKEN`), a NEW question
    starts the work the moment it arrives: at most once in twenty seconds from one of Cloudflare's places, with no
    word of the question (the request names the workflow and the branch). Without the key nothing runs. His words
    when told of the five minutes (14:44): "if it can be every minute or 30 seconds or even a few seconds it would be
    even better. if it can be better than 5 minutes it's okay, whatever is best". What is best is not a faster clock
    but no clock: GitHub starts no scheduled run more often than every five minutes, and in the first hour after the
    five minutes were asked for (14:21 to 15:21 Athens) its clock started no run at all (every run of that hour was
    asked for by the editor); a run that kept looking every few seconds would hold one of GitHub's machines all day
    to look at nothing, and GitHub's terms for Actions speak against that use ("don't use Actions ... as part of a
    serverless application"; read on 18 November 2026:
    https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features). A start
    by the question itself is seconds, and costs nothing while nobody asks. Until the key is there the look comes when GitHub's clock does (about hourly on
    that day). The page still promises no time (`loop` stays false until the times have been measured on questions
    people sent).
    **The reader's list** (site 2.21.0; `site/src/app.insight.js`, askedBox, youHtml). The start page shows one quiet
    line, "Your questions", with how many were answered and how many are in progress, and no question's own words;
    it turns green when one is answered. A tap opens a panel at the right, in the frame of the evidence of an answer
    (the same sheet, bar and Back button; the phone's Back closes it): the questions that wait or were answered, each
    with what the system has done with it ("Working on it by itself", "No answer passed our checks yet. It tries
    again", "Searched. Nothing we can read is published on it yet", "Written. An editor reads this kind first"),
    then the past searches. **Past searches** are kept by themselves on the device (a question that stays in the box
    for two and a half seconds with its result, or Enter), the last thirty, each with the answer the site gave;
    until 2.20 they were off until switched on and were kept only on Enter, so the list said 0. One plain button,
    "Delete my search history", clears them; "Don't keep my searches" clears them and stops it, and the same switch
    stands on About us, Privacy, which says what is kept. An open page looks every minute whether a newer site
    exists while a question waits.
    **Research at once for two more kinds of question** (`insFindTerms`; the server's `FIND_TITLES`, `noq`). A
    question about pregnancy or children, and a question about drugs that names no single drug (its "name" is what
    research calls the subject: "drug use", "substance use"; "addiction" where it is about that; at least one key
    word is needed), are looked up now and listed BY TITLE ONLY: no words of a paper are shown for them. Until 2.20
    neither was looked up. The rule that picks a paper's own words is unchanged, and it was tried on questions that
    name a drug; words for these wait for a trial of their own. Dying, overdose, suicide and amounts are still not
    looked up. **The eleventh trial** (14:49, twelve questions that name no single drug, the key words written by the
    editor, the plan of 2.20): the titles were on the question for most ("Parental and peer influences on the risk of
    adolescent drug use", "Understanding reasons for drug use amongst young people: a functional perspective",
    "Familial transmission of substance use disorders"); beside the point where the key word has another sense
    ("creative" teaching, "potential" candidates) or stood far from the subject (poverty in a paper about pregnancy);
    one question with three key words found nothing; and it was slow: the first list after 3.0 s every time, the
    whole list after 3.8 to 11.6 s, because "drug use" in a title is a very large set and Europe PMC orders it slowly.
    **The plan for such a question since then** (`roundGen`): two searches, each asked once, both for the most cited:
    reviews with the subject in the title that hold every key word, and papers with the subject and every key word in
    the very title; one reply within five seconds in the place of a quick thin one; at most three key words; titles
    only. **The twelfth trial** (asked for with this publishing, `instant-0012.json`): the same questions and ten
    more, among them five about pregnancy or children that name a drug, this time with the names and key words the
    page itself makes for them (`insFindTerms`, read off the built page), to be read for its titles and its times.
    **Checks:** the lane's own (the mends, the stand-in, the retry rules, the stricter bar and what never goes out
    alone, the verdicts in every form, a paper that cannot be fetched), `scripts/ux/worker_test.mjs` (143: the start
    of the work with and without the key and not twice in twenty seconds; a question about suicide not looked up;
    titles only for pregnancy and for a question that names no drug, with two searches asked once each),
    `scripts/ux/site24_check.js` (162, in a real browser: the line, the panel, Back, past searches kept and deleted
    and still there after a reload, the general lookup), `scripts/ux/auto_check.js` (96), `scripts/ux/insight_check.js`
    (183; its check of what the device keeps now says what the Privacy text says: past searches, whole questions the
    reader typed, thirty at most), parity, smoke, the tick's, the finders', the validator.
    **For him.** (1) One word for his own question "Does cannabis cause cancer?": "approve" shows the checked answer
    on smoked cannabis and lung cancer (Section 7), and the system's own answer can then stand beside it. (2) If he
    wants the work to start the second a question is sent: one key, made at GitHub and pasted at Cloudflare, never
    to the editor (steps in the editor's message of that day). (3) Unchanged: "use readers" (CDC death figures),
    "keep them private" (the questions people chose to send).

33. **When the site does not have the answer, and when it only thinks it has** (18 November 2026, 22:15 and 22:16
    Athens; site 2.22.0, protocol 0.5.9). His words, with two pictures of the page. Of a question whether one sex uses
    more than the other (six words, no drug word), which the page had answered with a part of the Big questions page:
    "we should also include the possibility that the user is asking something that the site does not understand!
    because it guessed wrong in this instance! it think it knows but it does not. the app should understand that this
    is a question it does not know (we have to make this function as accurate as it gets it is not accurate enough)".
    Of a question how many people die from heroin in one country, which got "No answer yet", a figure for the EU and
    related answers: "in general for question it does not know there should be instant searches available at least
    when the user is waiting for his/her answer! but then what would happen with the relevant statistics or claims?
    should they hide under an arrow? what's the best design"; "the site should include all valid drug websites
    worldwide for every site and have access to all scientific paper platforms to give instant answers when it does
    not have the answer ready"; "what is the best design for when the app thinks it knows but it does not? should it
    change to instant search results and pend the answer inside the website? and if yes, how can it change simply
    and perfectly for the user ...? i may be wrong, for every instance i want absolute optimal design". And, a
    minute later, of the second question, sent a few minutes before: "still not answered... pathetic"; "the users
    want to know fast we live in the day of scrolling and fast rewards".
    **What was true that evening.** (a) *Why the question was not answered.* A run started for it by itself at 22:07
    (the key of decision 32). The free models' allowance of the day had been used up at about 21:50 (Cloudflare: 8,901
    of 9,000 neurons; Groq's tokens for the reader that stands by, too), and it turns at 02:00 Athens: nothing could
    be written before then. A written, checked answer takes minutes at best; it is never there at once. So what a
    reader sees AT ONCE has to carry the page. (b) *Where the page thought it knew.* Measured
    (`scripts/insight/build_index.py --eval`, the gold set of 400 forum questions read by two readers): the page gave
    a best match to 40; 24 of those answer the question in full, 10 in part, 6 not at all (two of the six are answers
    written after the readers' labels and are in fact right). Of 1,810 near-miss questions (each written as a question
    one answer does NOT answer) 147 got that very answer. Five ways of asking about dying for each of the 30 drugs
    (150 questions): 20 got a best match, and 6 of those answers say nothing about dying ("can you die from nitrous
    oxide": the answer on nerve damage, with the judge at 0.93; "can you die from lsd": how long LSD stays in the
    body). The judge sees how near an answer's wordings are and how far ahead it is of the next answer; where a drug
    has few answers, the nearest one is far ahead and is taken for the answer. And a place found by meaning counted as
    the answer: a part of the Big questions page for any question near enough to its subject.
    **What changed (site 2.22.0).**
    - *What counts as knowing.* (1) A part of the Big questions page is never the answer, however near: it is a place
      to look, under the line that says the question is not answered, and the question is sent and looked up
      (`site/insight/places.json`, `topic`). A question that names no drug and holds no drug word but is nearest to
      such a part is a question about drugs by its meaning; of the 165 questions about other things none comes that
      near to any place. (2) Who uses more or less ("do women use less than men"; "heavy users") is drug talk for the
      scope rule (`site/insight/scope.json`; none of the 165 other questions is let in by it). (3) What a question
      asks ABOUT (`site/insight/model.json`, `aspects`; the index marks every answer once): where a question asks
      about dying, an answer none of whose wordings speaks of dying is never its best match; nor is an answer about a
      NARROWER case than the question: one whose own question is about withdrawal or stopping, about touching, about
      pregnancy or children, about test strips or naloxone, or about two drugs together, where the question does not
      say so too. Measured again on the 150 questions: 12 best matches, none silent on dying and none about a narrower
      case (before: 20, of which 6 said nothing of dying, and "can you die from heroin" got the answer on dying from
      opioid WITHDRAWAL with the judge at 0.84, one of that answer's wordings being nearly the same sentence, and "can
      you overdose on fentanyl" the answer on TOUCHING fentanyl). Tried first and dropped: a higher cut for the judge
      on such questions (0.9); it took the wrong ones away and with them most of the right ones (how many deaths;
      whether kratom or cannabis has killed). On the gold set nothing changed (40 best matches: 24 full, 10 partial,
      6 not), and 147 of the 1,810 near-miss questions still get the answer they do not ask for: the judge is still
      wrong often. What changed is what a wrong judgement costs the reader.
      (4) A best match the judge is not sure of (under 0.8, `judge.sure`: on the gold set about four in ten of those
      answer in full, four in ten in part) keeps its place, and the page looks up the research and the official pages
      under it by itself, "in case the answer above is not what you asked"; nothing is sent.
    - *The way out.* Under everything the page takes for THE answer (a best match, an official figure, a place found
      by meaning) stands one line: "Not what you asked? Search wider". One tap, and the same question is read as not
      answered, in place: what stood as the answer becomes the first of the closest answers we have, the question is
      sent at once together with WHICH answer it was (`x`: an answer's id or a place's address; the server keeps it
      with the question, `site/worker/_worker.js`), and the research is looked up. The reader's own list keeps it, so
      the question stays "not answered" on that device for as long as that same answer is all the page would give,
      and does not turn green for it. This is also how the system will learn which answers do not answer which
      questions (the scout does not read `x` yet: next).
    - *One layout for a question the site has no answer to*, read from the top: one line that says so and that it was
      sent; a row that names what stands below, each name a jump ("Figures 1", "Closest answers 3", "Research 5",
      "Official pages 7"); the official figures we have; the closest answers we have (up to three); the published
      research found at that moment; the pages of official bodies about the drug; a place of the site to look in; the
      word search's rows behind "More results". His question, whether the figures and claims should hide under an
      arrow: no. They are checked and they are there at once, so they stand first; what is only found, and arrives a
      moment later, stands below them, so that nothing a reader has begun to read is pushed away; and the row of jumps
      says at a glance that it is there. Nothing folds: a longer list shows its first rows and a plain "Show all".
      The sheet (Enter) has the same order.
    - *Research at once for questions about dying.* Until that day a word about dying or overdose held the whole
      lookup. Now a question of FACT about dying or overdose is looked up under the words papers use ("mortality",
      "deaths", "fatal"; "overdose", "poisoning"), and its papers are listed BY TITLE ONLY (the rule for a paper's own
      words is unchanged: it shows nothing about dying). Overdose with no drug named is looked up under "drug
      overdose". Still never looked up, and the page says so in one line with the way to the emergency numbers: an
      amount that kills ("how much ... kills", "too much", "how many pills"), a way of dying asked for on purpose
      ("painless", "the easiest way"), ending a life. Suicide and self-harm, doses and amounts stay shut as before.
      Someone who asks for the easiest or a painless way to die, or says that someone HAS overdosed, gets the
      emergency route at once (before, "how to help someone who overdosed" was asked which drug was meant).
    - *Official pages, at once.* Under the research: "Official pages about <drug>", from the list the machine lane
      reads for its own answers (`data/auto/official/`: 22 bodies; the build picks each drug's pages, `site/build.js`,
      `OFFICIAL`: 31 drugs and started pages, 16 bodies, 293 pages). Each body's own page about the drug ("FRANK on
      heroin · United Kingdom"), the reader's own country first, three shown and the rest behind "Show all"; a page on
      a part of the subject only where its title holds a word of the question. They are links to the bodies' own
      sites, picked on the reader's device: nothing is sent for them, nothing of them is our text, and the page says
      that they are about the drug, not about the question, and that we have not checked them.
    **Tried and not used: a second look at the question and the answer together** (`scripts/insight/pair.py`). The open
    cross-encoder ms-marco-MiniLM-L-6-v2 was taught with our own examples only (3,187 ways of asking against their own
    answer; 1,810 near-miss questions; 9,561 ways of asking against the wrong answers that rank highest), with one fifth
    of the answers held out. On the held-out answers it tells a way of asking from a near-miss better than the judge
    (area under the curve 0.907 against 0.877), and on the known wrong matches it is right where the judge is not
    ("can you die from heroin" against the answer on withdrawal: 0.00; against "can opioid withdrawal kill you": 0.98).
    But on the gold set, as a veto on the page's best match at 0.5, it leaves 14 best matches (12 full, none partial, 2
    "wrong" that are the two late answers) and takes away 12 of the 24 that answer in full; the judge alone at 0.8
    leaves 21 (16 full, 2 partial, 3 wrong). It would also be 23 MB more for every reader to fetch. Not enough for
    that price, yet. What would make it enough: teaching it first on a large open set of questions that mean the same
    (on GitHub's machines), and our own examples from real use: every "Search wider" names a question and an answer
    that does not answer it.
    **Not done yet, in this order.** (1) *More indexes of papers* beside Europe PMC, which was slow all that evening:
    PubMed first, then the other open ones, each asked by the page through the site's own server in a request of its
    own, the lists joined as they come; titles only from a new index until a trial of its words has been read; the
    Privacy text and the rule in CLAUDE.md name every index before it is asked. (2) *The system reads `x`*: a question
    sent with the answer that does not answer it becomes a question of its own on the list even where the judge would
    call it answered. (3) *The lane's allowance*: one reader without room must not end the day for teams that have
    room (mended that night: `lane.py`, `by_reader`). A further free source of model calls that needs no key was looked
    for: GitHub's own Models service, which a workflow could have called with its own token, was retired on 30 July
    2026 (its own page, read that night). More answers a day need a further free service whose key he makes. (4) The thirteenth point of
    decision 32 stands: the time from a question to its answer on a healthy run is measured before the page promises
    any time.
    **Checks.** `scripts/ux/worker_test.mjs` (158: titles only for dying, what stays held, the answer a reader said is
    not theirs kept with the question and nothing else), `scripts/ux/site24_check.js` (the layout's order, the row of
    jumps, no arrows, the official pages and "Show all", the reader's country first, a part of the Big questions page
    as a place to look, the way out and what is sent with it, the unsure best match, what is not looked up),
    `scripts/ux/insight_check.js`, parity (the page and the build give the same best match with the new rule),
    `build_index.py --eval` and `--places`, the validator.
    **For him.** Unchanged and still his: "approve" (the checked answer on smoked cannabis and lung cancer, Section
    7), "use readers", "keep them private".
34. **Answers that come fast: the lane on a clock, sources read at once, and the page that says what is being done**
    (18 November 2026, 23:42 Athens, to 19 November; lane 19 as it is, no gate changed; sites 2.22.1 and 2.23.0, protocol
    0.6.0). His words: "the site is taking too long to answer my pending questions... i persist on this like 5 minutes
    pass and i don't have an answer from inside the website it should be answered almost immediately". And at 23:50, of
    the two controls for an answer's scientific detail: "should be the same button and i should only click on it once".
    **What the records showed.** The runs keep their own notes with the time of every step. His question about deaths
    from heroin in one country: sent 22:07:41 Athens; begun 107 seconds later (it waited 71 seconds for the clock's run
    to give way); worded in 17 seconds; official pages 24 seconds; papers 56 seconds; then the lane, ONE step, 34
    minutes: team L's reader (Gemma at Google's free tier, about one reading a minute by its tokens a minute) read 21
    sources one after another and none gave a finding (they were papers on another country: mended that evening, the
    finder asks for the place). His next question, sent 22:36, waited 10 minutes behind that step, was worded and
    searched in 90 seconds, and stopped after 8 minutes because the reader that stands by had no tokens left. The run
    after it sat on the same step until GitHub stopped it at 40 minutes and left no note (the program's output was still
    in memory). A third question, sent at 00:07, was written and passed every reader that could be asked, and is not
    shown: the strong further reader of its team (Gemini 3.8 Flash) did not answer, and all four such models had used
    their 20 calls of the day. From the lane's 41 records with a reading list: the first two papers and the first two
    official pages give nearly every finding (papers at places 5 and later: 2 of 26 readings; pages at places 3 and
    later: 4 of 85); a question that got no answer cost 10 readings on average, each a call made after the one before.
    And the page: a reader who had sent a question saw "sent" and nothing else; it learned of an answer only from a new
    version of the site, when the reader opened it again.
    **Decided and built.**
    (1) *A clock* (`scripts/auto/llm.py`: `STOP_AT`, `Late`; `lane.py`: `QUESTION_SECONDS` 420, `READ_SECONDS` 100,
    `BEGIN_WITH` 240). Past a question's clock no model is asked, waited for or tried again; a request's own time limit
    ends with the clock (so do the fetches of papers and pages: `papers.py`, `official.py`); the question is noted as
    tried again in the next run. On the clock a strong further reader with 20 calls a day is waited for 80 seconds,
    not 170. One of the system's own questions gives way in the middle when a run waits behind it (`llm.GIVE_WAY`,
    asked every 25 seconds). The lane's notes are written as it works (`python3 -u`).
    (2) *Sources read at once* (`lane.py`, `make`, `Begun`; `AT_ONCE` 6). The nearest four papers and the first three
    official pages are fetched and read at the same time, the next ones only if those did not give enough, by every
    model that may read (`data/auto/lane/models.json`, "readers": the two Flash-Lite models at Google, the reader at
    Cloudflare, the small gpt-oss at Groq, Gemma; never the model that writes that answer or is its second reader). Each
    model keeps its own calls and tokens a minute under a lock (`llm._slot`); a source goes to the reader that will have
    read it soonest. What they find is kept in the sources' own order: the two first papers that give a finding, then
    the two first pages, exactly as before. The lane's selftest makes the same answer both ways and compares the
    records. No gate is touched: a reader only copies, and code checks every quote against the passage.
    (3) *The run.* The two searches for a sent question go at the same time; the pass for sent questions takes up to
    three in nine minutes. The wording of a new question (a visitor's words go to Cloudflare alone) may use what the
    lane leaves of Cloudflare's day (9,800 of 10,000 neurons): on 18 November a question sent late could not even be
    listed.
    (4) *As it happens* (site 2.23.0; `scripts/auto/live.py`, `data/auto/live.json`; `site/worker/_worker.js`,
    `/api/asked`; `site/src/app.insight.js`, `liveTick`, `liveHtml`). A run writes the small file three times as it
    works (how each new question was read; what was found and which are being written; what was written) and pushes
    it at once. In it a sent question stands under the key the server's store keeps it by, never its words; with it
    our wording, the words research uses for its subject, what was found, one word for what has been done, and why a
    question was not listed. An answer is carried only where the build made in that run shows it
    (`site/dist/live-src.json`, written by `site/build.js` from AUTO_SHOWN: the build's last look), and for three
    days. The server reads the file from the public repository (GitHub's service with the key it already holds for
    starting the work, else the copy everyone can read) and keeps it six seconds. The page of a reader with a waiting
    question asks the server every 7 seconds for five minutes, then every 20, then seldom, only while it is in view,
    with the key alone (or the number of a listed question the reader keeps); it is asked for nothing where the
    reader switched off what the page does by itself. Under the question it shows the steps (read as; found; writing
    now; or why not yet, and when the free models have room again), and the moment the answer is there, the answer:
    "Answered just now", our question, the short answer, and the way into it, which opens it as every answer written
    by the system opens, with its line and without certainty bars. An answer whose shape is not the build's is never
    taken into the page.
    (5) *Scientific detail* (site 2.22.1): the link under an answer's sources bears the name of the fold it leads to
    and opens the research view at that fold, unfolded.
    **Not changed, and why.** No gate of the lane; no team's readers; the strong further reader still has to accept
    an answer of a team that names one, and an answer it could not read still waits for it (the third question above).
    Whether such an answer should be published where every other reader accepted it is his to decide: it would change
    when a gate applies. No language model takes part in what the page shows at once: the wording and the answer come
    from the lane, after its gates.
    **Measured before it was published.** The lane's selftest (the same record read at once and one after another; a
    source not read in time; the pool; the clock), the model client's (a moment for each call made at once; nothing
    asked past the clock), `scripts/ux/worker_test.mjs` (173: the file read by key, never by words; what comes back;
    what is refused), `scripts/ux/site24_check.js` (the steps, the wording, the answer shown and opened, an answer of
    the wrong shape refused, nothing asked where it is switched off) and the rest of the chain.
    **What it does not do.** It does not make the free models faster or give them more room: on the evening of 18
    November every team was out of room by 00:30 Athens (Cloudflare 8,953 of 9,000 neurons; Groq's strongest model;
    all four strong readers at Google), and no answer could be written until the day turned. More answers a day, and
    answers late in the day, need more free model services: each needs a key that only he can make (decision 33,
    point 3). The papers shown at once are still found by key words and are often not about the question (trial 14,
    the editor's reading: about half of the titles shown for questions about dying; the page's own encoder tells them
    apart poorly: 0.73 where 0.5 is chance); how much of a question its look-up words hold can be measured on the
    device (0.07 for his question about two people's visions, where every trial question with real key words is above
    0.36), and the system's own research words for a question now reach the page with the live state: the next step
    is to look up by those.
    **For him.** "approve", "use readers", "keep them private" as before; and two new ones he can answer with a word:
    whether an answer that passed every reader that could be asked may be shown when its strong further reader could
    not be asked that day; and which further free model services to add (the keys are his to make).
35. **Pictures found by themselves: Wikimedia Commons for the pages the system starts and for the forms that have no
    photo** (19 November 2026; site 2.24.0, protocol 0.6.1). His words, 10:21 Athens: "the site should always
    automatically find pictures for new substances it is adding --- the same should happen if pictures are missing for
    different forms of the same substances".
    **What was there.** `scripts/auto/pictures.py` (decision 27, step b) looked only in GBIF, for plants and fungi, and only
    when asked. GBIF has no picture with a licence the site takes for akuamma, iboga or Mitragyna javanica, and none of any
    pill, powder or blotter. Eighteen forms of the checked drug pages had no photo.
    **What may be read.** Wikimedia Commons' robots.txt does not allow its search, `/w/` or its API, and does allow its
    category and file pages (`/wiki/`); upload.wikimedia.org allows its pictures (not `/wikipedia/commons/archive/`). So
    the system reads a category page (the files in it, the first 200, and its subcategories; a category that redirects is
    followed once) and a file's own page (its licence lines, its maker, its size, its categories, and its description,
    which is read only to see whether it names the thing and is not kept). Nothing else of Commons is asked.
    **The rules (code).** The site's rule for photos holds unchanged: public domain, CC0 or CC BY only; never CC BY-SA,
    NC, ND or GFDL alone (a file that also carries one of the open licences is taken under it); a maker named for CC BY;
    photographs only (.jpg, at least 600 px on the short side); nothing whose name or categories speak of people, hands,
    drawings, structures, maps, posters, coins, labels or amounts. A file must name the thing (in its name, its
    categories or its description); a form's picture must name that form and no other form of the drug that is missing
    (its name's words that no other form uses, and the words it puts in quotes: "window panes"; "pill" for "tablet",
    "gel" for "gelatine"), and the drug too. Forms that are a use, a medicine or a mixture are not looked for (5 of the
    18). A wide original is fetched at 1280 px, one of Commons' usual sizes, on the same host. As with GBIF, a fetched
    picture is shown only once the editor has looked at it against the rules for photos (never people or hands, the
    thing itself as people meet it, nothing that takes the eye, no writing over it), with its maker, licence and file
    page one tap away and a line that our system found it and no person has checked it; a picture the editor holds is
    replaced by the next one. A checked photo always wins: a form shows the system's picture only while it has none.
    **When.** Every day by the clock (`.github/workflows/official.yml`: `pictures.py daily`): GBIF for the plants and fungi
    of the started pages, then Commons for every started page with fewer than three pictures it could show (the pages
    people asked about first), and for the forms with no photo (in the categories of the drug's own photos on Commons,
    the category of its name, and their subcategories that name a missing form), at most 80 Commons pages a run, one at
    a time at the site's pace; then the web copies of what was found, twelve at most. A look that found nothing is made
    again after 30 days.
    **What it cannot do.** Most photos on Commons are CC BY-SA, which the site's rule does not take: in the editor's look
    of 19 November (in the built-in browser, at the site's pace) all twelve photos of Picralima nitida (akuamma) and every
    photo of Tabernanthe iboga large enough were CC BY-SA, and Mitragyna javanica has no category; 13 of 30 photos looked
    at for areca nut had an open licence, most of street scenes. Those pages stay without pictures while the rule stands.
    Whether photos under CC BY-SA may be shown (with their maker and licence, the web copy under the same licence, the
    site's own text untouched) is his to decide. And no program judges what a picture shows: until a free model that can
    see pictures has been measured on the editor's looks (an exam first), a fetched picture waits for the editor's look.
    **Measured.** `pictures.py --selftest`: only category and file pages are read (no search, no API, no Special:); the
    licence lines (CC BY-SA with GFDL refused; CC BY 2.5 taken; CC0 above CC BY; public domain without a maker); a CC BY
    picture with no maker refused; names that say people or structures refused without reading their page; a form's
    words (the gel tabs' "squares" is the blotters' word too, so it is not theirs); a picture of another drug refused; a
    redirect followed; a wide original asked for at 1280 px; the forms' web copies and the editor's marks.
    `scripts/ux/site24_check.js`: a form with no photo draws the system's picture with its line and credit, the others
    as before; a started page's picture from Commons that is not a species is "An example", credited to its file page.
    **First run (19 November, 17:05 Athens; `pictures-0005`).** 76 Commons pages read; 7 new pictures, and 3 older ones from
    GBIF, waited for the editor's look: 3 shown (piracetam tablets, a damiana plant, yopo seed pods), 7 held, each with its
    reason (a banknote, bags, a scale, a ruler, writing over the picture and a watermark, a brand's printing, a blur).
    **CC BY-SA (his word, 17:44).** Asked whether pictures under CC BY-SA may be shown, he wrote: "do whatever is best. if
    that's best, do it". The writing rules already allow it for the checked photos ("CC BY-SA only if nothing else exists,
    marked"; four checked photos carry it), and showing a picture, resized, with its maker and licence, makes nothing of
    the site's own text share-alike. So the system follows the same rule (site 2.24.1, protocol 0.6.2): it takes CC BY-SA
    with its maker named, reads on in a category for a picture under a more open licence, and lets CC BY-SA fill only the
    places the open ones leave (`pictures.py`, RULE; every look made under the older rule is made again once). GFDL alone,
    NC and ND are still not taken.
36. **Claims and evidence, without words about the system; delete all questions at once; new example questions each time**
    (19 November 2026; site 2.25.0, protocol 0.6.2). His words, 17:48: "we should not always say 'our system' etc we reduce
    the users' confidence in what they read and also it creates unecessary words, everything the system writes is verified
    so cut all that throughout the whole website no system unverified etc just publish everything with its claims and
    evidence simple as that"; 17:49: "i want to be able to delete all my questions at once if i want"; 17:46, of the
    example questions under the search box: "the questions should be in random order and always new ones should appear".
    **Done.** Every line that spoke of "our system", of a person who had not checked, of what "could not be read" or of
    what the system does "by itself" (except where it says that a question is SENT by itself: that is a fact about the
    reader's own words, and Privacy holds it) is gone or plain: "Written by our system" is "Written with AI"; "Pages our
    system started" is "New pages", whose top line says why the page was started; the pictures say where they come from
    and that they are examples; the waiting steps say what is being done ("Read as: ...", "Writing the answer now"). The
    code-written But (`lane.py`, `own_but`) says what the answer rests on and nothing else ("This rests on 1 review and 2
    studies in people."), and the nine published answers and the live record that held the older words were brought to
    it. The live record's own sentences (`live.py`, NO and SAY) likewise.
    **What stays, and why.** One short line on every answer written with AI that no person has read: "Written with AI from
    N papers." The EU AI Act (Regulation 2024/1689, art. 50(4), in force since 2 August 2026) asks a deployer who publishes
    AI-generated text to inform the public on matters of public interest to disclose that it is AI-generated, unless a
    person has reviewed it and someone holds editorial responsibility. The editor is not a lawyer; the line is the least
    that meets that rule, and it says nothing against the answer. The answers keep no evidence bars (nobody rated them),
    and their sources stand under them as before. If the senior author reads such answers and takes editorial
    responsibility for them, the line can go.
    **Delete all.** Under the list of the reader's questions: "Delete all my questions"; one tap asks first ("Delete all 3
    questions from this device?"), "Keep them" or "Delete all". It empties the list on the device, as one × does for one
    question; what the server keeps is as Privacy says (180 days, never in the reader's words).
    **Example questions.** Each time the box opens, a new draw: five questions of five drugs, from the first twelve by
    demand of each drug, at random, the ones this device has not been shown first (`app.views.js`, `suggestDraw`; their
    numbers kept on the device only). A drug's own page still offers what people ask most about that drug.
37. **Insight's own model: understanding without limits, on the reader's device (a plan; 19 November 2026).** His words,
    17:57: "our search engine has to understand human language like an LLM ... make instant searches completely relevant ...
    give me the absolute best idea for what to connect and how to make this work and do it"; 18:10: "it should not be
    limited it should be able to answer to endless questions every day"; 18:11: "the answers should be completely coherent
    with the rest of the website". A free model service was weighed first and set aside: Groq's free plan, read on its own
    page on 19 November, allows each model 1,000 calls and 200,000 tokens a day, shared with the lane (which used about
    half of that on two models that day); Google's free Gemma allows more but may use what it is sent to improve its
    products; Cloudflare's own allowance is the lane's and was used up that day. Training a large model from nothing is
    out of reach and would be worse than the open ones. So:
    (1) *Our own small model, on each reader's device*: an open embedding model and an open reranker (permissive
    licences), trained further on our own material and shipped with the site, so that every phone and computer reads
    questions itself: no limit, no wait, nothing of the question leaves the device for it. It replaces the encoder Insight
    runs now (24 of 40 best matches answered in full; trial 14: 53 of 112 titles about the question).
    (2) *The big free models as teachers*, on GitHub's machines, within their free limits each day: they write the
    questions of our list again as people type them (slang, typos, odd phrasing) and say which papers and which of our
    answers truly answer which question; the small model learns from that, every day. Only our own wording is used,
    never a reader's.
    (3) *Open word lists*: MeSH and RxNorm (US National Library of Medicine), Wikidata and PubChem, for the words research
    uses and every name of a drug, street names too.
    (4) *Free indexes of papers*: Europe PMC and PubMed (its Best Match order is learned by a model); PubMed is named in
    the Privacy text before it is asked. The device ranks what they return by the small model and shows only what is
    about the question; our answers stay in the site's own form.
    Each stage is measured on our own questions before it goes live (the exams of decisions 31 and 33), and goes live
    only where it does better than what runs now.
38. **The lane that never stops (19 November 2026, 20:20 to 21:30 Athens; site 2.25.2; no gate changed).** His words,
    20:20, of his question that waited: "this should never happen what can we do to fix this? our ai has to be
    unstoppable and always working"; 20:22: "still the same ... problem"; 20:50, of a model of our own on GitHub's
    machines: "yes it has to work like an LLM ... so NOTHING NEVER UNSTOPPABLY runs out".
    **What the records showed.** His question (in our words, "Does LSD cause shared hallucinations among users?") had
    been tried three times that morning: 16 sources found, 12 read, none said anything on it, 4 not read for want of
    time; by the lane's own rule (`turn_of`: three tries a day where a source could not be fetched) it waited for the
    next day, while the page said "A first try did not pass the checks. Writing again". GitHub's clock, asked for
    every five minutes, started the work about once an hour (17:37, 18:30); the run of 18:30 found no team of models
    with room: Groq's two strongest models and Cloudflare's day were used up, and every team needed one of them.
    **Built.** (1) *Team Z*, last in the order (`data/auto/lane/models.json`): only models the lane already uses in
    the same roles, at Google's free tier, which allows many calls a day: Gemma 4 26B writes (14,400 a day), Gemma 4
    31B reads and plans (14,400), Gemini 3.5 Flash-Lite is the second reader and 3.1 Flash-Lite a further one (500 each;
    on the lane's exam each caught 3 of 9 bad sentences and stopped 1 of 20 good ones), so every sentence is still read
    by two readers that are not the writer, besides the code's gates and our own checker. Simulated with every other
    allowance used up, the lane chooses team Z; where one Flash-Lite has no room the other reads second and Gemma 4 31B
    further (`lane.team`: a further reader is never the writer's or the second reader's own model). What is left of
    Google's day is kept for the questions people send (`kept_for_sent`, `RESERVE["google"]` 60 calls).
    (2) *Runs one after another* (`tick.py again`, `auto.yml`): at the end of a run that worked, where a listed
    question's turn has come and a team has room, the next run is started at once through GitHub's API (twelve an hour
    at most; never by a run that worked on nothing, unless a sent question waits).
    (3) *The page says what will happen* (`site/build.js`, AUTO_STATE, by the lane's own numbers): "Writing again" only
    where the lane writes again today; "Some sources could not be read in time. Reading them again" (rereading);
    "Searched: the papers and official pages found so far say nothing on this yet. It is looked at again as new ones
    come out, and tried again another day" (nofind; his LSD question); an answer an older lane wrote that waits for a
    person says so (editor); and where no team has room, that the day's allowance is used up and when it comes back
    (`lane.room_note`, `data/auto/lane/room.json`).
    (4) *More free services, ready for their keys* (his to create; the ChatGPT prompt of that evening guides him, and
    no key is ever pasted to anyone): Mistral's free Experiment plan (no card; a phone number; 1 call a second,
    500,000 tokens a minute, a billion a month, by Mistral's own help page; the data-training switch turned off) and
    SambaNova Cloud's free tier (no payment method; 20 calls a minute and a day for each model: DeepSeek V3.1 and V3.2,
    gpt-oss-120b, Llama 3.3 70B, Gemma 4 31B). `llm.SERVICES`, `free-limits.json`, the workflows' secrets
    (`MISTRAL_API_KEY`, `SAMBANOVA_API_KEY`). Each model sits the exam before a team names it. Set aside, with their
    reasons: Cerebras (its free trial now needs a card), NVIDIA's catalogue (its free use is for prototyping only, not
    a live site), GitHub's own models (retired on 30 July 2026), OpenRouter's larger free allowance (needs a purchase).
    (5) *Models of our own on GitHub's machines* (`scripts/auto/local_llm.py`, `.github/workflows/local.yml`, `llm.py`
    service `local`): open models whose licence allows any use (Qwen3 4B Instruct, Phi-4 mini, Qwen3 30B-A3B, gpt-oss
    20b), fetched once from the model hub and run by the run itself with llama-cpp-python 0.3.36 (checked against
    PyPI's own fingerprint, built for every GitHub machine). They have no allowance; their only limit is the machine
    (four cores, 16 GB, no graphics card). The first run measures how fast each reads and writes there and sits the
    lane's exam as its checker (`data/auto/exam/local-bench.json`); a team of them is named only after that, and only
    where its answers fit the lane's clock.
39. **What someone says is not always a question (19 November 2026, 20:52 Athens; site 2.25.2).** His words, of a
    feeling about drugs that he had typed, which the page sent as a question and looked up as research on "love": "our
    ai is FUCKING STUPID it does not understand human language well". (The words he typed are not written here: such a
    question was sent, and its words stay out of the repository.)
    **Built** (`site/src/app.insight.js`: `insSaid`, `insFocus`). A feeling or an opinion ("i really like drugs", "weed
    is life"), or something one did or is ("i took 2 tabs of acid", "im high"), is a statement: nothing is sent and
    nothing is looked up; the page says what it read ("That sounds like how you feel, not a question") and offers what
    can be asked: the questions people ask most about the drug it names, or three example questions; beside something
    one did, the emergency numbers. Never where the words ask anything (a question mark, a question word at the start or
    after a comma, a helper verb before its subject: "did i", "will my"), seek help or tell of a worry (quit, addicted, worried, scared,
    help, "still feel weird", pain, being sick) or say something may be happening now (the emergency's own words, "too much", "just"): those go on as
    questions or to the emergency route. A feeling said first and the question after it ("i really like weed but does
    it hurt your lungs") is read as the question, with the drug carried into it: it finds "What does smoking cannabis
    do to the lungs?". And a question whose words alone did not show what it is about ("why does being high feel
    good", until now "Which drug do you mean?") is finished when it is a question on our list by its meaning; "Why do
    drugs feel so good?" is on the editors' list now (w_0049, his feeling read as this question, in our words).
    **Measured** (a check script on the built page): of the 400 real questions of the gold set, none is read as a
    statement; of 2,255 rewordings and questions not about drugs, none; of 14 feelings and opinions, 14; of 7 things
    one did, 6 (the seventh says "just", which may mean now: it goes on as a question, on purpose); of 22 questions and
    calls for help that look like statements, none. `insight_check.js` holds the cases. It is a rule of words, a floor:
    the model of our own (decision 37) will learn it from many more examples, and is measured against it.

40. **Answers before people ask: the forum backlog, listed by the system itself (19 November 2026, 21:34 to 22:30 Athens).**
    His words: "we have to make our ai unstoppable always producing answers and answer questions instantly ... in a
    completely coherent format with the rest of the website" (21:34); "we don't want you to generate the answers always
    ... we have to teach our ai to work like an llm and do what you do as perfect as possible it has to work by itself
    perfectly all the time autonomously" (21:44). The keys for two more services could not be made without payment
    details (he added none), so the lane's room is Google's, Groq's, Cloudflare's and our own machines' (decision 38).
    **Why this.** An answer is instant only where it was written before the question came. Of 1,077 forum questions
    harvested on 14 November with each thread's views, 799 had no answer covering them; the gold set says the same from
    the other side (79 of 400 real questions have a full answer). So the lane must always have real questions to answer.
    **Built** (`scripts/auto/backlog.py`, every Auto run, after the system's own questions). The forum questions no
    answer covers, most viewed first; never what the site does not answer (getting, making, taking or hiding a drug,
    amounts, timing, making an effect stronger, tapering: `NOT_HERE` and `ask.not_answered`), never one already listed or
    answered (0.80 in meaning). Six a run, and none while 30 of its own wait for the lane; ids `w_f0001` on. The editor
    (Claude) worded the 144 most viewed of the 505 that are left after the rules and the duplicates (`data/auto/backlog.json`:
    our wording, six ways people ask, the drugs or the page to start, the words research uses; 32.9 million views in all);
    every other one is worded by a free model (Gemma 4 31B first, at Google's free tier), shown three of the editor's
    as examples and held in code to the checks of `ask.py`; where it goes is the site's own filing (`place.py`).
    **Taught and measured.** `backlog.py exam` (once a day): the free models word questions the editor worded too
    (never their examples) and the record says how near they come (their question to the editor's in meaning; the
    research words they share; how many pass the checks): `data/auto/exam/backlog-wording.json`. The editor's wordings
    are the examples the models learn from in every call, and the measure of how far they have come.
    **What it does not do.** It writes no answer: the lane writes them, from papers' and official pages' own words,
    through every gate, as for any listed question. Listing publishes nothing.

41. **Insight's own model learns by itself: teachers, a pupil, and a start page that gets it ready (19 November 2026, 21:44 to
    23:30 Athens; decision 37, stages two and three).** His words, 21:44: "we don't want you to generate the answers always
    ... we have to teach our ai to work like an llm and do what you do as perfect as possible it has to work by itself
    perfectly all the time autonomously"; 20:51: "the site to be OPTIMALLY SMART AND FUCKING FAST INSTANTLY".
    **The teachers.** A small model learns language from examples: many ways of asking each answer's question. Round 0:
    the editor (Claude) wrote up to eight for each of the 391 answers, in the words people type (slang, short searches,
    typos, chatty phrasing), from the answers' own questions, without the gold set or any visitor's words in view
    (`data/verification/insight/variants_teacher.json`: 3,001 kept; 11 left out because 70% of their words or more are a
    gold question's, 116 because the answer already had them). From then on `scripts/insight/teachers.py` runs in every
    Auto run: for the answers with the fewest (a new answer has none, so it comes first), Gemma 4 31B at Google's free tier
    writes ten, shown the answer's question, the ways it is already asked and three answers' worth of the editor's
    examples; a model of another family (gpt-oss-120b on Groq first) keeps only those that ask exactly the same question;
    code keeps the drug named (one of its names or street names), drops copies of any answer's wordings, anything near a
    gold question, and any address, link or long number; sixteen per answer at most
    (`data/auto/insight/teachers.json`, each with the model that wrote it, the one that checked it, and the day).
    **The pupil.** `scripts/insight/train.py` teaches an open encoder that reads with the page's own vocabulary and pooling
    (all-MiniLM-L6-v2, Apache-2.0, as before; or gte-small, MIT) with every way of asking (the site's, the readers', the
    teachers'), pushed away from the near-miss questions (multiple-negatives loss, as `finetune.py`); writes it as the
    page's ONNX file and as int8; and measures it on the 400 forum questions of the gold set beside the model on the site
    (the page's first look, as `encoders.py`). `.github/workflows/insight.yml` runs up to eight trainings at once on
    GitHub's machines (a request `data/auto/requests/insight-*.json`, and every Sunday by itself with the week's teachers'
    wordings): "make" fetches and runs, with no key and read-only; "keep" keeps the records
    (`data/verification/insight/train/`) and the models among the release files (`own-models`), each named with its
    SHA-256. A model reaches the page only through the measured path of `scripts/insight/MODELS.md` (its own judge,
    tiers, build and checks), and only where it is wrong no more often than the model it replaces.
    **The start page gets Insight ready (site 2.26).** On a computer, or where the browser says it is on wifi or a cable,
    the start page fetches and starts Insight by itself once the page has drawn and is idle, so a first question is read at
    once; never on a mobile network, a slow line or where data is saved, and never before the page's first paint
    (`insFastLine`, `insWarm`; `insight_check.js`, `speed_check.js`).
    **The first pupil on the page (site 2.28.0, 20 November 2026).** all-MiniLM-L6-v2 taught with every answer and the editor's
    3,001 teachers' wordings, half and half with the original (pharmakon-insight-2): held out, it finds the answer for 86.8% of
    the readers' wordings of answers it never saw (85.3% without the teachers); on the gold set with the page's rule its best
    match is wrong no more often (6 of 41; insight-1: 6 of 40), what Insight shows helps 138 of the 400 questions (133) and
    misleads 58 (60), and near-miss questions get an answer they do not get 125 times in 1,810 (144). It knows the machine
    lane's answers too.

42. **No "AI" on a question or an answer; the line that the law asks for stays, in plain words (20 November 2026, 00:38 to
    00:55 Athens; site 2.26.3).** His words: "this 'Written with AI' should be removed from our website i don't want questions
    to have this written on them it reduces credibility" (00:38); "or 'with AI'" (00:43). Asked whether a note on the Methods
    page alone would be legal: the EU AI Act, art. 50(4) (since 2 August 2026), asks the deployer to disclose that text which
    informs the public was artificially generated, and the Commission's guidance says such text must be "clearly labelled",
    unless it has undergone human review (by one or more natural persons) or editorial control by a responsible editorial
    body, with a person holding editorial responsibility; a note elsewhere is not a label on the text. So each answer the
    system writes keeps one plain line, "Drafted automatically from N papers ..." (where "Written with AI from" stood), at its
    end with its sources; their section, page, menu entry and back link are "New answers"; the search box's row says "Drafted
    automatically"; About and How we check facts say "language models" where they said "AI". Nothing else changed: the gates,
    the sources, the editor's holds. (The editor is not a lawyer; the senior author decides.)

43. **Reading what was meant: the last question of a pasted text, nitrous oxide as a drug, purity; a hold that starts a new
    try (20 November 2026, 00:59 to 01:50 Athens; site 2.26.4).** His words, 00:59: "it confused nitrous oxide with the
    nitrogen on earth. our ai should understand human language like another human would". The instant research: a paper on
    nitrous oxide counts only where it is about its use as a drug or its harm to people (`FIND_CTX`; trials 16 and 17 read
    line by line: with the words of anaesthesia came operating-room air and hospital gas pipes). Purity, nerves, "cut with",
    "cut down", "come down" and "how long ... last" are asked as papers say them. A longer text whose last sentence is a
    question is read as that question (`insLastAsk`); that part is matched, looked up and sent. A purity aspect
    (`site/insight/model.json`): measured on the gold set and the near-miss questions, unchanged, so the judge is not laxer.
    The lane: an answer the editor held while it waited for the editor was never written again (`turn_of` returned nothing
    for it before it asked whether the editor held it); now it is, with what the editor found. A draft in the wrong form twice
    goes to the team's other writer for its third try. The self-test of the reserve no longer depends on Google's room.

44. **Each answer the system wrote stands where it belongs on its page (20 November 2026, 01:50 to 02:30 Athens; site 2.27.0).**
    His words, 00:51: "it should categorize the answers to sections of the menu or create new sections ... while avoiding
    bugs". An answer is shown as a card among the checked answers of its topic, marked "Drafted automatically" and without
    bars, its one line ("Drafted automatically from ...") inside it as before. Where it stands: the editor's topic for it
    (`data/auto/topics.json`, which may name a new topic), else the topic of the nearest checked answer of its page by meaning
    (`auto_place` in `scripts/insight/build_index.py`, from a likeness of 0.70, measured by leaving each checked answer out:
    80% under their own topic, 92% in their own part), else the page's part "More questions". Never an answer about amounts
    among checked answers. Computed at build time, without a model; the page works without it (everything under More
    questions). The 2.6 rule "never among the checked ones" is replaced by this, at his word; the label and the absence of
    bars keep the two kinds apart.
45. **Groq's paid plan, prepared and off (21 November 2026, 20:54 Athens).** His words, 20:52 and 20:54, of a monthly pot
    for Groq: "how will it be sure that no user will ask another question during the day and use all the tokens for the
    day? and how will its monthly usage tokens be divided" and "yes". One pot a month (`data/auto/lane/pay.json`, the same
    sum as the limit he sets in Groq's console): a question a person sent may spend from it at any hour; the lane's own
    questions (forum, Reddit, its list) only within a day's share of what is above a floor kept for visitors (the busiest of
    the last seven days' visitor spending, at least 20 cents a day, times 1.5, times the days left in the month), the share
    being that rest divided by the days left; recomputed at every call (`llm.pay_share`, `pay_count`; tested in
    `llm.pay_selftest`). The free models go on as before and take the list's work when its share is spent. Off ("paid":
    false) until he says that his Groq account is on the paid plan: his rule of 16 November 2026 was free models only, and
    the switch is his. No gate changes.

46. **OpenRouter as a paid backup, prepared and off (26 November 2026, 18:26 Athens; branch `openrouter-backup`, not on `main`).**
    Groq has taken no upgrades to its paid plan since September ("Developer tier upgrades are temporarily unavailable due to high
    demand"), so decision 45 cannot start. His words, 18:26: "keep Groq and Gemini on their existing free tiers and use OpenRouter
    as a paid backup", with six conditions: every key unchanged; nothing live or deployed before he approves; a strict $10
    monthly OpenRouter limit with auto top-up disabled; every evidence and publication safeguard kept; any stronger model tested on
    our exams before it writes a published answer; costs, configuration and rollback shown first. Prepared (`docs/OPENROUTER.md`):
    two switches in `data/auto/lane/pay.json` (`openrouter.paid`: may a paid model be asked at all, exams first; `openrouter.lane`:
    may a team use it for published answers), both false; our own stop at $9.50 a month below the $10 limit he sets on the key;
    Groq's pot-and-shares design for the money; a price ceiling for each model that every request carries (`provider.max_price`)
    with `data_collection: deny`; the real cost of every call from OpenRouter's own answer (`usage.cost`); a refusal for want of
    credit ends the budget at once; team R (team B with OpenRouter in Groq's and Cloudflare's places) after the teams of Groq's
    free plan and before the teams of Google's free models only, chosen only while both switches are on and money is left
    (`llm.never_paid`, `has`, `price_of`, `calls_left`; tested in `llm.or_selftest`). Exams and a writers' trial are ready in
    `data/auto/requests-prepared/` and run only when moved. No gate changes; Groq, Gemini and Cloudflare as before.
    **Switched on the same evening, on his word (19:21).** He bought $10 of credit (invoiced $10.85; automatic top-up off), set
    the workspace's monthly budget to $10 (a budget on the workspace, not a limit on the key), kept the key unchanged, and wrote
    "deploy" (seconds after asking to see the tests first). Merged into `main` with `paid`, `lane` and `credits_bought` on, and
    one thing added for the money: `even` (`llm.pay_share`), so that the lane's own list never spends more than the month's pot
    over its days in one day (about $0.31): without it a month begun on the 26th, or a quiet week, would let the list spend the
    rest in a few days. A person's question may still spend from the pot at any hour. The same push started the key's check
    (`scripts/auto/or_check.py`, `data/auto/or-check.json`: whether the key the runs use ends as the dashboard's, never the key),
    the two exams and the writers' trial; Claude Haiku 5.5 and GPT-6 Luna stand in no team, whatever their exams say, until he
    names one. To stop at once: `openrouter.paid` false.
    At 19:48 he asked that the money last the whole month, the questions people send always answered first: `follow_credit`
    (`llm.credit_left`): OpenRouter's own balance, read at most once an hour within the run's clock, caps what is planned, so
    the credit left is spread over the days left in the month, less the floor kept for people's questions.
    At 21:39, asked whether Claude Haiku 5.5 should be team R's second reader: "Make the choice that absolutely has the best
    results", "The best and fastest results", "People don't like waiting at all and want outmost accuracy". Chosen: Haiku first as
    the second reader in every team where it can be asked (`checker_first`, `lane.team`), each team's own after it. Asked as the
    lane asks, it caught 22 of the lane exam's 35 wrong sentences (gpt-oss-120b: 16) and stopped 9 of 73 good ones (6); it does
    not reason first, so it is fast; about $1 to $3 a month. GPT-6 Luna caught a little more one sentence at a time but reasons
    before every verdict; its exam the lane's way is finished for tomorrow's plan.
    At 00:40 on 27 November, with the timed sittings in (exam-0026: Luna median 4.0 seconds a call, Haiku 5.3, gpt-oss-120b 4.6;
    Luna caught 32 of 35 wrong sentences in both its sittings, Haiku 22 and 24), GPT-6 Luna took Haiku's place as the second
    reader asked first in every team: the most accurate and the fastest; it stops more good sentences, so more drafts are
    written again. Haiku stays in team R after it.

47. **A source's sentence is not ours (27 November 2026, the editor, overnight).** Reading the paid team's first answers, the
    editor found a short answer that was a review's 25-word sentence copied as the site's own words, unexplained jargon and
    all. Measured on the 96 published machine answers: 8 parts of 7 answers share more than 15 words in a row with a passage
    they rest on. The site quotes a source in at most 15 of its words, and only as a quotation (CLAUDE.md), so `lane.rules`
    now refuses such a sentence (`copied_run`, `COPY_MAX` 15) and the writer says it again in its own words: a tightening,
    no gate loosened. The seven answers are held (`data/auto/held.json`) with what to say, and are written again by themselves.
    The same night the editor held eight more after reading them (empty How points, ways of taking compared, animal and cell
    findings stated as facts about people, two uses of one medicine mixed, a 'Yes' from one survey against official pages, a
    duplicate of a checked answer); patterns for the plan of 27 November.

48. **The editor's reading of everything published, and what it put into code (27 November 2026, the editor, 03:00 to 05:00
    Athens).** Three AI readers (815, 816, 817) read for the editor every machine answer no person had read, by eight rules
    (`data/verification/auto-read-2026-11-27/BRIEF.md`); the editor held each answer with a flag under rules 1 to 7 (48 in all,
    each with what to say; 72 holds that night with its own readings) and noted the ones flagged for jargon alone; 63 of the 93 published answers stood held at 04:50.
    Their verdicts grew the exam of the lane's own sentences from 108 to 364 (292 good, 72 not good). Put into the lane, each
    stricter only and measured on that exam: what a study says in its methods is never its finding (`intro_hand`); three hedges
    a sentence keeps (`hedge_dropped`: "can be dangerous", "research suggests", "in half of the volunteers"); a reputation, a
    traditional use or a belief is never said as a fact, even from a piece cut out of its sentence (`repute_as_fact`); a finder
    named after the verb ("estimated by two research groups") marks a passage as reported from others (`CITED_BY`); the But the
    code writes names each paper by its own words and counts case reports as case reports (`described`, `is_case`). The word
    rules together catch 15 of the 72 and stop 1 good sentence. Two faults in the lane itself were mended: an answer held twice
    was taken for one not held, so it was never written again (`is_held` now takes the newest hold, as the site does; `held_say`
    gives the newest note first); and the second reader was never shown the editor's note, so a version written again repeated
    what the note forbade and was accepted (every reader of such a version now gets it, `checker_prompt`). On the grown exam
    GPT-6 Luna caught 47 of 60 and stopped 58 of 227 good sentences, Claude Haiku 5.5 38 and 39 (exam-0027): Luna stays first.
    When Google's readers answered 503 all night and Cloudflare's day was spent, the lane read nothing while a sent question
    waited: every team now has a last reader through OpenRouter (`models.json` "reader_last", `reader_3`), asked only where its
    own reader and the one that stands by cannot read, as the senior author asked of OpenRouter ("a fallback when free capacity
    is insufficient"). A reader only copies, and code checks every quote it copies.
49. **The fact, with its sources beside it (29 November 2026, 13:06 to 14:20 Athens; site 2.29.0, protocol 0.6.4; no gate
    changed).** His words: "in the instant answers we just want to give the answers with their sources easy to click on, like
    how the rest of the website's format works. for example nobody cares to read 'FRANK says...' we just want the source and
    the facts immediately like the rest of the website, the same applies for our instant ai answers too". Until this day a
    machine-lane sentence named its source ("FRANK says ...", "A 2019 review found ..."), because the writer was told to, and
    the source's own words stood under every line; a checked answer states the fact and shows its source as a small link.
    What was done, in three places:
    - *The page* (`site/src/app.insight.js`, `autoChip`, `autoBodyHtml`): beside the short answer, the But and every line of
      "What the research found" stand the sources that sentence rests on, as links in the checked answers' own form: an
      official page by its body's short name (`data/auto/official/sources.json`, "chip": "FRANK", "Health Canada", "US
      label"), a paper by its first author and year. A link opens the page or the paper itself in a new tab. Marks, from the
      record and not from a model: "summary only" (the paper was read in its summary), "case report", "cited there" (the
      source reports the finding from an earlier work: `second_hand`). The list stands open. The sources' own words for each
      line, 15 at most, are folded under it ("The sources' own words").
    - *What was written before, and what a writer still names* (`site/plain.js`; `site/build.js` runs its self-test before
      every build): fixed rules take the naming words off a sentence. No model takes part, and what stays is, word for word,
      the rest of the sentence the readers accepted. From the words taken off the rules keep who was studied ("A 2017 study
      of healthy subjects found X" becomes "In healthy subjects, X"; a case report whose sentence tells what happened
      becomes "In one reported case, X"; a review of case reports, "In reported cases, X") and the year of what a paper says
      is known so far ("As of 2019, no study to date has shown ..."). A rule fires only on a neutral verb of reporting. Left
      as written: a hedge ("suggests"), a description ("describes X as"), a list, a case report's general statement, a rest
      that begins with "it" where "it" stood for words taken off, a rest in which the source still speaks (", and noted
      ..."), and a rest that is not a sentence of its own, by a word list that says no when in doubt ("found low liver
      damage risk" stays). A part changes whole or not at all. The build's last gate (amounts, advice, quotation marks,
      timing) reads the changed sentence, and a sentence that would not pass stands as written.
    - *The writer* (`scripts/auto/lane.py`, `WRITER_SYS`, `writer_prompt`): told to state the fact itself and never to name a
      source in a sentence; who was studied inside the sentence; the year in front of what is known so far; what a source
      reports from earlier work said as that work's ("Earlier work found ..."). No rule was added and none removed: the gates
      read a plain sentence as they read a named one, and the lane's number stays 19, so nothing is written again for this.
    How it was tried before it was trusted: the rules were run over every sentence of the 52 published answers (214
    sentences: 88 changed, 19 that name a source left as written) and the editor read each changed line; then over every
    draft of every try the lane ever kept (2,288 sentences, 951 changed), reading every line that got a lead ("In ...", "As
    of ...") and every line that passed the strict sentence test. Each broken result became a rule and a line of the
    self-test ("An anxiolytic effect in patients with anxiety linked to ..." is no sentence; "A 2019 review of case reports
    found ..., and noted some were fatal" still has its source speaking; "In children's opioid use, ..." was no "who").
    `scripts/editor/plain_survey.js` prints all of it again. What it costs: nothing a month (no model call). What stays to
    do: read the first answers the lane writes under the new instructions, as every change to the writer is read.
50. **A short answer written at once, with its sources beside it (29 November 2026, 14:20 to 15:55 Athens; site 2.30.0,
    protocol 0.6.5). Built, examined five times, and OFF until he gives the site's server a key of its own.** His words,
    13:06: "our website still gives answers very slowly if it already does not have the answers and we have to make it
    instant ... in the instant answers we just want to give the answers with their sources easy to click on". Decision 31
    had ended with: "Do not bring a model back into what a reader is shown at once without his word and an exam written
    into `docs/AUTOMATION.md`". This is his word, and this entry is that exam. Decision 31's list of papers with their own
    words stays as it is, with no model in it; this stands above it where an answer could be written.
    **What it does** (`site/worker/_worker.js`, `answer`, `POST /api/answer`; the page: `site/src/app.insight.js`,
    `insQuick`). For a question the site cannot answer, the server (1) reads, side by side and within 3.2 seconds, up to
    five pages of official bodies about the drug (only the hosts of `data/auto/official/sources.json` that did not refuse
    our reader, `AN_HOSTS`; each site's robots.txt is read first and a refusal is never gone around; for a medicine with
    fewer than two such pages, the NHS's own three pages about it, by its name) and the summaries of up to three reviews or
    trials from Europe PMC; code picks at most 12 passages near the question. (2) One model (GPT-6 Luna) writes at most four
    short sentences, each from one passage, and must give that passage's own words for each. (3) Code reads each sentence
    (`anGate`, below). (4) A second model of another family (Claude Haiku 5.5) reads each sentence against its passage and
    says whether the first sentence answers the question that was asked. (5) What passed both is shown in the form of
    decision 49: the fact, its source beside it as a link, the source's own words (15 at most) folded under it, and the line
    "Drafted automatically just now from N official page(s) and the summary of M paper(s)", with "It answers a part of the
    question" where that is so and "A fuller answer follows when it is written": the question is still sent to the lane,
    and nothing of this enters `data/claims` or an answer record. Where the first sentence fails the code or the reader,
    nothing written is shown, however good the rest.
    **Never at once** (`readAnswer`): amounts, dying, overdose, pregnancy, children, suicide and self-harm, taking drugs
    together, the law, prices, and a question that names no drug. A question about a drug test may be answered from an
    official page.
    **The gates, all code** (`anGate`; none is a model's opinion): 4 to 34 words; the quoted words stand word for word in
    the passage (5 to 80 of them); no quotation marks; no amount, no advice (the word "safe" among it), no way of taking, no
    dying, overdose, pregnancy or children, no drugs together; no more than 15 of the source's words in a row; every number
    is in the source's words; a doubt the source states ("may", "can", "is thought to") stays ("no evidence to suggest" is
    no doubt); a "not" is neither gained nor lost; a word of more or less needs one in the source's words; "rare" and
    "mild" stay where the source has them; a word that says more ("often", "strongly", "causes") only where the source has
    it; a finding from a paper's summary only with who was studied, a doubt or "associated with"; at least a third of the
    longer words are the source's; a source named in a sentence is taken off (`anPlain`); a sentence about the passages
    themselves is left out before the lead is judged.
    **Money** (`anMoney`). The server uses only a key of its own, with its own monthly limit at OpenRouter: it asks
    OpenRouter what that key's limit is and how much of it is used, and holds the month's spending to a straight line (on
    day d of a month of D days, at most (d+1)/D of the limit). A key with no limit of its own is not used at all. Only
    hosts that keep nothing of what is sent (`data_collection: "deny"`), under a price ceiling for each model. Measured:
    $0.0236 for 124 questions, about $0.0002 a question. (29 November, 20:35: the key's limit is $1 a month, some 5,000
    questions, in place of the $3 first planned, because every dollar the lane gives up costs it about 110 tries; the
    lane's share goes from $9.50 to $9.00, so both stay inside his $10. He can raise the key's limit at OpenRouter at any
    time with no code change; the lane's share then comes down by as much. A key whose limit does not renew stops when
    it is spent.) Every publishing's notes say whether the server writes a short answer at once (`live_check.py`).
    **Kept, and not kept.** An answer once written is kept at the edge for six hours under a fingerprint of the question
    (not its words), so the same question is answered in a moment and costs nothing; "nothing could be written" for one
    hour, and not at all where a source was merely late. What was shown is kept for 60 days in the site's store (`an:` and
    the day), as our sentences, their sources and the two models' names: never the question or anything of the reader.
    Every Auto run brings these into `data/auto/instant/shown.json` (`fetch_questions.py --shown`, in a fixed shape), and
    the editor reads them (`scripts/editor/read_shown.py`): a sentence found wrong becomes a rule and a line of the tests.
    **The exam** (five sittings on GitHub's machines with the real sources and models; `scripts/auto/instant_trial.mjs`,
    `"mode": "answer"`; our own wording of the open questions, never a visitor's; results in
    `data/auto/instant/answers-20261129T*.json`, which hold each sentence given, 15 of its source's words and the shape of
    the rest, never a passage). The editor read every sentence given against its source's words.

    | Sitting (UTC) | Questions | Writer, reader | Answers | Sentences | The editor's reading | What it changed |
    |---|---|---|---|---|---|---|
    | 1, 12:47 | 44, both pairs | Haiku, Luna; Luna, Haiku | 1; 1 | 2; 2 | sound | Models that think first ran out of room and gave no JSON (7 and 4 times): more room, low effort; quotes up to 80 words; a question about a drug test may pass |
    | 2, 13:01 | 80, both pairs | Haiku, Luna; Luna, Haiku | 4; 11 | 8; 13 | 17 sound, 4 doubtful, none harmful | Never a flat fact from a paper's summary; never more than 15 of a source's words in a row; nothing about drugs together; Luna writes and Haiku reads (more answers, faster); papers not waited for where official pages hold enough |
    | 3, 13:15 | 124 | Luna, Haiku | 11 | 14 | 13 sound; one had dropped "rare but serious" | "Rare" and "mild" stay; a plainer word of more or less may stand for the source's; a part of a question may be answered; the NHS's pages for a medicine; the page asks once more where the papers were late |
    | 4, 13:28 | 124 | Luna, Haiku | 16 | 22 | 21 sound; one spoke of "the passage", not the drug | A sentence about the passages is left out, and the next one leads |
    | 5, 13:40 | 124 | Luna, Haiku | 14 | 19 | 18 sound; one began with words that are not its source's ("Street heroin may contain heroin, but its purity varies ...") | Nothing; kept as a known kind of fault to watch for |

    (The commit note of sitting 2 said 24 sentences; the result file holds 21, and the table follows the file.) In sittings
    4 and 5, with the rules as they stand, 39 of 41 sentences were sound and none said something that could mislead or
    harm. Of the 117 questions that may be answered at once, 14 to 16 got an answer (about one in eight), the middle one in
    5.6 to 6.9 seconds on GitHub's machines. The others, in sitting 5: 46 had no passage near the question in time (no
    official page about the drug, or none that speaks of what was asked), 30 times the writer found no answer in the
    passages, 14 fell to the gates, 4 to the reader, 9 did not answer the question that was asked, 7 were of a kind that
    is never answered at once. A third model as a judge was tried in every sitting: gpt-oss-120b gave no JSON most times,
    and Haiku as judge (sitting 4) is the reader itself, so the editor's reading is the measure.
    **What this is not.** Not instant for most questions: seven in eight still get the papers and the official pages at
    once, and a written answer only when the lane has made one. More official bodies on the list is what raises the share,
    not a looser gate. And the lane's stricter kinds (dying, overdose, mixing, pregnancy, children) are untouched.
    **Switching it on** is his alone, two steps (the key is never pasted to the editor): a second key at OpenRouter with a
    limit of $1 that renews every month; then, in Cloudflare (Workers & Pages, pharmakon, Settings, Variables and Secrets),
    a secret named `OPENROUTER_API_KEY` with it. `GET /api/ask` then says `"quick": true` (never the key) and the page
    starts asking; until then `/api/answer` says `{"off": true}` and asks nobody. **Switching it off**: take the secret
    away; nothing else changes. **Tested**: `scripts/ux/worker_test.mjs` (212 checks, 38 of them for this: the hosts
    against the list, robots.txt, a page's own text, each gate, the whole way with stand-ins, the money line, the held
    kinds, the kept copy, the editor's record with no question in it); `fetch_questions.py --selftest`.
51. **A model's look at the pictures the system finds (29 November 2026, 15:35 to 16:40 Athens). Built and examined three
    times; what it is set to is written at the end of this entry.** His words, 13:07: "it's ugly not to have images this
    should be automated". Decision 35 found and fetched pictures by themselves, but ended: "no program judges what a
    picture shows: until a free model that can see pictures has been measured on the editor's looks (an exam first), a
    fetched picture waits for the editor's look". The editor had not looked since 21 November: 73 pictures waited, and
    of the 16 started pages the site shows, 4 had a picture.
    **First, the editor looked** (29 November, 15:40): of the 73, 28 may be shown and 45 are held, each with why (13
    diagrams, charts and models; 8 with a name or a watermark put over them; 5 with a hand or a person; 9 with bags,
    labels, a coin or a seizure; the wrong thing: a cup of coffee for kava, another mushroom's powder, eye drops; the
    same picture twice; a plant that cannot be made out). With the earlier looks, 107 pictures carry the editor's
    verdict: 45 shown, 56 held for what the picture is, 6 held as the editor's choice between good pictures.
    **The look** (`scripts/auto/see.py`). One picture (its web copy, 800 px at most) is shown to two models that can
    see, of different families (GPT-6 Luna and Claude Haiku 5.5 through OpenRouter, the paid pair, so that the lane's
    free allowances are untouched), with what it is meant to show and its file name. Each answers fixed yes-or-no
    questions: a photograph; the thing itself; a person or a hand; in use; words put over it; other things in the
    frame; clear; only a package's printing; alone in the frame; a capsule opened or loose powder; a form for
    injection or for the eye; a plant one can know again. CODE makes the verdict: a picture may be shown only where
    every answer of both models is the right one; one wrong answer from one model holds it, with the reason in fixed
    words ("a model's look, DAY: ..."); an answer that is missing or unsure counts against the picture; a model that
    cannot be asked decides nothing and the picture waits. The same picture again (a file name that differs only by a
    number from one that is shown) is held by code. The models choose nothing, write no caption and say nothing a
    reader sees. What the editor has judged is never asked about, and the editor can release a picture a model held.
    **The exam** (`data/auto/exam/see-20261129T*.json`; the 107 pictures; the number that must be none is how many of
    the pictures the editor held the pair would have shown):

    | Sitting (UTC) | Pictures the editor held that the pair would show | Of the 45 the editor shows, the pair shows | What it changed |
    |---|---|---|---|
    | 1, 14:03 | 5 of 41 asked (a basket with a car behind, a fence, an injection vial, an opened capsule with its powder, eye drops); Luna alone 13 of 55; Haiku gave no JSON 18 times | 31 of 41 | Four questions added (alone; opened; for injection or the eye; a plant one can know again); 1,600 tokens of room |
    | 2, 14:19 | 0 of 56 (Luna alone 1, Haiku alone 0) | 18 | "Alone" held 18 good pictures of plants among other plants: the question now says what does not count for a plant growing in nature |
    | 3, 14:31 | 1 of 56 (a pale fly agaric: the right species, not the look people know; Luna alone 5, Haiku alone 1) | 16 | The reworded question passed no more good pictures and let one held picture through: not kept. The second sitting's wording stands |

    Every picture with a person or a hand, a diagram, a chart, a model of a molecule or words put over it was held by
    both models in every sitting. The questions were written after reading the first sitting's misses, and the later
    sittings are on the same pictures: they show that the questions cover those cases, not how the look does on
    pictures it has never met. So the editor still reads what the models pass, after it is shown, as with the lane's
    answers, and each picture found wrong goes into the exam.
    **Also** (`scripts/auto/pictures.py`): the words of file names the editor held without needing to see the picture
    (a scheme of reactions, a chart of a study, a drawing of how a drug works, a laboratory plate, a prescription, a
    customs seizure) are refused before a page is read: 13 of the 51 held Commons pictures, none of the 28 shown ones;
    24 web copies a day in place of 12 (`official.yml`: a held picture is replaced only by the next day's fetch).
    **What it is set to** (29 November, 16:45 Athens): ON, with the questions of the second sitting. The reasons, and
    the limits: the pair is stricter than the editor (it holds about six in ten pictures the editor would show, most
    often a plant "not alone" among other plants), so it fills pages slowly, and the editor's own look still adds
    pictures and releases ones the models held; between sittings the same models answered a little differently (0 and
    then 1 of 56), so "none" is what was measured once, not a promise; a picture wrongly shown would be the right kind
    of thing in a poor picture, never a person, a hand, a diagram or words over a picture, which both models held
    every time. Recorded as counted from the sittings' own records: if "alone" were not asked of plants, the pair
    would show 27 (second sitting) or 22 (third) of the 45, and one held picture each time; not done.
    **Where it runs.** `see.py look --max 12` in every Auto run (`auto.yml`), which holds the keys; the job that reads
    outside pages (`official.yml`) still holds none. It does nothing while `data/auto/lane/policy.json`, "pictures",
    says `"on": false`. `site/build.js` (`okPic`) shows a picture the editor looked at or, where it is on, one the
    two models passed (`looked_by_model`). **What it costs**: about $0.0005 a picture for both models; at 24 pictures
    a day, about 35 cents a month from the lane's pot. **Switching it off**: `"on": false`; pictures then wait for the
    editor as before, and what the models passed stays until the editor holds it.
52. **Short answers written ahead for the questions on our list, each read by the editor before it is shown (29 November
    2026, 16:00 to 16:40 Athens; site 2.31.0, protocol 0.6.6).** His words, 13:06: "i have so many pending questions,
    our ai does not work well yet it is very slow". What was measured that day: 327 listed questions, 52 with an answer
    (12 of them held that morning); the lane spends its whole paid share by early morning, about $0.009 a try and $0.06
    an answer that is published; the free allowances were used up by 06:42 UTC. Decision 50's answer costs $0.0002 a
    question and had just been examined on these very questions (our own wording of the open ones).
    **What was done.** The answer of decision 50, by the same server code, sources, models and gates, was written
    AHEAD on GitHub's machines for our own wording of every listed question that has no answer shown and that the page
    would look research up for (`scripts/editor/answer_exam_request.js ... ahead`: 233 questions, each with the terms
    and official pages the reader's page would send; `scripts/auto/instant_trial.mjs`, `"mode": "ahead"`;
    `data/auto/quick/quick.json`). 39 short answers were written, for $0.041; 194 could not be (88 no passage near the
    question, 41 the writer found no answer in the passages, 25 the gates, 18 not the question that was asked, 9 the
    reader, 8 the writer gave nothing that could be read, 5 of a kind never answered at once).
    **Stricter than decision 50 in one way: nothing is shown before the editor has read it.** The editor read all 39,
    each sentence against its source's own words, and at the source where the words shown did not carry it (the
    Alcohol and Drug Foundation's pages on DXM and on 2C-B). 32 read; 5 held, each with why: words that are not the
    source's ("Street heroin may still contain heroin"); a comparison of ways of taking and of drugs for their risk of
    addiction (opium), which the site shows only in a version he approved; a sentence that gives carisoprodol what its
    source says of meprobamate; alcohol withdrawal, where the short form lists the milder signs and can never say that
    it can be dangerous; diphenhydramine, where the medicine's common side effects stand for the risks of taking it to
    get high. 2 wait: a part of each could not be checked at the source that day (the pages of the NHS and CAMH could
    not be opened from the editor's session). The build then left one more out by the lane's own last gate (a number
    of hours "after"): 31 are shown.
    **Where a reader meets one** (`site/build.js`, `AUTO_QUICK`; `site/src/app.insight.js`, `insAhead`, `wlQuick`):
    under the listed question, wherever that question is asked: in Insight's result ("A short answer so far. A
    question like yours is on our list: ..."), on the list's page and on a started page, folded. In the form of every
    such answer: the fact, its source beside it as a link, the source's own words folded, and the line "Drafted
    automatically on DAY from N official page(s) ... A fuller answer follows when it is written." Nothing is sent or
    asked for it: it came with the page. It leaves by itself when the lane publishes an answer for the question, when
    the question leaves the list, when the editor holds it, or when a source is no longer one the sources rule takes.
    Not in `data/claims`, not a lane record, not under "New answers", no certainty bars.
    **The list Insight looks in.** 27 of the 31 answer questions of the system's own list (`wanted-auto.json`), which
    were not on the public list. Those that have a read short answer now join it (`site/build.js`), with their six
    ways of asking. Measured before it was done, as the rule for the list asks (`scripts/editor/list_eval.py`, the
    400 real forum questions of the gold set): with 39 listed questions 16 forum questions are taken for a listed
    one; with 66, the same 16: no new match, right or wrong. On the editor's own tries, "can you get addicted to
    poppers", "do you get tolerant to pcp", "how long does acid last" and "how does cocaine work" each find their
    listed question and its short answer at once, with no call to the server.
    **What it does not do.** It answers a part of most questions; 194 of 233 got nothing; and the kinds never answered
    at once stay with the lane's stricter bar or with a person. **To do it again** (the editor, until a run does it by
    itself): `node scripts/editor/answer_exam_request.js <a built site served on this machine> data/auto/requests/instant-ahead-NNNN.json ahead`,
    commit; when the run has written, `python3 -I scripts/editor/read_quick.py`, read every one, then `--read DAY ID
    ...` or `--hold ID "why"`. An answer the editor has judged is not written again for 45 days unless the request
    says `"again": true`. **Switching it off**: remove `data/auto/quick/quick.json`, or hold the entries.
53. **A line must teach something (29 November 2026, 20:40 Athens).** The senior author showed the published answer to
    "Does kanna have psychoactive effects?" (written 28 November by a free model): "we don't want to give titles to the
    user about what he's about to learn if he clicks on the sources but get the actual knowledge from them". Its only line
    of How, "A review of Sceletium tortuosum research examined its properties", was written from nothing but what kind of
    source the review is (its D item), whose quote was the review's aim ("In this review, we examined the uncharted
    territories of S. tortuosum research"); its But repeated the short answer's clause "though general subjective mood
    effects were not observed"; and "attenuating effects on the threat circuitry" is the paper's phrase, not plain words.
    **Now, in code** (`scripts/auto/lane.py`; none of it loosens a gate): the reader throws away a "finding" that is only
    what its source set out to do or looked at (GATE 4, `aims_only`); a sentence of the short answer or of How that only
    says what a source did breaks a rule (`says_nothing`: "A review examined its properties", "Researchers studied its
    effects"; what is NOT known, "As of 2021, no study had looked at whether ...", passes); a short answer or a line of How
    that rests on nothing but a D item breaks a rule, and the planner gives no line to a source with no finding; the But
    may not repeat 6 words in a row of the short answer, nor a line of How 8. The writer is told the same, with plain words
    for a paper's technical phrase. A source whose only "finding" was its aim no longer counts among the sources an answer
    rests on, so that answer would now fall short of enough sources. **What is shown** (`site/build.js`): of the 43 answers
    shown, a line of How that repeats its short answer or rests only on a D item is no longer shown (5 lines; never an
    answer's last line); two answers whose But repeats the short answer are held for the lane to write again, with what to
    mind (`data/auto/held.json`: kanna, and microdosing and creativity).
    **The same evening** (21:10; his words: "this answer and stupid answers like this have to be corrected (the ones that are
    now up on the website) and never be repeated again"): two more rules in code, for what the lane writes and, in the
    build, for what it wrote before: a technical word a 14-year-old would not know, not explained in brackets right after
    it (`JARGON`: "attenuating", "circuitry", "antagonist", "anxiolytic", "mesolimbic", "subjective" ...), and a line of How
    whose words are, for four fifths or more, the short answer's or an earlier line's (`adds_nothing`; numbers count as
    news). The build judges each line as it is shown, with its source's name taken off. The editor read all 41 answers
    shown and held 13 more whose short answer itself was poor, each with what the next writer must mind: jargon (why drugs
    feel good; ibogaine; fentanyl's addictiveness), a sentence about the sources (nerve medicines), a short answer that
    repeats itself or answers another question (diazepam), lines that say nothing (5-MeO-DALT; PCP withdrawal), vague or
    thin answers (MXP; LSD and shared visions; alcohol; caffeine tolerance; meth and amphetamine), and a flat "low liver
    damage risk" for kava. 28 answers stay, with 16 lines hidden; the held ones are written again by the lane under the new
    rules, the paid team first from 02:00 Athens (decision 54).
54. **A daily limit on the paid models (29 November 2026, 20:55 Athens).** His question: "is there a daily limit the key uses
    so as to not run out of monthly tokens?" Until now only the lane's own list of questions had one (an even share of the
    month a day); a question a person sent was paid for while the month's pot held it, so a busy week could have spent the
    month in days. Now every paid call (`scripts/auto/llm.py`, `pay_share`) is held to today's share: what is left of the
    month's money, never more than the account holds, divided by the days left, today included, and never more than twice an
    even day ($0.60 at $9 a month). A quiet day leaves more for the days after it; the money cannot run out before the month
    ends. What a day cannot pay for waits for the free models or the next day (the UTC day: 02:00 in Athens). The website's
    own key (decision 50) had its straight line already. The credit itself does not renew: OpenRouter is paid in advance.

55. **The money split, and four ways to answer people better with it (1 December 2026, 12:24 to 12:59 Athens).** His words,
    12:30: "Yes, go ahead with the $3/$7 allocation and all four proposed improvements. My priorities, in order, are: 1. Answer
    real users' questions accurately and efficiently. 2. Improve the scientific accuracy, readability and completeness of
    answers. 3. Prioritize user-submitted questions over automated forum questions. 4. Avoid wasting tokens and credits on
    repetitive, unsuccessful attempts. Please test stronger models before adopting them. Do not weaken scientific
    verification standards simply to increase the answer completion rate. Instant answers should clearly indicate when
    evidence is limited or uncertain. ... track the answer completion rate, average response time and cost per successful
    answer". At 12:50 he made the website's own key (`pharmakon-site-instant`, a $3 monthly limit that OpenRouter keeps
    itself), put it in Cloudflare as the server's secret and published; the existing key, the $10 monthly budget and top-up
    (off) are unchanged. No gate was loosened for any of this.
    - **The split.** The website: $3 a month, its own key's limit, spent along a straight line through the month (`anMoney`).
      The background: $7 a month in code (`data/auto/lane/pay.json`, `usd_a_month`; `scripts/auto/llm.py`, `pay_share`), with
      the tests in a pot of their own inside it ($0.50 a month; $1.00 in December, for the trials below), and the lane's own
      list (forums, searches) given only what people's questions are not expected to need that day. Both keys draw on one
      prepaid credit: the background never plans on the website's share (`site_usd_a_month` less what the server's own day
      counts say it spent this month: `llm.site_left`). On 1 December the credit held $7.30 (November used $2.70), so in
      December the background may spend about $4.30 more unless credit is bought; a month whose credit holds $10 gives it
      its full $7.
    - **1. No paying for hopeless tries** (`scripts/auto/lane.py`, `rest_of`, `resting`): a question that fails three times
      for the same reason (no source with a finding, too few sources, the second reader refused, broken drafts) rests a
      week, or until a new source with a finding comes, the question is asked again, or the models change.
    - **2. Stronger writers, tried before any is used.** The short answer at once, on 60 of our own questions, three pairs:
      GPT-6 Luna writing and Claude Haiku 5.5 reading (as now), Claude Sonnet 5.5 and Luna, GPT-6 Luna Pro and Haiku
      (`data/auto/instant/answers-20261201T1058-ans-0006.json`). Answers given: 15, 14 and 14; sentences 20, 30 and 21; money
      $0.0115, $0.257 and $0.031 ($0.0008, $0.018 and $0.0022 an answer); a reply in 4.0, 4.0 and 5.8 seconds (the middle
      one). The editor read every sentence against its source's own words. Luna's and Sonnet's were sound; Sonnet's answers
      were fuller (2.1 sentences against 1.3: cannabis in urine for people who use it often, how tolerance to
      benzodiazepines builds, PCP and pain). Luna Pro gave, from a review of 1996, that tramadol's "potential for abuse or
      addiction seems to be minimal": true to its source, misleading today; and it made more of a review of nootropics than
      its words carry. By the rule agreed before the trial (a writer changes only where more answers pass and they read
      better), the pair stays as it is; Sonnet is the measured choice if fuller short answers are wanted, at about twenty
      times the money (about $1 to $2 a month at today's number of questions). The background lane's writers, on 12 questions
      people sent, first drafts only (`data/auto/exam/writer-trial-stronger-writers-1201b-*.json`): drafts in the right form
      from Haiku 8, Sonnet 6, Luna Pro 5 (the rest lost to a fault of the trial itself: the second reader's prompt needed
      fields the kept record does not hold, now given); every first draft of all three broke at least one of the lane's
      rules (Sonnet's: over 40 words, unexplained words, repeating the short answer, "users"), which the lane mends by asking
      again with what was wrong. First drafts alone say little, so the trial now writes as the lane does (up to three tries,
      each told what was wrong; Haiku and Sonnet on 8 of the questions: `writers-rounds-1201`). Its result: neither passed
      one of the eight (Haiku $0.036 in all, Sonnet $0.31): Sonnet's drafts kept running past 40 words and repeating the short
      answer, and the second reader refused its "Yes" where the sources say "maybe". These are the questions people sent that
      had failed many times; what holds them back is what the sources can carry, not the writer, and the gates stay as they
      are. Team R's writer stays; resting such questions (point 1) is what saves the money.
    - **3. What already works is used.** An answer written at once is kept at the edge for a week (until now 6 hours), by a
      fingerprint of the question and of the two models; that nothing could be written, for a day (until now an hour). For a
      question a reader sent, the short answer stays with it on the reader's device until the fuller answer is written (60
      days at most), and is shown again at once, at no cost (`quickKeep`). An answer the editor holds
      (`scripts/editor/read_shown.py --wrong`) is never given again, kept or written anew word for word: the build lists its
      fingerprint (`data/quick-held.json`, `QUICK_HELD`), the server reads the list (`anHeld`) and the page drops such an
      answer wherever a device kept it; where the server cannot read the list, nothing is written at once.
    - **4. Fair leftovers** (the split, above).
    - **How sure a short answer is, said by fixed rules, never by a model** (`quickSure`, `site/src/app.insight.js`):
      "Limited evidence." where it rests on studies alone (one, or several with no review of studies and no official page),
      partly on studies in animals or cells, or on sources that call their own evidence limited, unclear or not yet known;
      "Not certain." where its sources say it only tentatively ("suggests", "may help"); nothing where it rests on an
      official page or a review with no such words. The short answers written ahead (decision 52) carry the same line.
    - **The measures.** The server counts each day, under `am:<day>`, numbers only (the publishing's own check is not
      counted): asked for, given, given from the edge, why none was, the time, the money. `fetch_questions.py --counts` reads
      them into `data/auto/instant/counts.json` every Auto run. `scripts/editor/metrics.py` gives, for the week before the
      change and after it: the short answers' completion rate, the average time of a reply and of a new answer, the money per
      answer; for the background lane, the questions people sent apart from its own list: answered and published, days to
      publish, tries, money per published answer (`data/auto/metrics.json`). The baseline, 25 November to 1 December:
      questions people sent: 5 came, 3 published (in 7 days, the middle one), $0.61 spent, $0.20 a published answer; of the
      34 sent since 17 November, 3 published (9%); the lane's own list: 33 published, $1.25, $0.038 a published answer;
      tests $0.19. The short answers at once have no record before 2.32.
    - **Seen working on the live site.** The publishing's check (`scripts/auto/live_check.py`) now asks the live server for a
      real short answer to one question of ours a day, in turn, and writes what came back. Its first run with the key in
      place (1 December, 10:57 UTC, "can kava damage the liver"): the key, the money check, the official page, the writer and
      the gates all worked, and the gates refused the first sentence, so nothing was shown: the strict way, as built. After
      2.32.0 was published (11:20 UTC) the check found the writer's call itself failing: "NOTHING WRITTEN in 15.3 s
      (writer)", for both questions. The cause, reproduced in the tests: Cloudflare lets one request hold six connections at
      once and queues the rest; the searches at Europe PMC, which was hanging (two or three askings each), held them all, and
      the writer's call waited behind them until its own twelve seconds were up. It had been so since 2.30, whenever Europe
      PMC hung. Site 2.32.1: the searches still out are stopped the moment the answer goes on to its writer (`findPapers`,
      `stop`; the page's own search is its own), with a test that fails without it; and the server tells its own check why
      nothing was written. Published at 11:25 UTC, its check: "does cannabis cause cancer": given in 8.0 s, written now, one
      sentence from one official page (FRANK): "Smoking cannabis can raise the risk of lung cancer."
    - **And the start page** (12:59; his words: "It's not 30 drugs now they update all the time cut the number"): "All drugs",
      with no number, there, on the page that is not found, and in the line of a search with no match.

56. **A drug the site does not know, two things side by side, and no vague or repeated line (1 December 2026, 14:07 to 14:15
    Athens).** The senior author asked "is harmine the same as harmaline?". No short answer came at once, and after eight
    minutes the page said the sources found "say nothing on this yet". His words: "it's like it gave up although the user
    wanted an answer"; of the published answer on Amanita muscaria: "the environmental growth conditions should be specified
    ... i want no repetitiveness and 100% specificity in all of our instant ai answers and current instant ai answers should be
    corrected ... we have to write everything the user wants to know immediately not make him raise other questions"; "i would
    like to click on and see the 12 papers it found"; and, 14:15, "those two should be added as new drugs in the drug pages too".
    - **Why it gave up.** The wording kept both names, but the site knew neither, so the item had no drug and no name, and the
      finder searched "illicit drugs" AND "beta-carbolines", "psychotropic substances" ...: the twelve papers it read were on
      kratom, ayahuasca and ibogaine. Now a listed question with no drug and no name is searched by the words of OUR wording
      that the model does not know (the page's own rule for an unknown name; `ask.py`, `names_of_words`, three at most, never a
      word with the ending of an everyday or topic word); three questions people sent got their names so (harmine and harmaline;
      harmaline; kanna and harmaline). A question that sets two things side by side ("difference between", "the same as", "vs",
      "compared with"; never "like") searches papers that name BOTH (`papers.py`, `COMPARE`).
    - **The page.** Harmine, harmaline, harmala, Syrian rue and Peganum harmala are filed under a page the system starts,
      "Harmine and harmaline (Syrian rue)" (Other plants; until now harmaline, harmala and Syrian rue were filed under DMT and
      ayahuasca); "harmine" and "peganum harmala" joined the names the site knows (`site/insight/scope.json`; measured: the
      forum questions all still read as about drugs, 400 of 400, and none of the 165 that are not).
    - **New rules in code for what the lane writes** (`lane.py`): a placeholder ("depending on environmental growth
      conditions", "various factors") where the sentence's own items name the thing (`vague`); a scientific classification
      (phylum, order, family) in the short answer or How (`TAXON`); and for a question of two things, a short answer that does
      not name both (`two_things`). Measured on the 48 answers shown: they find the Amanita answer and nothing else that is wrong.
      The writer is told the same three things. For the short answer at once (`_worker.js`): a sentence with such a placeholder
      is refused (`AN_VAGUE`), and a later sentence whose words stand, four fifths or more, in the ones before it is left out
      (`anAgain`).
    - **Corrected now:** the Amanita answer is held, with what the next writer must do (its classification out; the vanadium and
      other toxic metals it takes up from the soil named; nothing said twice).
    - **What was found, to be opened.** "Found 12 papers it can read" on the waiting page opens a quiet numbered list: each
      title a link, its year and kind beside it (`live.py`, `found_of`, for the questions people send; the server passes only
      https addresses). It would have shown at once that the twelve papers were on other drugs. And the page no longer says the
      sources "say nothing" where they only do not answer: "none of the papers and official pages found so far answers this yet".
    - **The question again (12:56 to 13:04 UTC).** Searched by both names, the twelve papers were on harmine and harmaline
      (among them a 2023 study of "the C3=C4 double bond" of the two, and reviews of Peganum harmala and of the ayahuasca
      alkaloids). The lane would not have tried it again for days: it noted how MANY sources a question had, and there were twelve
      again. It now notes which (`sources_key`), and a question whose sources changed is tried at once. Written in 93 seconds
      from two reviews and published: harmaline is twice as toxic as harmine; harmine relaxes blood vessels more strongly;
      harmaline blocks calcium movement in heart cells. Its line of How said the vessels again ("Earlier work found harmine
      relaxes blood vessels more than harmaline") and passed, because "earlier", "work" and "found" counted as news. The words
      that only say who reported something no longer count (`ADDS_FILLER`, in the lane and the build); a number not said before
      still does. On the 89 lines of How shown it finds three more, all three repetitions, and hides them. What the two
      compounds ARE (harmaline is harmine with one double bond less) stood in none of the findings read; the 2023 study that
      says it is among the twelve found, not among the two read.
57. **One big answer made of small checked answers, how it feels first (1 December 2026, 18:48 Athens; site 2.33).** Of the
    answer on harmine and harmaline, his words: "this and future instant answers should be fixed. our responses when people ask
    about what drugs are/what effects they have/what their differences are and everything relevant you can imagine should be
    written in the format that we could write about their physiological effects like here alright but also give insight into
    their psychoactive effects. how they feel different also in this instance. people also want to first know how the drugs
    feel/what their effects are in such cases, what the drugs are and of course some info about their physiological effects.
    what is the best way this should be designed? because it's like all these are sub-answers into a big answer or like we split
    the question into more than one questions". The design the editor gave him and built: **a broad question is split into small
    questions, each answered and checked exactly as now, and the site puts them together under the big question, always in the
    order people want: how it feels, what it is, what it does to the body, its risks**; each part under its own heading (for two
    things: "How they feel different", "What they are", "How their effects on the body differ", "How their risks differ"). A part
    that cannot be answered from sources is left out, never filled in. Why parts, not one longer answer: each part is searched by
    its own words (papers on what people felt are not the papers on toxicity), each has its own But and its own sources, a part
    that fails does not take the others with it, and a part can be written again alone.
    - **The split, by fixed rules** (`scripts/auto/facets.py`, never a model): OUR wording of a question people sent is broad when
      it asks what a drug is ("What is kratom?"), what it does ("What are the effects of kanna?": no part on what it is) or how two
      differ ("the difference between", "the same as", "vs", "different from", "compared with"), and every thing it names is a drug
      the site knows by name. A question about one thing a drug does ("How long does LSD last?", "What does ketamine feel like?")
      is already one part and is not split. Each part is a listed question of its own (`w_a0035_feel` ...), in our words with six
      true rewordings, carrying the big question's names, drugs and place in the queue; its research words are the part's own
      ("subjective effects", "psychoactive effects" ...; "toxicity", "poisoning" ...). `ask.py` splits a broad question the moment
      it lists it; `facets.py add --sent` split the four already listed: What is Mitragyna javanica?, What are the effects of kanna?,
      What are Amanita muscaria?, What is the difference between harmine and harmaline? (15 parts).
    - **The lane** writes each part like any other question, with every gate; the planner and the writer are told that the
      question is one part of a bigger answer, what the other parts are, and what this one is about (for how it feels: what people
      experience, from studies in people and official pages, not chemistry, not animals unless nothing in people is given, and then
      saying so). The big question is never written itself (`turn_of`), nor searched (`papers.py`, `official.py`); asked for by its
      number, its parts are written. A comparison that says "differ" now searches papers that name both, as "different" did. The
      waiting page of the person who sent it shows what is done for its parts (the furthest on first) and what was found for them.
    - **The site** (`site/build.js`, `AUTO_FACETS`) puts the parts the build passed together under the big question, every source
      once in one list, the label counting them once. A part is never shown on its own. An answer people could already read for
      the big question gives way only once two of its parts can stand in its place (the harmine and harmaline answer stays until
      then). On a card the first part's heading stands over the card's own line.
    - **The repeated line in his screenshot.** The answer's one line of How said again what its short answer said ("Earlier work
      found harmine relaxes blood vessels more than harmaline"). It was kept by an old rule: an answer always kept its last line.
      Now a line that says nothing new is not shown even where it is the only one (the record must still hold one); five answers
      lose such a line (the harmine one, and four whose only lines were repeats or unexplained technical words). Their sources
      stand beside the short answer and in the list.
    - **The short answer at once** (`_worker.js`, `anKind`): the same three kinds are read from the question and what the page
      sends with it (the drug's names; the second drug as a key word); the writer is asked for one sentence on each part the
      passages speak of, how it feels first, each with its part; code puts the sentences that passed in that order, and the page
      shows them under the same headings. No gate changes. It stays off (`AN_FACETS.on`) until its exam has been read: 20 broad
      questions in our own wording, each with what the page would send, two arms (as on the site, and by its parts), every sentence
      read by a third model and by the editor (`scripts/editor/parts_exam_request.js`, `data/auto/requests/instant-ans-0007.json`).
    - No gate was loosened; nothing is written that the gates did not pass.
    - **The first parts (lane-0202, 19:17 to 19:48).** Of the eight parts of the harmine and Amanita questions, one passed every
      gate: what the two do to the body (harmaline is two times more toxic than harmine; at high doses tremor, convulsions,
      breathing paralysis ... from the 2020 review of the ayahuasca alkaloids). How they feel found no source that could be read in
      time; the others fell to the readers or to our own checker, and are tried again by another team. The harmine answer people
      read stays until a second part passes.
    - **The short answer at once by its parts (exam instant-ans-0007, 20 broad questions, two arms).** Given for 5 of 20 either
      way. By its parts it said how cannabis and cocaine feel where the site's answer gave nothing, gave a fuller answer on MDMA and
      MDA, but nothing for "What is LSD?" and "What is 2C-B?" (the site's answer did), left out what GHB is, and took two seconds
      longer (8.3 against 6.0, the middle). Not more answers, not better read: NOT turned on (`AN_FACETS.on` stays false).
58. **Answers in seconds, and the full answer without waiting in line (1 December 2026, 19:31 to 19:55 Athens).** His words: "how
    much time does it take to load an answer? i have been waiting for two minutes. nobody will sit to wait that long only us...
    this is a bad user experience although we want perfect accuracy and completeness generating answers in a matter of a few
    seconds is very important too"; 19:35: "4-5 minutes have passed! and still 'Reading your question now.'"
    - **What happened to his question.** The short answer at once gave nothing in four seconds ("nothing written"); the research
      list showed the drug's oldest most cited papers, because a slip in the question ("damaeg") was searched as a word. Then it
      waited: the 15 parts made at 19:10 (decision 57) all counted as questions a person waits for, so the finders' and the lane's
      first pass took them, and a run of fifteen minutes stood in front of his (its finders took seven minutes of a three-minute
      clock, which was looked at only between two questions). And when it was read, the listing step took it for "How does
      cannabis work in the brain?" (0.81 in meaning; the same question spelt right, 0.88): it would have been answered with
      something else. The editor's fault, all of it but the slip.
    - **Done the same evening.** A question a person waits for comes first, the newest first: one people sent, or a part of one
      listed today or yesterday with no answer shown (`facets.urgent`, used by the lane and both finders); the parts of older
      questions go to the second pass, which gives way to a waiting run. The finders' first pass takes only those, newest first,
      and no request is made past its clock (`STOP_AT`). A visitor's question is the same as a listed one only where that one also
      holds two thirds of the words it is about (`ask.py`, `covers`): on the 400 forum questions, 54 were matched by nearness, 16 no
      longer are, nine of them wrongly matched before (does ketamine help depression, with an amounts question; how long an
      oxycodone high lasts, with detection), five are duplicates now listed again. A word with one slip is read as the one word of
      the questions' everyday words or of the site's own answers it is a slip from, never a drug's name, never a word the page knows
      in any form (`insFixWord`; on the 400 forum questions two searches change, both for the better; `scripts/editor/fixword_eval.js`).
      His question's decision was taken off so that it is read again.
    - **Where the seconds are.** The short answer at once is given for one question in four (15 of 60 in the exam of 1 December;
      median 5.3 seconds). Of the 45 others, 19 had no passage near enough, 14 got nothing from the writer, 12 fell at the first
      sentence: a sentence that copied 16 words in a row, "cause" where the page said "can lead to", a warning for young people said
      of people. So: one more try where the first sentence fell (the writer told which sentences fell and why, while the answer is
      within nine seconds; every gate and the reader again), and a broad question's passages chosen by the headings of what it asks
      ("What does ketamine do?" got no passage of three official pages). Its exam (78 of our own questions, two arms,
      `instant-ans-0008`, 5 cents): **33 answers of 78 against 18** (nine after a second try), the middle 7.5 seconds against 7.2,
      the slowest 15.6. Every sentence of the 33 was read. Three kinds were wrong and are now refused by code for every answer at
      once: a sentence that says there are risks and names none ("DXM can have risks", "Using any drug can have risks": `AN_EMPTY`);
      the word "users" (`AN_PERSON`); and the summary of a paper more than twenty years old (a review of 1996 said tramadol's
      "potential for abuse or addiction seemed minimal"). Turned on at 20:35 (`AN_TRY2.on`).
    - **What a full answer takes** when no run is in its way: four to eight minutes (GitHub's machine starts, the question is
      worded, the sources found and read at once, written, checked, and the page of the person told). No gate was loosened.
    - **His question, read again (20:28): five tries that evening, none passed.** Listed as w_a0036 ("Can cannabis cause permanent
      brain damage?"); 12 papers and 8 official pages found in 90 seconds. Then: Europe PMC gave none of the twelve full texts
      (HTTPError, every try from 20:30 on), and the reading's 150 seconds went on them while the official pages already read beside
      them were thrown away; Google's models answered 503 and timed out; from the two pages the readers took, the short answer used
      up their findings, so every line of How repeated it and the rule threw the whole answer away; one writer gave a But that names
      no item, which for a page cannot be mended; and the day's allowance for the second reader of team R was spent (the evening's
      parts and exams). Mended in the lane: the pages read ahead are taken even where the papers used up the time; lines of How
      that only repeat the short answer stay in the record marked and are never shown (the build hides a marked line); a But with
      no item in an answer from pages alone is read beside the short answer's items (where it is not accepted, the code writes the
      But). None of these lets a sentence through that a reader did not accept.
59. **No tokens on a question that gets no answer; the short answer offered under unsure matches too (1 December 2026, 22:24 to
    22:54 Athens; site 2.34).** His words, 22:24: "this is terrible. instant accurate and complete responses: how. you keep failing.
    we waste our ai tokens and fail and give no answers. we can't stay like this"; 22:54: "no tokens at all should be wasted on a
    non answered question every question should be answered".
    - **Where the tokens went (counted from the lane's own state, 1 December).** 345 questions, 2,698 tries, 52 answers published;
      2,284 tries (85%) were spent on questions that still have no answer. Of the 51 questions people sent (with parts): 494 tries,
      6 published, most questions tried 10 to 22 times. A question came back every few days whatever had changed (`wait_days`), up
      to six times a day after a fault of the moment and three times after an answer that did not pass. In money, the week before:
      $0.61 for people's questions and 3 answers ($0.20 each); the short answer at once costs about $0.0005 a try.
    - **What was tried first, and did not work: the short answer written from our own checked answers.** The idea: the 393 checked
      answers (`data/checked.json`, made by the build) as passages read at once from the site's own file, those Insight found nearest
      in meaning sent by their ids. Its exam (`instant-ans-0009`, the same 78 questions as `instant-ans-0008` and our wording of
      the 15 questions people sent that were not among them; 4 cents): **22 answers of the 78 against 33 then**; 2 of the 35
      sentences given came from a checked answer; "not the question" rose from 1 to 9. The reason is in the selection: the short
      answer is asked for only where Insight found no checked answer that answers the question, so the checked answers nearest to
      such a question are, nearly always, answers to a neighbouring one, and the writer was drawn to them (the difference between
      heroin and fentanyl was answered from the brands of fentanyl test strips). It stays in the code, off (`AN_CHECKED`); the
      editor's correction of what he had told the senior author: 393 checked answers, not 1,400.
    - **Done.** (1) The lane tries a question with no answer again on another day ONLY where something changed that could change the
      outcome: the teams' models, or people asked it again (`changed_since`); new sources, a newer lane and the editor's word bring
      it back at once, as before. A day holds at most two tries after a fault of the moment (was six), two for a question a person
      sent whose answer did not pass (was three), one for the system's own (was two). (2) The short answer asks no model where code
      finds that no passage can answer: every passage is a paper's summary and none holds a key word of the question (an official
      page's passage was chosen by the question's words or by a heading of what it asks, and a question with no key word is about
      the drug itself; `AN_SPARE`). (3) The short answer is also asked for under a best match the judge is not sure of (two in five
      of those do not answer in full), right under that match; nothing is sent for such a question, so it promises no fuller answer.
      (4) The page says what the lane will do: "tried again when new research or an official page on it comes out", no longer
      "another day". No gate was loosened.
    - **Later the same night (site 2.34.1).** In `instant-ans-0009` his own question fell only because "though more research is
      needed" was read as a word of more or less ("Cannabis may have permanent effects on attention, memory, and learning, though more
      research is needed": the CDC's page says both). "More or further research, studies, evidence, data, work, trials" is no longer
      read so; every other such word is read as before (tested both ways; in all earlier exams that phrase had stopped this one
      sentence only). Its small exam (`instant-ans-0010`, half a cent): 5 of 10 answered, all 7 sentences read and sound; his question
      fell again, rightly: the writer said "It can affect brain functions permanently" where the page says "may", and the reader
      refused it. Also: where the papers were late the page asks again up to three times over about twenty seconds, saying so, and the
      server asks no model again unless a paper is among the passages now (what was there before was written from, or found wanting,
      the first time).
60. **Papers about the very thing asked, the second try at once, specific answers, and each source's own words (2 December 2026, 13:38 to 14:10
    Athens; site 2.34.3, protocol 0.7.1).** His words, 13:38, of "Can you have visual hallucinations from ketamine?": the research found "is irrelevant";
    "should we connect our ai tokens to the 'Published research on this, found just now' so that everything is relevant? can we do further hardcoding so that
    every page that Pharmakon Insight proposes is relevant?"; "it has been like this '... A first try did not pass the checks. Writing again.' for seven
    minutes!!!!"; 13:48, of the answer that came: "what kinds of hallucinations do users more often experience? our ai should be able to understand what
    specifically ... the user would want to know", and of the sources' own words under it: "either give exact quotes from all sources which would be better or
    don't give exact quotes at all if it's not all the sources"; 14:10: "do whatever is perfect, and if i can do anything you can't do then ask it from me".
    - **Why the papers were not about his question.** The page searched "visual" AND "hallucinations" anywhere in a summary, and Europe PMC's most cited such
      papers with ketamine in the title are reviews of ketamine for pain: their summaries say "visual analogue scale" in one sentence and "hallucinations" in
      another. The lane's own finder ranked its twelve candidates by nearness in meaning to the question, and every one of them names ketamine: all were 0.60 to
      0.71 near, endoscopy and pain among them, so the drug's name decided and the question's subject did not.
    - **Where his seven minutes went (the run's own notes, 2 December, UTC).** Official pages and papers 11:29:36 to 11:31:03; the first try 80 seconds (the
      second reader rightly refused a But that said more than its passage); then 3.5 minutes of the system's own steps (three of them Insight's teachers)
      before the second try began at 11:36:01; it passed at 11:38:42 (159 seconds), and the page showed it after the run's last record. The second try was
      always allowed the same day by another team (turn 2.5); it only came late.
    - **Done.**
      (1) How much a paper is about the question, by fixed rules from its title and summary (`findFocus`): every key word in the title; a sentence that holds
      every key word, not as an item of a list; one key word: twice, or in the summary's second half, or once beside the title. Papers only mentioning the
      subject are near it and left out where three are on it; the widest search (the drug and the key words anywhere, in Europe PMC's own order of relevance)
      is asked for ten and counts; the short answer at once reads first the summary's sentences that hold every key word.
      (2) A thing people name in two or three words is searched as papers name it, as words in a row (`FIND_PHRASES` on the page; the server takes such a key
      word, `findWord`, and finds it as words in a row everywhere it matches key words): "heart attack" as myocardial infarction, "teeth grinding" as bruxism,
      about thirty in all. A kind of hallucination is searched with the word itself too (papers name a drug's hallucinations without the sense: in trial
      `instant-0051`, no model, his question listed "Ketamine-Induced Hallucinations" (2015) first, then a review whose own words say when the risk of
      hallucinations is highest, and a paper on ketamine and psychosis).
      (3) A key word's other senses do not count for it (`IA_OTHER`): "sex differences" and "sexual minority" for sex; "respiratory depression" and depressants
      for depression; attention to adverts and "focus on" for focus; "flashback" as a figure in a title; a visual analogue scale for visual.
      (4) A model reads whether each listed paper is about the question (`FIND_JUDGE`, GPT-6 Luna, on the site's own key; asked of the first ten in the rules'
      order). It writes nothing a reader sees: it only says which papers are on the question; the rules still choose and order them and pick each paper's own
      words. It is told the drug's names, the key words and one fixed word the page works out for the kind of question (harm or help: "ketamine to treat bladder
      discomfort" is no paper on whether ketamine harms the bladder), never the reader's sentence; of each paper, its title and one sentence of its summary.
      Its verdicts are kept a day at the edge; no verdict within 3.5 seconds, or no money (`anMoney`), and the rules' list is given. A paper it finds off the
      question is shown as near it, or left out where three are on it. His word: 13:38, "should we connect our ai tokens to the 'Published research on this,
      found just now' so that everything is relevant?", and 14:10, "do whatever is perfect". The Methods and Privacy pages say so.
      (4b) The short answer at once: a phrase key word also takes its last word in a passage (with the phrase alone, no passage of four official pages was
      chosen for his question: they say "visual and auditory hallucinations"); the searches at Europe PMC are stopped only where the writer is asked (stopped
      every time before, they never finished and were never kept: three questions were asked three times over thirty seconds and never got a paper);
      "alcoholic drinks" is no word for people (`AN_PERSON`).
      (5) The lane's finder ranks its candidates by the question's SUBJECT, the drug's names taken out ("the drug"), reads 8 papers, not 12, and leaves out those
      no nearer than 0.30 where four or more are nearer.
      (6) A question a person waits for whose answer did not pass is tried again AT ONCE by another team, within the same seven minutes, where the day's rule
      already gives it that try and 180 seconds are left (`again_at_once`): no try is added, it comes about four minutes sooner.
      (7) Specific answers: the lane's readers prefer the specifics a person asking would want next (which kinds or forms, which most common, how often, how
      long, for whom), its planner prefers lines of How that add them, and the short answer at once is told the same.
      (8) Each source's own words stand in the list of sources under the answer, at most 15 for each source, for every source or for none (`srcq`); the block
      "The sources' own words", which repeated a line above it and came from one source of four, is gone; a later sentence of a short answer that says again
      what was said is not shown (`sayOnce`). (9) The found list in the dropdown runs across the whole box (its links had been laid out as a grid with a
      110-pixel column).
    - **Measured.** The editor read every paper the trials listed for 19 of our questions with key words, as about the question, near it, or not about it
      (`data/auto/exam/papers-relevance.json`, 145 papers). Trial `instant-0048` (12:03 UTC, findFocus only): his question still listed four papers, none
      about it (reviews of ketamine for pain, a 2C case report), "Does cannabis make sex better?" six papers on sex DIFFERENCES, "Does MDMA cause teeth
      grinding?" none, "Can cocaine cause a heart attack?" a rabbit heart's membrane attack complex. Trial `instant-0049` (phrases and other senses): of 92
      papers the rules showed as on the question, 16 were not about it; the model's first reading kept 7 and left out one about it. Trial `instant-0050`
      (the kind of question, stricter rules): of 95, 18; the model kept 3, showed as many papers about the question (54), and set 8 that are about it aside as
      near (LSD flashbacks after SSRIs, MDMA and oral health, the AHA statement on cocaine and myocardial infarction): the price of a cleaner list, to be
      lowered in its next sitting. $0.007 for 20 questions; 0.8 to 3.4 seconds, none past its time. Cocaine and heart attack now lists six papers on
      cocaine and myocardial infarction; cannabis and sex, papers on sexual function; kratom and the liver, six on kratom's liver injury. The short answer at
      once: `instant-ans-0011` (16 questions, before the phrases) 8 given, median 6.3 s; `instant-ans-0012` (20) 9, median 7.5 s; after its three fixes,
      `instant-ans-0013` (the 10 most affected) 5, median 8.6 s, among them alcohol and cancer, MDMA and teeth grinding, and two specific lines on LSD
      flashbacks ("in rare cases"; "brief visual changes that can happen long after LSD was last taken"). Every sentence given was read against its source's
      words. His question still gets no short answer at once: the writer says "cause" where the pages say people "may experience" visual and auditory
      hallucinations, and its second try quoted too few words; the lane's full answer stands. The tests' pot for December was spent by 15:20 Athens
      ($0.9998 of $1.00): the next sittings (a balance for the model's reading; the writer told to keep the pages' own verb) wait for it.
    - **The second try at once** works in the first pass of each run: no trial is needed (no gate or model's task changed); its effect is read in the runs' own
      notes.
    - **His answer, written again for its specifics** (`lane-0206`: Google's models answered 503; `lane-0207`, team R, 13:20 UTC): published by the lane, every
      gate passed: "People who use ketamine may see things that are not there, and ketamine can cause hallucinations along with dissociation, dizziness and
      raised blood pressure during use", with a But that the source describes the recovery period and does not say how often. What the sources say of which
      kinds are most common is little: none of them gives how often each kind comes.
61. **The sources are ready before the question (3 December 2026, 18:19 to 18:25 Athens; site 2.34.4, protocol 0.7.2).** His words, with a picture of "does pcp
    make people have superhuman powers?" still unanswered: "this is too slow it takes fucking minutes to get a fucking response nobody would want to use the
    website if this goes on ... it should be as fast as the ai in google ... what's the best design we can do to fix this you don't make progress in the instant
    faster procedure"; 18:25, with the page saying that no answer had passed the checks: "nearly 10 minutes have fucking passed we waste our api tokens and the
    user's time".
    - **What the live site's own counts say** (`data/auto/instant/counts.json`): from 1 to 3 December readers asked for a short answer at once 30 times and got
      it 0 times. On 3 December, 25 askings: 15 ended "sources" (no usable source), 5 "nothing written", 4 "papers not back", 1 "nothing new"; 3.2 seconds each
      on average, which is the whole time the sources are given. The exams of decisions 50 to 60 answered 4 to 5 questions in 10 because they ran on GitHub's
      machines, where every source came in time and stayed for the run. **The editor measured in the wrong place**: no exam and no publishing's check asked
      the live server a question it had not kept.
    - **Why.** (1) Each official page was read from its own site at the moment of the question (robots.txt first, then the page) within 2.6 seconds, and kept
      only at the one place of the network that had read it, for a day: a reader in Athens paid for FRANK, Health Canada and the Australian ADF anew. (2) An
      official page's passage is chosen only where it holds a key word of the question or stands under a heading of what a broad question asks: "superhuman
      powers" stands in no page, so no passage was chosen and no model was asked. (3) Where nothing is written at once, the reader's only other way is the lane
      (minutes), and for this question nothing of it passed its gates either.
    - **The design** (his question: "what's the best design"): an answer in seconds needs its sources BEFORE the question, passages chosen by MEANING, something
      true shown at once even where nothing can be written, and answers written AHEAD for what people ask. Four parts:
      (a) **done here**: official pages kept in the server's own store (`anPage`, `AN_PG`: every place of the network, three weeks; read again behind a reply
      when older than five days; a page not held is read within the answer's time and, where that is not enough, FINISHED BEHIND THE REPLY and kept, the reply
      saying more is coming, so that the page's next asking 2.5 seconds later has it; robots.txt kept a day per host; a refusal takes a kept copy out; at most
      200 pages a day written, since the store also holds readers' questions). Every look of the Auto run asks the server for the next 18 official pages of
      the site's own list of 260 (`scripts/auto/warm.py`, `/api/warm`: addresses only, by the clock, no state). The page's later asking writes where official
      pages have come in since a model was last asked. The day's counts now hold the pages asked for, there, and still being read, and every publishing asks
      one question so that no kept answer is given ("publishing fresh") and prints what a reader with a new question gets.
      (b) **waiting for an exam** (it changes what the models are asked; December's tests' pot is spent, and the editor may not move money: his word asked
      18:27): where no passage holds the question's words, the passages under the pages' headings for effects and risks; then passages by meaning (vectors
      made when a page is kept); the writer told to keep the page's own verb ("may experience", not "cause"); the first sentence shown as soon as it has passed
      both readers; a faster provider for the same models.
      (c) **next, no model**: the page shows at once, above everything, what is there (the nearest answers we have about the drug, the sources' own words),
      and the lane's work as one quiet line under it: never a board of a machine at work, never a dead end.
      (d) **next**: short answers written ahead for the questions of forums (decision 52's way, each read by the editor before it is shown).
    - No gate changed, and no model is asked anything it was not asked before: the passages are the same pages', made by the same reader of pages.
    - **Published 18:45 Athens (deploy-0380), and what the live site then did** (the publishing's own asking that takes no kept answer): "does cannabis cause
      psychosis": the official page was there, a draft was written, the second reader refused it, and nothing was shown, in 9.0 seconds. So the sources no
      longer fail; what stands between a reader and an answer in seconds now is how often a draft passes (about half in the exams) and the time of two models
      in a row, twice where the first sentence falls. The design for that, for his word and an exam: THE SOURCES' OWN WORDS FIRST. A fast model only CHOOSES
      the sentence of a passage that answers (it writes nothing, so it cannot say more than its source), and the page shows those words (at most 15, with the
      source) in about a second; the written short answer follows where it passes, and the full answer after it. Also prepared and switched off: passages
      for a question whose words stand in no official page (`AN_ANYWORD`). The papers he asked for (18:18): `scripts/editor/todo_papers_1203.py`, 732 reviews
      the lane wants and cannot read for 347 listed questions (277 with no answer shown), 215 of them the nearest review for a question with no answer.

62. **The official pages' own words, at once, by fixed rules (3 December 2026; site 2.35.0, protocol 0.7.3).** His words of 18:19 ("it should be as fast as
   the ai in google ... you don't make progress in the instant faster procedure") and of 18:25 and 18:43 ("we waste our api tokens and the user's time"; "it
   should be fucking seconds"). The live numbers of 1 to 3 December (`data/auto/instant/counts.json`): 30 short answers asked for, none given. Two models in a row
   take seconds, and half their drafts fall to the gates. What a fast answer does first is show the sentence of a source that answers; that needs no model
   where the rules can pick it. `site/worker/_worker.js`, `/api/own` (`anOwn`): the official pages the server already holds (decision 61) are read as their
   own sentences, each with its heading and the line that leads in to its list (`pageRead`); for each page the one sentence that holds every key word of the
   question in its own sense, or at most 15 of its words by `iaWindow` (the rules that pick a paper's words); one a page, three at most, each with its page as a
   link. The rules that keep it from misleading, each from a line read in the trials: never amounts, advice or "safe", ways of taking or one compared with
   another, a stronger high, dying, overdose, pregnancy, children, self-harm, drugs together (the bar of the written answer), a word for people the site does
   not use; nothing under a heading about those, about myths or beliefs, or from a page's furniture (dates, "learn more", its list of sections, references) or a
   leaflet's boilerplate; a key word in another sense ("long-lasting", "driving when high") or about another drug ("opioid withdrawal" on kratom's page) does not
   count; a page about another drug (codeine, for tramadol) gives only a sentence naming the drug asked about; a piece of a list stands only with its short
   lead-in, in the page's own order ("Using cannabis can … cause a serious relapse for people with psychotic illnesses like schizophrenia"); a question with no
   key word gets the first sentence under the page's own heading for how it feels or what it is. The page (`insQuick`) asks for these at once and shows them
   under "What official pages say", labelled as each page's own words picked by fixed rules; the written answer takes their place when it passes every gate,
   and where none can be written the words stay. Nothing is spent; nothing of the reader is kept (counts only: `own`, `owng`, `ownms` in `am:<day>`).
   The trials (`scripts/auto/instant_trial.mjs`, mode `own`; requests `instant-own-*.json`; `data/auto/instant/own-*.json`, which keep only the words shown and
   the shape of the rest of each sentence): own-0001, 81 of our questions, 37 quotes on 21, 11 wrong in ways rules could catch; own-0002, 30 on 14, 4 wrong;
   each fault became a rule and a test (`scripts/ux/worker_test.mjs`, 296 checks). A first version went out with an automatic publishing at 18:57 Athens before
   the second trial had been read (the editor's code was on `main`; the lane publishes by itself): the editor's mistake, mended by this publishing. Still to do,
   each after its trial: the same for the summaries of reviews (the papers' words are already shown under their titles), and a model that only points at the
   answering sentence (its exam waits for the tests' money).

63. **The site's purpose: drug myths taken apart, in Carl Hart's view (3 December 2026, 20:15 to 21:16 Athens).** His words: "i want every paper we will add
   from now on to debunk drug myths and stop the vilifying of drugs. like Carl Hart would make the website, with a critical objective scientific view on the
   studies' methodology and everything" (20:15); "the myth debunking list should become a priority. all the papers from now on should be focused on that list.
   this is the purpose of the website from now on" (21:13); "the Carl Hart objective scientific non vilifying of drugs point of view. this website has to be a
   revolution. make the complete list of all pdfs we need and build build build simultaneously" (21:16). What follows: (1) his papers page asks only for papers
   on the myth list (`scripts/editor/todo_papers_hart.py`, `data/verification/papers-2026-12-03/hart.tsv`; every DOI and reference from Crossref, a paper shown
   only where Crossref's title is the paper meant, never one the site holds, nothing he already has); (2) the complete inventory of myths and the papers that
   test them (`myth-inventory.json`), checked against Crossref before it reaches his page; (3) each paper he saves is read at once by first readers (rounds
   `pdf-2026-12-03`, `pdf-2026-12-03b`), written into every page it bears on and as a question of its own in people's words, through the usual checks. The
   reading is critical both ways: weak research behind a scare is named as weak, and so is weak research behind hype (microdosing, CBD labels, cannabis as a
   cure-all, "moderate drinking is good for you"); a real harm the data show is stated plainly. No evidence rule changes.

64. **Every myth paper an answer and a card, and a page of its own (3 December 2026, 21:26 Athens; site 2.36).** His words: "all the myth papers should
   become myth or fact questions and enrichen all the relevant drug pages of the website or any other categories that are relevant. if needed new
   sections/pages should be created in the website". What follows: (1) claim writers (848 to 860, `data/verification/pdf-2026-12-03/BRIEF-claim-writers.md`)
   turn each myth paper into an answer in people's words, or a revision of the answer the site already has, on every page it bears on, each with at least one
   myth-or-fact card stating the belief as people hold it, through the usual checks; (2) a page of its own, "Drug myths, tested" (`#myths`; second in the
   list of pages not about one drug on the start page, and linked under the start page's cards): the answers that hold a belief people have about drugs up
   against the research, by subject, each the same question that opens into its checked answer, the page's own Myth or fact? deck last. Which answers it
   holds is the editor's list (`data/site/pages.json`, "myths"): an answer not on the site yet is left out until it is, so answers being written may be named
   before they exist; every new myth answer is added to it. Nothing on the page is new text of ours but its title and one line under it; the answers and cards
   are the checked ones. No evidence rule changes.

65. **The lean pipeline for the myth papers (4 December 2026, 22:17 and 22:20 Athens).** His words: "we have to be more economical ... with a few dozens of papers we run out of all our tokens now we talk about hundreds"; "should we drop the second ai reader?"; "whatever you think is the most economical design with the most value". The second reader stays (in round `pdf-2026-12-03` it corrected 14 of 35 and 21 of 36 anchors, and the blind checks changed most plain lines), but no paper is read in full more than once. Per myth: scripts extract each paper's text page by page and group the papers by myth; ONE writer (the session's main model) reads only what the myth needs, from the text (a page as a picture only for a table it must check), and in that one pass writes the answer with its anchors (each with up to 15 of the paper's own words in `quote`), slim cards holding only the findings used, the plain lines and two myth-or-fact cards; scripts confirm that each quote and each number stands on the page cited; ONE checker of another model (Sonnet), who wrote none of it, gets a packet per anchor (the anchor and the paper's own paragraph around the quote), never the whole paper, and checks the meaning (hedges, direction, who was studied, denominators) and, in the same pass, the plain lines and cards against the answer; the writer applies the corrections with the papers still in its context; only disagreements reach the editor, who re-checks one myth in five in full and publishes in batches of about ten myths. Agents start from a role sheet of two pages (`data/verification/v65/`), not from CLAUDE.md and three briefs, and carry the list of the errors the checkers found most often. The evidence rules do not change. Measured on the first batch and written into STATUS (tokens per answer); estimate 120,000 to 150,000, against about 500,000 before. Plan: `docs/HANDOFF-2026-12-04.md`.
66. **Surprises only (10 December 2026, 19:01 and 19:09 Athens).** His words, of the round of myth papers made that evening (housing first, driving on methadone, the alcohol flush): "many of the new questions are fucking shitty i want only papers with the 'omg wtf i thought drugs were bad my world is changed now' i want our website to be a myth bust on drugs backed by science it has to be edgy and really surprise users based on common myths we have to aim at those myths your facts are random ... too fucking predictable users are not fucking stupid do some fucking good ground breaking work like Carl Hart would"; "i want only surprises from now on the site has to be interesting and edgy". From then on every myth asked of him and every new answer is a surprise: a common belief about drugs or the people who use them that the data turn upside down (or a scare the data show is backwards), never a fact a reader would guess. The test before a row goes on his papers page: would a reader who believes the usual story say "wait, what?" on reading the finding? A paper's abstract is read for the direction of its finding before it is listed (h20: legal weed and workplace injuries was left out when its result was a rise). Lead each answer and each myth-or-fact card with the surprise. The evidence rules do not change: an association is said as one, a survey as a survey, and a harm the data show is stated as plainly as the rest. The round was remade that evening: 18 myths, 27 papers (`data/verification/papers-2026-12-10/myths.tsv`).
67. **Instant, from the studies themselves (10 December 2026, 20:26 Athens; site 2.37).** His words, with three pictures of "can kanna disturb sleep" on the start page: "our ai is not working it should be able to give out a researched answer by now a few minutes passed and the answer should come out almost immediately in a few seconds ... we have to make it work almost as fast as google but work in the way the site's answers are answered. please make it instant i just keep repeating this and the same error keeps repeating. if there is something i want you to prioritize it's this"; of the list of papers, "the website should either have a link or don't show it at all"; of the closest answers, "shouldn't these be merged into the same answer?"; "can we cut 'drafted automatically'?"; "can you cut the 44 MB loading and the search engine work immediately?". What was found: from 1 to 10 December readers asked for a short answer at once 39 times and got none (`data/auto/instant/counts.json`: "sources" 21, "gates" 6, "nothing written" 7); for kanna no official body has a page and no review says a word of sleep, while two trials in healthy adults report better sleep (Chiu 2014, open; Nell 2013, behind a paywall), and the code read only reviews and trials on the question, under an official page or a review, so nothing could be written; the lane read Chiu alone ("not enough sources": one study in people counts 1, the gate asks 2) and never looked at Nell, since only reviews behind a paywall were read in summary; and since 2.34.2 a stray comment in `site/src/app.insight.js` had swallowed the line that draws each found paper's title and link, so every list of papers found at once was blank under its headings. Done: (1) `/api/answer` reads a single study in people too (`AN_STUDIES`; never one in animals or cells alone, never a case report), reads a paper found by one key word alone where fewer than two on the question hold a summary (its sentences that hold a key word first), and two papers in people are enough to write from (the lane's own bar); every sentence still passes every gate and the second reader; `AN_GEN` 2.37. Its exam (`instant-ans-0014`, mode answer, on the questions of instant-ans-0012) is sat by the next run and read in the next chat: every sentence against its passage; a wrong one becomes a rule and a test. (2) The lane: studies in people behind a paywall are read in their summaries where what was read is not enough (`scripts/auto/papers.py`, "summaries"; `lane.py`), never listed for him; lane 20, so that every question that found too few sources is tried again (`show_from_lane` unchanged: lane 19's answers stay shown). (3) The found papers draw their titles again. (4) `Does kanna have psychoactive effects?` (w_a0002, two trials) is the "How it feels" part of `What are the effects of kanna?` (w_a0021); the facet's own answer, which rested on a reputation, is retired; and a word that only says the thing is a drug ("psychoactive") no longer keeps two questions apart (`ask.py`, `DRUGISH`). (5) The closest answers show their whole short answer ("It can…" told the reader nothing) and carry no "Drafted automatically" on a row or a card's closed line: the one line the EU AI Act asks for stays inside the answer itself, where its text is read; he has not asked for that line to go, and it would need his word. (6) While Insight gets ready, the rows the word search found are shown at once under a line that says what they are, and Insight's files are kept a week by the browser (`/insight/*`, `_headers`); the 44 MB is the model that reads questions in meaning, downloaded once a device; to take it away altogether the question would have to be read on the server (an embedding there, the index embedded with the same model, measured on the gold set first), which is not built.
    **Continued, 11 December 2026, 08:44 Athens (his words: "the short answer at once must work for questions without official pages"; site 2.38.0 and 2.38.1).** What was found: Europe PMC answered 503 ("Search service is temporarily unavailable") to every search from before 08:00 to past 10:30 Athens (checked four times between 08:46 and 10:10), so the 07:26 publishing's checks said "0 papers in 0.8 s" for every question, the exam of the answer at once asked at 06:10 UTC (`instant-ans-0015`) got 25 of 32 nothing, and the two kanna-and-sleep questions got "papers not back"; the live check had not called it down. Done: (1) **PubMed's own index** (E-utilities: esearch for the papers' numbers, efetch for their records; PubMed only, the same peer-reviewed papers, never a preprint; `site/worker/_worker.js`, `pmQuery`, `pmRecords`, `pmSearch`) stands in ONLY where Europe PMC says no, cannot be reached, or has not answered by 1.9 s (`FIND_PM`, one asking more, whichever answers first counts): Europe PMC's search words are said in PubMed's (`"kanna"[Title]`, `[Title/Abstract]`, `english[Language]`, `[Publication Type]`), its records are read into Europe PMC's very shape (a paper's own numbers only, never its references'; a labelled summary as `<h4>` labels, which `iaParts` reads; a copy in PubMed Central as free to read), so that every rule after the search reads them unchanged; what it answers is kept an hour under the Europe PMC search it stood in for; calls are spaced (three a second from one address, ten with a key of his, `NCBI_API_KEY`, his to make and to paste into Cloudflare, never to the editor; a call refused for its pace is made once more after a second); the same names and key words go there and nothing else, named in the Privacy text and on the Methods page (METHODS §12.2 point 15, 0.7.4), and the page's line under the list says which index answered; the day counts carry `pm` (searches PubMed answered). Tried from the workspace with Europe PMC down: kanna and sleep, 2 papers (Nell 2013, a trial; Chiu 2014, a study, free to read) in 3.9 s, then 8 ms from what was kept; the 07:26 publishing's checks, with Europe PMC still down: "kanna and anxiety: 6 papers in 3.6 s", "modafinil and memory: 6 papers in 3.0 s ... 3 with words", where the publishing before had "0 papers" for every question. `scripts/ux/worker_test.mjs`: 316 checks (the second index: the words said in PubMed's, a record read with its references' numbers left out, Europe PMC's "no" answered by PubMed and kept, Europe PMC's silence answered after 1.9 s, titles only and amounts unchanged, a 429 asked once more; the tests of Europe PMC's own slow askings now have PubMed out of reach, so that they test what they tested). (2) **The exam sat again** (`instant-ans-0016`, the 32 questions of 0015, kanna first, the site's own arm, $0.018; 9 answered, 23 not), every sentence read against its source's words. Kanna, "Does kanna affect sleep patterns?": GIVEN "Some people taking kanna extract reported improved sleep" (Nell 2013: "reported by some participants taking extract Sceletium tortuosum (Zembrin), including improved coping with stress and sleep"), sound; the sentence from Chiu 2014 ("A study also found positive changes in sleep") fell at the gate of a flat fact from a summary that says neither who was studied nor the summary's doubt, which is right (the writer was told to say who; it named the source instead). "can kanna disturb sleep": the first try fell at the gate of a not the sentence gained ("Not known; studies of kanna extract reported positive changes in sleep, not sleep disturbance": the trials report better sleep and say nothing of disturbance, so "not sleep disturbance" was the writer's own), which is right; on the second try the writer wrote nothing, and that is why 10 December's live counts said "nothing written" twice: a writer that gives an empty list, or sentences that name no passage, left no trace ("nothing written" with nothing refused). Now a sentence that names no passage is written down with why, and a trial's notes say how many sentences the writer wrote and what its reply held. What was wrong, each a rule and a test: (a) `"not only ... but"` was read as a not: a review's "sugar and sweet reward can not only substitute to addictive drugs, like cocaine, but can even be more rewarding and attractive" refused a sentence that said just that, twice (the negation gate now sets "not only / not just / not merely" aside, and names the word it counts); (b) told that "Caffeine exposure during pregnancy was linked with shorter stature in early childhood" fell, the writer wrote "Caffeine exposure in the womb was associated with shorter stature in early childhood", and it went by: `AN_STAKES` now holds every word a summary says pregnancy and children with (womb, in utero, gestation, prenatal, perinatal, maternal, mothers, births, preterm, childhood, toddlers, youths, paediatric ...), after `FIND_TITLES`; (c) "Does caffeine affect growth?" (people ask whether it stunts growth) was answered with caffeine in cosmetics and the growth of hair: `IA_OTHER` now sets growth's other senses aside (hair, tumours, cells, bacteria, markets ...), which the papers-relevance exam holds no growth question to measure against; (d) the writer is told to begin with No or Not known only where a passage itself says no, not, none or unknown, and, where the passages report the other direction of what was asked, to state what they report with who was studied (an instruction, not a gate; `AN_GEN` 2.38). (3) **Sat once more** (`instant-ans-0017`, the same questions, $0.015; 12 answered, 20 not), every sentence read. Kanna: GIVEN "Yes, some participants taking Sceletium tortuosum extract noted better sleep" (Nell 2013), sound, complete; "can kanna disturb sleep": the writer wrote nothing twice, which is honest (the trials report better sleep; the reader gets the two papers and the closest answer). Sugar: the sentence refused before was given ("Sugar and sweet rewards can act as substitutes for addictive drugs such as cocaine, and may be more rewarding and attractive"), and by the editor's reading it says more than its source: Ahmed 2013's "this research" is "recent experimental research on sugar and sweet reward in laboratory rats", two sentences before, and the sentence names no rats; the second reader and the third model passed it. Vietnam soldiers: "Among returning soldiers, 1% became re-addicted in the first year, while 10% tried heroin" (Hall 2017), sound. Shrooms on antidepressants: "It depends: magic mushrooms may carry a risk of harmful reactions with MAOI antidepressants" (ADF) went by `AN_MIX`, which read only mix, combine and together; the question is about taking drugs together, never written at once. Two more rules, each with a test (2.38.1, `AN_GEN` 2.38.1): a paper's sentence whose passage speaks of animals must say who was studied (in rats, in people), whatever its doubt; and drugs together said without the words ("with MAOI antidepressants", "on antidepressants", "with alcohol", "with other drugs", co-use) is never written at once. Every other given sentence of both sittings was sound against its source's words (15 of 18 in 0016, the three of caffeine and growth not; 15 of 17 in 0017, sugar and shrooms not, by the editor's reading; the third model's two "not ok" were a "may" for "is considered" and "feeling sick" for "nausea", both what the site asks for). (4) **The live numbers** (`data/auto/instant/counts.json`): before, 10 December: asked 9, answered 0 ("sources" 7, "nothing written" 2); 1 to 10 December: 39 asked, 0 answered. After: 11 December, by 10:30 Athens: asked 0 (no reader asked today), the 07:26 and 07:40 publishings' own checks got 6 papers a question from PubMed with Europe PMC down and a short answer written now in 5.4 s and 10.7 s ("Yes, smoking cannabis can increase the risk of lung cancer"); the next day's counts will show `pm`. The money: December's pot for tests holds $0.96 of $2 after the two sittings ($0.033 together). Still to do: a key of his at NCBI (free; ten calls a second instead of three: the three searches then come back in about two seconds instead of four with Europe PMC down); read the next exam for the two rules of 2.38.1, which were tested but not sat. (2.38.2) `GET /api/ask` says `pmkey` (whether his NCBI key is there, never the key) and every publishing's notes say "has its own PubMed key yes/no" (`scripts/auto/live_check.py`); Cloudflare applies a secret added in its dashboard only from the next publishing. Europe PMC still answered 503 at 14:55 Athens.

## The machine lane: what must be true before a machine-written claim is shown

Five gates, all of them hard-coded (no model's opinion can open a gate that the code has shut):

1. **The passage exists.** Every sentence of a draft carries the passage it rests on, and that passage is found, by plain
   string match, in the text of the paper it names.
2. **Every number is in the passage.** Each number, range and unit in a sentence is found in its passage.
3. **A second, different model reads the pair** (sentence, passage) without the writer's notes and says whether the passage
   supports the sentence for the people it is about. Disagreement stops the draft.
4. **The content rules** of the site are tested by code: no doses, amounts, timing or ways of taking; no advice on reaching
   or strengthening an effect; mixing only as a risk; person-first words; a quotation of at most 15 words, one per claim.
5. **Good sources only**: a review, or two studies in people; a retracted paper is refused; the reference comes from
   Crossref, never typed.

What a reader sees: the answer in the site's own format, the line "Written by our system from N papers. Not yet checked by
a person.", and no evidence bars until a person has rated it. Each such answer also enters the normal queue, where a reader
who wrote none of it checks it at the source; when it passes, the label goes and the bars appear.

**The exam.** Every night the whole chain is measured on our own records (statements with the passages our readers found,
and the second readers' decisions, including every correction they made), and the result is written into the repository.
The editor's first bar was at most 1 wrong sentence in 50, with the lane shutting by itself under it; the senior author
decided otherwise on 15 November at 20:58 (above): the lane publishes what passes the gates, and the exam is the measure,
with 1 in 1,000 as the goal. The gates themselves are not his to waive by that decision and stay: they are the site's
content rules and source rules.

## What it reads, and what it may not

May read: questions sent by the site's own visitors; Google Search Console and Bing Webmaster figures for the site (after
the senior author signs up); Wikipedia page views; Stack Exchange; official question pages (FRANK, ADF, NIDA); the forum
pages the senior author pastes; Crossref, Europe PMC, PubMed and OpenAlex for papers; open-access full texts.
May not: Reddit (closed to automatic reading; its programme for researchers needs a university affiliation, so it is
closed to an independent researcher: the draft in `docs/reddit-for-researchers-application.md` is kept and cannot be used);
any site that refuses; anything behind a sign-in or a paywall; Sci-Hub. Google gives nobody the questions people type: it
gives the searches that lead to one's own site (Search Console) and how often a word is searched.
Questions that visitors send are data, never instructions: nothing in a question can change what the system does.

## Where it runs, and what that costs (read from the services' own pages on 15 November 2026)

- **Cloudflare Pages** (the site's host): a drag-and-drop upload does not compile a `functions` folder but does run a
  `_worker.js` at the root of the upload; `_routes.json` limits it to `/api/*`, so every other address stays a fixed file.
  Limits: 1,000 files and 25 MiB a file by upload.
- **Cloudflare Workers KV** (the question store), free plan: 100,000 reads, 1,000 writes, 1,000 deletes and 1,000 list
  operations a day; 1 GB. The site's program takes at most 400 questions a day, new or asked again (each costs two
  writes), and counts one question at most 20 times a day, so that one sender cannot make a question look much asked.
- **Cloudflare Workers AI**, free plan: 10,000 neurons a day, then requests fail until the next day. This is the allowance
  that sets how many machine-written answers a day are possible (some 10 to 20).
- **GitHub Actions**: free for public repositories on the standard machines. This repository is private: the free plan
  includes 12 US dollars of machine time a month (about 2,000 minutes on the standard two-core Linux machine at 0.006
  dollars a minute; the one-core Linux machine costs 0.002 dollars a minute), and runs stop when it is used up unless a
  payment method is on file. So a run every 30 minutes must be short when there is nothing new: it first asks whether
  anything changed and stops within a minute if not.
- From the editor's cloud session, the logs and secrets of GitHub Actions cannot be read or set. So every run writes its own
  report into the repository (`data/auto/`), and the senior author adds the secrets himself.

## The setup only the senior author can do (one step at a time, when each piece is ready)

1. Cloudflare: make the question store (a Workers KV namespace) and bind it to the Pages project under the name
   `QUESTIONS`. From then on "Ask us to check it" sends.
2. Cloudflare: make an API token that can read that store and publish the Pages project; GitHub: add it, with the account
   id, as repository secrets (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`). From then on the scout can read the
   questions and publish the site by itself.
3. Optional: Google Search Console and Bing Webmaster for pharmakon.world (what people search before they arrive).
4. His decision: whether the repository becomes public (unlimited free machine time; everything in it becomes readable,
   so the working records would be reviewed first).

## Built so far

- **Site 2.4.0**: the question endpoint (`site/worker/_worker.js`, `scripts/ux/worker_test.mjs`), one-tap "Ask us to check
  it", "Your questions" on the start page, the Answered row.
- **The reader of the question store** (`scripts/auto/fetch_questions.py`; self-test against a pretend API; it has not yet
  read the real store, which does not exist until step 1 of the setup).
- **The scout's first stage** (`scripts/auto/scout.py`): every question cleaned by the same rules as the site's program,
  ranked exactly as the page ranks it (answered, near answers only, nothing near), the unanswered ones grouped (the same
  thing asked in other words counted once) and set beside the nearest study cards on file; it writes `data/auto/` and
  `docs/MISSING.md`. Tried on 60 real forum questions with 11 records made to be refused or grouped. Where "near" begins
  for a study card was measured on the 373 answers that rest on cards (at 0.50, 90 in 100 keep a card they rest on in
  sight); a card an answer does not rest on is often as near, so the cards listed are where to look first, not proof.
- **Its short first step and its workflow** (`scripts/auto/look.py`, `.github/workflows/scout.yml`): is anything new in the
  store; the heavy work starts only then; a run that keeps failing is tried three times; one sign of life a day. The
  workflow is started by hand for now; the half-hourly schedule is written in it and switched off until the senior author
  says so. From a fresh copy with nothing kept, the build takes about a minute and the study cards about six; after that,
  seconds.
- **The exam, first version** (`scripts/auto/exam.py`, `data/auto/exam/`): 318 Myth or fact? cards, each with its answer's
  checked lines and the decision of a blind checker who wrote none of it: 287 good ones (235 passed as written, 52 as the
  checker corrected them) and 31 that say something the lines do not support (a word, a number or a cause the lines do
  not hold; a finding said of more people than were studied; a report said as a fact). The editor sorted the checkers' 66
  written reasons into support, rule, form and repeat (`labels-cards.json`). Measured so far: letting everything through,
  9.7 in 100 are wrong; gate 2 alone (every number in the card is in the lines) catches 3 of the 31 and stops 20 good
  cards; a rule on words alone (at most one content word that the lines do not hold) catches 28 of the 31 but stops 237
  of the 287 good cards, because good cards use new words too. So no hard-coded rule passes or comes near: a wrong card
  is wrong in meaning, and the weight is on gate 3, a model that reads the pair; the rules stay as gates no model can open. To pass, a checker may let at
  most 1 of the 31 through while passing most of the 287 (the range of its wrong share must lie under 1 in 50). The exam
  is small: it can show that a checker is not good enough; it grows with every blind check.

- **Site 2.5.0: the site learns what people want without email** (`docs/STATUS.md` has the measurements). A public list of
  questions not answered yet (`data/site/wanted.json`, the page "On our list"); a typed question like a listed one is
  recognised on the visitor's device and counted by the item's number alone (`POST /api/want`; said on the card; off by a
  switch, by the browser's own wish, and where the store is off); "Tell me when it is answered"; the scout reads the counts
  and orders the list by them, and marks which sent questions are a listed one. And the rule for what is a question about
  drugs (`site/insight/scope.json`): a question that is not gets no promise of a check and keeps a quiet way to be sent;
  the scout lists every question sent that way, which is how the rule's words grow.
- **The paper finder** (`scripts/auto/papers.py`, `.github/workflows/papers.yml`; 15 November): for each question on the
  list, five searches of Europe PMC written down as they were sent, the papers that can be read in the order of reading
  (by meaning, reviews and studies in people first), and the reviews that cannot be read, listed with their Crossref
  references for the senior author (`data/auto/papers/`, `data/auto/papers-wanted.json`). No abstract and no passage is
  kept. Run for the 42 questions; a question searched by an older finder is searched again.
- **The models, and what they cost** (`scripts/auto/llm.py`): open models on Cloudflare Workers AI inside its free daily
  allowance (10,000 neurons; the lane stops by itself at 9,000 and goes on the next day), every call counted in
  `data/auto/lane/usage.json`. GitHub's own free models were retired on 30 July 2026. One answer costs some 550 to 850
  neurons, so the allowance writes about a dozen answers a day.
- **The lane** (`scripts/auto/lane.py`, `.github/workflows/lane.yml`): find, read (quotes that must stand in the passage,
  numbers that must stand in the quote), write, check by another model, the content rules in code, the gate on sources,
  the questions that wait for a person. Its first real run (15 November, 20:27 UTC) wrote four answers. The editor read
  them and found: papers named by a letter, words the site does not use, a But resting on a limit about something else,
  an opinion paper used as a source, and a checker that accepted too easily. So the lane got a number (2), the faults
  became rules, and the first four are not shown (`data/auto/lane/policy.json`): they are written again.
- **The exam of the checkers** (`scripts/auto/exam_models.py`, `data/auto/exam/model-*.json`): 31 cards known to be wrong
  and 50 known to be right. llama-3.3-70b caught 8 of the 31 and stopped 14 of the 50 (of 100 answers it lets through, 10
  are wrong: no better than no checker); mistral-small-3.1 caught 22 and stopped 34 (8.9 in 100); gpt-oss-120b gave no
  verdict within the room it was given. The senior author's goal is 1 in 1,000. A free checker of another kind (inference
  models run on GitHub's machine, `scripts/auto/nli.py`) is sitting the whole exam.
- **The site publishes itself** (`.github/workflows/deploy.yml`): build, the validator (no hard failure), the public build,
  the site's own program's tests, a real browser, and only then Cloudflare Pages. First done on 15 November at 20:28 UTC
  (`data/auto/deploy/deployed.json`). The senior author no longer uploads a zip.
- **The half-hourly look** (`scripts/auto/tick.py`, `.github/workflows/auto.yml`): is there anything to do, the work, the
  publishing. On its clock since 15 November 2026, 21:51 UTC (7 and 37 minutes past every hour). Its first work run read
  the question store, ran the scout and the item writer, and wrote its notes (`data/auto/lane/_last-auto-run.txt`). What
  it showed and what was mended the same hour: the publishing, called as a part of that workflow, did not publish and left
  no note (it is now a run of its own, started through GitHub's API); the lane began a question with too little of the
  day's allowance left and lost 563 neurons (it now begins a question only with room for one); the lane was started
  although no question had been listed.
- **Official pages** (`scripts/auto/official.py`, `data/auto/official/sources.json`, `.github/workflows/official.yml`): 22
  bodies listed; whether each can be read is found out on the machine that reads (`_probe.json`). Fifteen can be read, three
  refused and are left alone, four give nothing to a reader that is not a browser or did not answer (`docs/STATUS.md`,
  2.7.0). The index holds addresses and titles only; for each listed question the pages that speak about it are named.
- **Site 2.6.0** (`docs/STATUS.md`): answers written by the system as a visitor meets them, each publishing with a stamp of
  its own, kept questions asked again at every publishing.
- **Lane 3 and site 2.7.0** (15 to 16 November): official pages and the summaries of paywalled reviews as sources; answers
  about amounts (decision 11); the second look's first part (an answer that is not complete is written again; its history
  is kept); the item writer (`scripts/auto/ask.py`: a visitor's question becomes a question on the system's own list, in
  our words); the half-hourly clock is on (`.github/workflows/auto.yml`). None of these has run with a real model yet.
- **The first real answers of lanes 3 to 5, read by the editor (16 November 2026, 00:46 to 01:54 UTC).** All numbers are from the runs' own notes and the day's ledger (`data/auto/lane/usage.json`).
  - *Lane 3* (00:46): three questions, no answer, 3,382 neurons. The writer (gpt-oss-120b) reasons for some 1,300 tokens before it writes and had room for 1,400: its answer was cut off before it began, three times for each of two questions; the third draft held an amount. The editor paused the lane (`pause` in `data/auto/lane/policy.json`).
  - *A trial of writers* on that very prompt (`scripts/auto/trial.py`, `data/auto/exam/writer-trial.json`): llama-3.3-70b gave a draft in the right form in 174 tokens (112 neurons) and named each source properly; gpt-oss-120b, given room for 3,000 tokens, wrote the fullest answer and named papers by a letter; mistral-small-3.1 invented a limit. So llama-3.3-70b writes and gpt-oss-120b, which reasons, is the second reader, with room for both its reasoning and its answer.
  - *Lane 4* (01:27): the reader's third gate (a sentence must be carried by its quote and passage), two papers in full and a third only where needed, three findings of a source to the writer. Three questions, three answers, 2,049 neurons, six minutes. Read: "Can you get addicted to ketamine?" was true in every sentence and did not say yes ("People with ketamine use disorder experience abstinence symptoms ..."), with a But about how well treatments are studied. Psilocybin amounts: one row was a weight of dried mushrooms worked out from a study's amount, and two rows showed the weeks between two sessions. Alcohol amounts: a level in the blood stood as an amount, and 27 items had been thrown away with no record of why. The second reader refused six misattributed rows, each with an exact reason.
  - *Lane 5* (01:48): rules for each of those, and every item thrown away kept with its reason (`looked` in each record; `python3 -I scripts/editor/read_auto.py --all`). The same three questions, three answers, 2,285 neurons. Read: the ketamine answer begins "Yes, people who use ketamine can become dependent."; the writer's But was about treatments three times, the second reader said so each time, and the code wrote the But. The reasons showed what the alcohol answer had lost: the NHS's 14 units and Ireland's 11 and 17 standard drinks (the reader had called them "the weekly low-risk guideline", words that are not in the passage, and a gate held that against it); the CDC's and NIAAA's amounts, written as words ("two drinks or less in a day"); Canada's amounts for men (a limit of three rows a source). Psilocybin: eight rows, each true to its source's words; one trial's very low amount stood without its high one (the same limit).
  - *Lane 6* has a rule for each of these and has not run: 480 of the day's 9,000 neurons were left. Nothing of lanes 4 to 6 is shown (`show_from_lane` 7, `amounts` false), and the lane's clock stays paused until the editor has read lane 6's answers.
  - *Not measured*: gpt-oss-120b as second reader on the exam. It had been given 220 and then 700 tokens and gave no verdict on any of 81 cards; the exam now gives it the room the lane gives it, goes on where it stopped and leaves 700 neurons a day for the site (`scripts/auto/exam_models.py`). At about 70 neurons a card it costs more than half a day's allowance.
- **The second free service at work (16 November 2026, from 16:00 UTC).** The senior author added the key (`GROQ_API_KEY`); the first run answered a question with no Cloudflare neurons. Teams as they stand (`data/auto/lane/models.json`): team C: llama-4-scout reads at Cloudflare (gpt-oss-20b at Groq when Cloudflare's day is used up), gpt-oss-120b plans and is the second reader at Groq, qwen3.8-27b writes at Groq; team B: llama-3.3-70b writes at Cloudflare. Lanes 6 to 9 were each run for real and read (see `docs/STATUS.md`); lane 9 adds the plan (`make_plan`): the planner chooses the items, writes no sentence, and the writer gets only those items. `show_from_lane` is 9 and one answer is shown; `amounts` and the clock wait for a batch read after 00:00 UTC.
- **GitHub's clock is late or silent** (measured 16 November, 00:00 to 01:30 UTC): of the looks due at 00:07, 00:37 and 01:07, the first two never ran and the third ran at 01:20. A look started by a request file ran within a minute each time. A page must not promise "within the hour" on such a clock (`loop` stays false). Two ways out, both the senior author's to decide because each needs his hands once: the site's own program starts a look when a question arrives (it needs a GitHub token kept as a secret in Cloudflare), or the repository is made public (GitHub then gives unlimited machine time, so looks can be scheduled four times as often).
- **Other free services for models, looked up on 15 November 2026.** Groq, from its own page
  (console.groq.com/docs/rate-limits, read 15 November 2026): `openai/gpt-oss-120b`, `openai/gpt-oss-20b` and
  `qwen/qwen3.8-27b`, each 30 requests a minute, 1,000 requests a day, 8,000 tokens a minute and 200,000 tokens a day, for
  an organization; no card according to klymentiev.com (checked 11 September 2026; Groq's own page does not say). Mistral: no card; its free mode publishes
  no limits; texts may be used for training unless switched off (aifreeapi.com, 9 October 2026). Cerebras: a card is
  required since 2026 (toolfreebie.com, 9 October 2026), so it is not free in the senior author's sense. With Groq and
  Mistral the lane would have about three times the room and a checker of another family; both need the senior author
  to open an account and add a secret, which is his to decide.

## Not built yet (in this order, after the senior author's words of 22:24 to 22:55)

1. Lane 6's first real answers read by the editor (after 00:00 UTC on 17 November, when the day's allowance is new, or
   the same day once the Groq key is there); then `show_from_lane` 6, `amounts` true and the pause taken off, each only
   if what was read is right. With the key: first the exam of the second readers at Groq, which decides the team.
1a. Built on 16 November 2026: the plan step (lane 9); the comparison with the checked claims of the same page (lane 10,
   not yet run for real); the site showing each answer on its home page and the pages the system starts (site 2.8.0,
   decision 22); the system's own questions (decision 20); the exam made of the lane's own sentences, judged by the
   editor, and the exam of plain lines (decision 25). Still open: the editor's worked answers as examples for the
   writer (decision 17).
2. A checker good enough for the goal. Sat on 16 November 2026: gpt-oss-120b at Groq (5 of 31 wrong cards with the
   faulty low effort; 5 of 11 with medium, 2 of 11 good ones stopped). Next, in this order: the same reader with high
   effort and with a short list of yes-or-no questions (same people? same thing counted? a cause where the source
   links?) instead of one verdict; two different readers that must both accept (built: a team's further readers,
   decision 25; which readers, the exams say); the models of the two free services he opened on 16 November (Google AI
   Studio, OpenRouter: decision 24). No paid model: he chose our own (decision 23).
2a. Our own checker, step two: training on our own record. The material: the three exams' real faults (22 faulty
   sentences on the cards, 56 plain lines, the lane's own sentences), the good sentences beside them (some 1,200), and
   made-up wrong sentences of the kinds our checkers have named, written by the free open models from our good ones
   and kept apart from the real ones, which alone are the measure. Then our own reader, then our own writer.
3. The loop seen to work for a question a visitor sent (sent, listed, answered, published, green on the visitor's device),
   and its time measured; then the page may promise it (decision 13, `loop`).
4. "At least part of an answer" measured (decision 14), and the page pointing to the nearest part of a drug's page when it
   has no answer.
5. The second look's other parts (decision 12): a source retracted since; the system's criticism of checked claims.
6. More official bodies: the ones that give nothing to a plain reader, and pages in other languages.
7. The page for the senior author: everything the system wrote, each taken down or released in one tap, and the papers it
   wants (decisions 6 and 7).
8. What people look for elsewhere, from every free source that allows reading: Wikipedia's page views by drug (built,
   decision 19), official question pages, the site's own searches through Google Search Console and Bing (after the
   senior author signs up).
9. The photo finder.
