#!/usr/bin/env python3
"""trial.py: writers tried on a real prompt of the lane (docs/AUTOMATION.md).

On 16 November 2026 the first real run of lane 3 wrote no answer: twice the writer's reply held no JSON in three tries, at
1,000 neurons a question. This file asks the same thing of several models and settings, once each, on the very items the
readers had kept for one question (data/auto/answers/au_<id>.json), and writes down for each: whether a draft in the
right form came back, how the reply ended, how many tokens it took, how long the model reasoned before it wrote, what it
cost, and the draft itself, so that the editor can read the writers side by side. Nothing is published by it.

    python3 -I scripts/auto/trial.py [au_w_0001]
"""
import sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import llm, lane

TRIALS = [("@cf/openai/gpt-oss-120b", 1400, None, "as the lane asked it on 16 November"),
          ("@cf/openai/gpt-oss-120b", 1400, {"reasoning_effort": "low"}, "asked to reason little"),
          ("@cf/openai/gpt-oss-120b", 3000, None, "with twice the room"),
          ("@cf/meta/llama-3.3-70b-instruct-fp8-fast", 900, None, ""),
          ("@cf/mistralai/mistral-small-3.1-24b-instruct", 900, None, "")]


def main(aid, trials=None, out_name="writer-trial.json", rounds=1):
    trials = trials or TRIALS
    a = json.load(open(ROOT / "data" / "auto" / "answers" / (aid + ".json"), encoding="utf-8"))
    sources = [s for s in a["sources"] if s.get("findings")]
    for s in sources: s["findings"] = s["findings"][:3]; s["limits"] = s["limits"][:1]            # the lane's next form: three findings and one limit of each source
    labels = {}
    # (1 December 2026) each label as the lane gives it (lane.py, GATE 6): the source's name, title, reference and year, and the passage (the kept record has
    # no full text, so the passage is the label's own words). Without them the second reader's prompt could not be made (KeyError: 'paper'), and half the
    # trial of stronger writers on 1 December was lost to it
    name = lambda s: (f"{s.get('name') or s.get('ref') or 'an official page'}: {s.get('title') or ''}" if s.get("read") == "page" else f"{s.get('title') or ''} ({s.get('year') or 'n.d.'})")
    more = lambda s, x: dict(x, paper=name(s), title=s.get("title") or "", ref=(s.get("ref") or {}).get("id") if isinstance(s.get("ref"), dict) else s.get("ref"), year=s.get("year"),
                             passage_text=x.get("passage_text") or (x.get("passage") if isinstance(x.get("passage"), str) else "") or x.get("quote") or "")
    for s in sources:
        if s.get("design"): labels["D" + s["tag"]] = more(s, s["design"])
        for x in s["findings"] + s["limits"]: labels[x["id"]] = more(s, x)
    prompt = lane.writer_prompt(a["question"], sources, lane.examples(), "")
    out = {"_note": "Made by scripts/auto/trial.py: several writers on the same real prompt, once each. Drafts are for the editor's reading; none is published.", "answer": aid, "question": a["question"],
           "prompt_chars": len(prompt), "trials": []}
    for tr in trials:
        model, room, extra, note = tr[:4]; checker = tr[4] if len(tr) > 4 else None       # (1 December 2026) a second reader of another family, as in the lane
        paid = lambda: float(llm._pay_ledger(llm.ledger(), "openrouter").get("usd") or 0)
        before = llm.ledger()["neurons"]; usd0 = paid(); row = {"model": model, "room": room, "extra": extra, "note": note, "checker": checker}
        try:
            # (1 December 2026) as the lane does it: up to `rounds` tries, each after the first told what was wrong with the one before (the form, a rule
            # broken, a second reader who did not accept a part); a trial of first drafts alone said nothing of what the lane would publish
            fix, row["attempts"] = "", []
            for attempt in range(max(1, rounds)):
                ask = lane.writer_prompt(a["question"], sources, lane.examples(), fix)
                raw = llm.chat(model, [{"role": "system", "content": lane.WRITER_SYS}, {"role": "user", "content": ask}], room, extra=extra)
                draft, why = lane.draft_of(llm.as_json(raw), labels)
                at = {"try": attempt + 1, "ok": bool(draft), "why": why}; row["attempts"].append(at)
                row.update({"ok": bool(draft), "why": why, "last": dict(llm.LAST), "neurons": round(llm.ledger()["neurons"] - before, 1)})
                if not draft: row["starts"] = raw[:160]; fix = "the form was wrong: " + why; continue
                row["draft"] = at["draft"] = [{"part": p["part"], "text": p["text"], "uses": p["uses"]} for p in draft["parts"]]; row["complete"], row["missing"] = draft["complete"], draft["missing"]
                bad = lane.rules(draft["parts"], labels, [s["year"] for s in sources if s.get("year")])
                row["rules"] = at["rules"] = [f"{p}: {w}" for p, w in bad]; row.pop("checked", None)
                if bad: fix = "; ".join(f"in {p}: {w}" + (" (write \u201cpeople who use it\u201d, with the drug's name where it helps, even where the source says \u201cusers\u201d)" if "not person-first" in w else "") for p, w in bad); continue
                if not checker: at["passed"] = True; break
                whole = {}
                try:
                    vs = lane.check(llm.chat, checker, draft["parts"], labels, question=a["question"], whole=whole)
                    row["checked"] = at["checked"] = {"all": all(v[0] for v in vs), "verdicts": [[bool(v[0]), str(v[1] or "")[:200]] for v in vs], "answers": whole.get("answers"), "but_fits": whole.get("but_fits")}
                except (llm.Budget, llm.Unavailable, llm.Late) as e: row["checked"] = at["checked"] = {"error": str(e)[:200]}; break
                refused = [(p["part"], str(v[1] or "")[:160]) for p, v in zip(draft["parts"], vs) if not v[0]]
                if not refused and whole.get("answers") is not False: at["passed"] = True; break
                fix = "a second reader did not accept " + ("; ".join(f"{p} ({w})" for p, w in refused) if refused else "that the short answer answers the question") + ". Say only what the items say, answer the question itself, and let the But be a limit of that answer."
            row["passed"] = any(x.get("passed") for x in row["attempts"]); row["tries_used"] = len(row["attempts"])
        except (llm.Budget, llm.Unavailable) as e: row.update({"ok": False, "why": str(e)[:300]})
        except Exception as e: row.update({"ok": False, "why": "the trial itself failed: " + type(e).__name__ + ": " + str(e)[:240]})     # (1 December 2026: one failure lost a whole trial; now it is a row)
        row["usd"] = round(paid() - usd0, 6)
        out["trials"].append(row); print("trial:", aid, model, room, extra or "", "a draft" if row.get("ok") else "NO draft (" + str(row.get("why"))[:80] + ")", "| rules broken:", len(row.get("rules") or []), "| second reader:", (row.get("checked") or {}).get("all"), "| passed:", row.get("passed"), "in", row.get("tries_used"), "| $", row["usd"], flush=True)
        json.dump(out, open(ROOT / "data" / "auto" / "exam" / out_name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)      # written after every writer, so that what was paid for is kept


def from_requests():
    """(26 November 2026) data/auto/requests/trial-*.json: {"answers": ["au_w_..."], "models": [[model, room, extra or null, note, second reader or nothing], ...], "name": "...", "rounds": 3}: the
    writers named are tried on the very items kept for each answer, once each; written to data/auto/exam/writer-trial-<name>-<answer>.json. Nothing is published.
    Without a request file: the trials above, as before."""
    llm.TRYING = True; llm.FOR = "exam"   # a paid OpenRouter writer may be tried before any team may use it; its spending is an exam's
    fs = sorted((ROOT / "data" / "auto" / "requests").glob("trial-*.json"))
    if not fs: return main(sys.argv[1] if len(sys.argv) > 1 else "au_w_0001")
    for f in fs:
        try: r = json.load(open(f, encoding="utf-8"))
        except ValueError: continue
        trials = [tuple(x) for x in r.get("models") or [] if isinstance(x, list) and len(x) in (4, 5)] or None      # (a fifth: the second reader, 1 December 2026)
        for aid in r.get("answers") or ["au_w_0001"]:
            try: main(aid, trials, f"writer-trial-{r.get('name') or f.stem}-{aid}.json", int(r.get("rounds") or 1))
            except Exception as e: print("trial:", aid, "could not be tried:", type(e).__name__, str(e)[:200], flush=True)      # the next answer is tried all the same


if __name__ == "__main__":
    from_requests()
