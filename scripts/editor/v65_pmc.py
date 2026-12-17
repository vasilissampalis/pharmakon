"""v65_pmc.py SCRATCH REF=DOI ... : open-access full texts from PubMed Central, for the lean pipeline without PDFs (h25, 17 December 2026).

The senior author, 17 December 2026, 22:26: work from papers "which are open access or their abstracts" (his laptop and folder may be
off). For each REF=DOI this finds the paper's PMC record by its DOI (NCBI E-utilities esearch, db=pmc), fetches the PMC XML (efetch)
and writes the paper's words into the scratch folder only, never into the repository (copyright; v65_lib's rule for page texts):

  SCRATCH/text/<ref>/pmc.txt      title, abstract, every section and paragraph in reading order, tables row by row, figure legends
  SCRATCH/text/<ref>/pages.json   {"basis": "pmc", "pmcid": ..., "pages": []}

Anchors from it cite page "PMC HTML" (the site's convention since October 2026: 4,433 anchors) with a locator by section path and
running-text paragraph; pmc.txt marks them as "## Section > Subsection" and "[P3]" (the 3rd running-text paragraph of that section:
headings, captions, legends and footnotes are not counted, as METHODS 6.2 counts). v65_lib.page_texts reads pmc.txt for "PMC HTML".
Prints per paper: the PMCID, the size, whether the body text is there (some PMC records hold the abstract only: then nothing is
written for it and the paper is not used). Exit code 0 always; read the lines.
"""
import json, pathlib, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "&tool=pharmakon&email=contact%40pharmakon.world"


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                return r.read()
        except Exception as e:
            err = e; time.sleep(1.5 * (i + 1))
    raise err


def pmcid_of(doi):
    q = urllib.parse.quote(f'"{doi}"[doi]')
    d = json.loads(get(f"{EU}esearch.fcgi?db=pmc&term={q}&retmode=json{TOOL}"))
    ids = d.get("esearchresult", {}).get("idlist") or []
    if len(ids) == 1: return "PMC" + ids[0]
    # the PMC index misses some DOIs: DOI -> PubMed id -> the linked PMC record
    d = json.loads(get(f"{EU}esearch.fcgi?db=pubmed&term={q}&retmode=json{TOOL}"))
    pm = d.get("esearchresult", {}).get("idlist") or []
    if len(pm) != 1: return None
    d = json.loads(get(f"{EU}elink.fcgi?dbfrom=pubmed&db=pmc&linkname=pubmed_pmc&id={pm[0]}&retmode=json{TOOL}"))
    for ls in d.get("linksets", []):
        for db in ls.get("linksetdbs", []):
            if db.get("linkname") == "pubmed_pmc" and len(db.get("links", [])) == 1: return "PMC" + str(db["links"][0])
    return None


def txt(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


def table_text(tw):
    out = []
    lab = txt(tw.find("label")); cap = txt(tw.find("caption"))
    out.append(f"[TABLE] {lab} {cap}".strip())
    for tr in tw.iter("tr"):
        cells = [txt(c) for c in tr if c.tag in ("td", "th")]
        if cells: out.append(" | ".join(cells))
    for fn in tw.iter("fn"):
        out.append("[TABLE NOTE] " + txt(fn))
    return out


def walk_sec(sec, path, out):
    title = txt(sec.find("title"))
    here = path + ([title] if title else [])
    out.append("\n## " + " > ".join(here))
    n = 0
    for ch in sec:
        if ch.tag == "p":
            # a paragraph may hold a table or figure inside it: keep the running text, then the float
            floats = [x for x in ch if x.tag in ("table-wrap", "fig")]
            for f in floats: ch.remove(f)
            t = txt(ch)
            if t:
                n += 1; out.append(f"[P{n}] {t}")
            for f in floats:
                out.extend(table_text(f) if f.tag == "table-wrap" else [f"[FIGURE] {txt(f.find('label'))} {txt(f.find('caption'))}".strip()])
        elif ch.tag == "sec":
            walk_sec(ch, here, out)
        elif ch.tag == "table-wrap":
            out.extend(table_text(ch))
        elif ch.tag == "fig":
            out.append(f"[FIGURE] {txt(ch.find('label'))} {txt(ch.find('caption'))}".strip())
        elif ch.tag in ("list", "disp-quote", "boxed-text"):
            t = txt(ch)
            if t: out.append(f"[{ch.tag.upper()}] {t}")


def paper_text(xml):
    root = ET.fromstring(xml)
    art = root.find(".//article")
    if art is None: return None, "no article"
    body = art.find("body")
    out = ["# " + txt(art.find(".//article-title"))]
    for ab in art.findall(".//abstract"):
        out.append("\n## Abstract")
        secs = ab.findall("sec")
        if secs:
            for s in secs: out.append(f"{txt(s.find('title'))}: " + " ".join(txt(p) for p in s.findall('p')))
        else:
            for i, p in enumerate(ab.findall(".//p"), 1): out.append(f"[P{i}] {txt(p)}")
    if body is None or not any(x.tag in ("sec", "p") for x in body):
        return None, "no body text in the PMC record"
    loose = [x for x in body if x.tag != "sec"]
    if loose:
        out.append("\n## (main text)"); n = 0
        for x in loose:
            if x.tag == "p" and txt(x): n += 1; out.append(f"[P{n}] {txt(x)}")
            elif x.tag == "table-wrap": out.extend(table_text(x))
    for s in body.findall("sec"): walk_sec(s, [], out)
    back = art.find("back")
    if back is not None:
        for s in back.findall("sec"): walk_sec(s, ["Back matter"], out)
        for fn in back.iter("fn"):
            t = txt(fn)
            if t: out.append("[NOTE] " + t)
        for ak in back.iter("ack"): out.append("\n## Acknowledgments\n" + txt(ak))
    for fg in art.iter("funding-group"): out.append("[FUNDING] " + txt(fg))
    for cs in art.iter("fn-group"):
        for fn in cs.iter("fn"):
            if fn.get("fn-type") in ("conflict", "COI-statement", "financial-disclosure"): out.append("[DISCLOSURE] " + txt(fn))
    return "\n".join(out), "ok"


def main(argv):
    scratch = pathlib.Path(argv[0])
    for spec in argv[1:]:
        ref, doi = spec.split("=", 1)
        try:
            pmc = pmcid_of(doi)
            if not pmc:
                print(f"{ref}\t{doi}\tNO PMC RECORD"); continue
            xml = get(f"{EU}efetch.fcgi?db=pmc&id={pmc[3:]}&retmode=xml{TOOL}")
            text, why = paper_text(xml)
            if not text:
                print(f"{ref}\t{doi}\t{pmc}\t{why}"); continue
            d = scratch / "text" / ref; d.mkdir(parents=True, exist_ok=True)
            (d / "pmc.txt").write_text(text, encoding="utf-8")
            (d / "pages.json").write_text(json.dumps({"basis": "pmc", "pmcid": pmc, "doi": doi, "pages": []}), encoding="utf-8")
            print(f"{ref}\t{doi}\t{pmc}\t{len(text)} chars\t{text.count('[P')} paragraphs\t{text.count('[TABLE]')} tables")
        except Exception as e:
            print(f"{ref}\t{doi}\tERROR {e}")
        time.sleep(0.4)


if __name__ == "__main__":
    main(sys.argv[1:])
