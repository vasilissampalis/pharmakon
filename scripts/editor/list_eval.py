"""list_eval.py INDEX.json [--show]: how the list of questions not answered yet behaves on REAL questions (the gold set's 400 forum questions,
data/verification/insight/gold-sample.json): how many are taken for a listed question by the page's own rule (Ranker.want in
scripts/insight/build_index.py), and which. For measuring before and after the list changes (CLAUDE.md: "measure on real questions before
changing either"): run it on the index as it stands and on an index built with the new list, and read every new match.
    python3 -I scripts/insight/build_index.py IN.json OUT.json NEXT.json      (an index from an input)
    python3 -I scripts/editor/list_eval.py OUT.json --show"""
import sys, json, pathlib, importlib.util
ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("build_index", ROOT / "scripts/insight/build_index.py"); B = importlib.util.module_from_spec(spec); sys.argv, keep = [sys.argv[0]], sys.argv; spec.loader.exec_module(B); sys.argv = keep
D = json.load(open(sys.argv[1], encoding="utf-8")); R = B.Ranker(D)
G = [g["question"] for g in json.load(open(ROOT / "data/verification/insight/gold-sample.json", encoding="utf-8"))["questions"]]
tx = [R.texts(q) for q in G]; V = B.embed_all([t[0] for t in tx] + [t[1] for t in tx])
wl = D.get("wanted") or {}; qs = dict(zip(wl.get("ids") or [], wl.get("q") or []))
hits = []
for i, q in enumerate(G):
    w = R.want(q, V[i], V[len(G) + i], tx[i][2])
    if w: hits.append((q, w["id"], qs.get(w["id"], ""), w["p"]))
print(f"{len(qs)} questions on the list; of {len(G)} real forum questions, {len(hits)} are taken for a listed one")
if "--show" in sys.argv:
    for q, i, lq, p in hits: print(f"  {p:.2f} {i} | {q[:110]} -> {lq}")
