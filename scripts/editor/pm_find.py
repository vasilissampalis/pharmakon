"""pm_find.py (h36, 18 December 2026): the paper finder's search helper for a myth round. Searches PubMed (NCBI E-utilities) for
papers with full text in PubMed Central, and prints one line each: PMID, year, first author, journal, DOI, PMCID, title, and a flag
where the DOI already stands in data/ (references, claims, or an earlier round's myths.tsv). Titles and identifiers only; no abstract is kept.

    python3 -I scripts/editor/pm_find.py "QUERY" [N]          (adds AND "pubmed pmc"[sb]; N results, default 15)
    python3 -I scripts/editor/pm_find.py --abs PMID [PMID ...]  (prints the abstracts to the terminal, for reading the direction of a finding)
"""
import glob, json, pathlib, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "&tool=pharmakon&email=contact%40pharmakon.world"


def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(url, timeout=40) as r: return r.read()
        except Exception as e: err = e; time.sleep(1.5 * (i + 1))
    raise err


def known():
    s = set()
    for f in glob.glob(str(ROOT / "data/references/*.json")) + glob.glob(str(ROOT / "data/claims/*.json")) + glob.glob(str(ROOT / "data/verification/papers-*/myths.tsv")):
        s |= {d.lower().rstrip(".,;)") for d in re.findall(r"10\.\d{4,9}/[^\s\"<>\t]+", open(f, encoding="utf-8").read())}
    return s


def main(a):
    if not a: sys.exit(__doc__)
    if a[0] == "--abs":
        x = ET.fromstring(get(f"{EU}efetch.fcgi?db=pubmed&id={','.join(a[1:])}&retmode=xml{TOOL}"))
        for art in x.findall(".//PubmedArticle"):
            pm = art.findtext(".//PMID"); t = "".join(art.find(".//ArticleTitle").itertext())
            ab = " ".join("".join(p.itertext()) for p in art.findall(".//AbstractText"))
            pt = ", ".join(p.text for p in art.findall(".//PublicationType"))
            cc = "; ".join(f"{c.get('RefType')}" for c in art.findall(".//CommentsCorrections") if c.get("RefType") in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "CommentIn", "UpdateOf"))
            print(f"== {pm} [{pt}] {cc}\n{t}\n{ab}\n")
        return
    q, n = a[0], int(a[1]) if len(a) > 1 else 15
    term = urllib.parse.quote(f'({q}) AND "pubmed pmc"[sb]')
    d = json.loads(get(f"{EU}esearch.fcgi?db=pubmed&term={term}&retmax={n}&retmode=json{TOOL}"))
    ids = d["esearchresult"].get("idlist") or []
    print(f"{d['esearchresult'].get('count')} found")
    if not ids: return
    s = json.loads(get(f"{EU}esummary.fcgi?db=pubmed&id={','.join(ids)}&retmode=json{TOOL}"))["result"]
    k = known()
    for i in ids:
        r = s[i]; ai = {x["idtype"]: x["value"] for x in r.get("articleids", [])}
        doi = ai.get("doi", ""); flag = " [IN DATA]" if doi.lower() in k else ""
        au = (r.get("authors") or [{}])[0].get("name", "")
        print(f"{i} {r.get('pubdate','')[:4]} {au} | {r.get('source')} | {doi} | {ai.get('pmc','-')}{flag}\n    {r.get('title')[:170]}")


if __name__ == "__main__":
    main(sys.argv[1:])
