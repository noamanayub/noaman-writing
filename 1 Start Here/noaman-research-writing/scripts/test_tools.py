"""Offline self-check for litkit and paperkit. Run: python test_tools.py"""
import csv
import json
import tempfile
from pathlib import Path

import litkit as lk
import paperkit as pk


def rec(**kw):
    return lk.record(**{"sources": ["PubMed"], **kw})


# merging: same DOI, same title a year apart, published version replaces the preprint
long = "Sepsis deaths among adults with skin cancer in the United States"
got = lk.merge([rec(title=long, doi="10.1101/x", type="Preprint", year=2025, sources=["arXiv"]),
                rec(title=long + ".", doi="10.1000/j", type="article", year=2026, journal="J Real", cited_by=4)])
assert len(got) == 1 and got[0]["doi"] == "10.1000/j" and got[0]["journal"] == "J Real" and got[0]["sources"] == ["PubMed", "arXiv"], got
assert len(lk.merge([rec(title="Skin cancer", year=2024), rec(title="Skin cancer", year=2024)])) == 2, "short titles must not merge"
assert len(lk.merge([rec(title=long, year=2010), rec(title=long, year=2020)])) == 2, "same title ten years apart is another paper"

# DOI clean-up keeps brackets that belong to the DOI
assert lk.bare_doi("doi:10.1016/S0140-6736(97)11096-0.") == "10.1016/s0140-6736(97)11096-0"
assert lk.bare_doi("(see https://doi.org/10.1000/abc)") == "10.1000/abc"

# arXiv query syntax
assert lk.arxiv_query('"skin cancer" AND (sepsis OR infection)') == 'all:"skin cancer" AND ( all:sepsis OR all:infection )'
assert lk.arxiv_query("deep learning NOT review") == "all:deep AND all:learning ANDNOT all:review"

# BibTeX with nested braces, and a title that contains an equals sign
bib = lk.parse_bib('@article{a1, title = {The {CDC} WONDER = data}, author={Ayub, N}, year = 2025, doi="10.1/x"}\n@book{b, title={T}}')
assert bib[0]["title"] == "The CDC WONDER = data" and bib[0]["year"] == "2025" and len(bib) == 2, bib

# reference matching
ref = "1. Walker, H.S. and J. Hardwicke, Non-melanoma skin cancer. Surgery (Oxford), 2022. 40(1): p. 39-45."
assert lk.same_paper(ref, "Non-melanoma skin cancer", "Walker")
assert not lk.same_paper(ref, "Skin cancer", "Smith"), "a short title needs the author too"
assert not lk.same_paper(ref, "Trends in stroke mortality among young adults", "Walker")

with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    # what you type into the CSV survives the next search, ids stay the same
    lk.save_library(d, [rec(title=long, doi="10.1/a", year=2025), rec(title="=2+2 looks like a formula", doi="10.1/b", year=2025)])
    rows = list(csv.DictReader(open(d / "library.csv", encoding="utf-8-sig", newline="")))
    assert rows[1]["title"].startswith("'="), "text must not run as an Excel formula"
    rows[0]["decision"], rows[0]["notes"] = "keep", "main paper"
    with open(d / "library.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0])
        w.writeheader()
        w.writerows(rows)
    lib = lk.merge(lk.load_library(d) + [rec(title="A third and different paper title", doi="10.1/c", year=2026), rec(title=long, doi="10.1/a", year=2025)])
    lk.save_library(d, lib)
    again = json.loads((d / "library.json").read_text(encoding="utf-8"))
    assert [(r["id"], r["decision"]) for r in again] == [("P001", "keep"), ("P002", ""), ("P003", "")], again
    assert (d / "library.ris").read_text(encoding="utf-8").count("ER  -") == 3

# citations in the text
paras = ["Sepsis is common [1,2]. Rates rose [4-5].", "Men had higher rates [3].", "References",
         "1. First author, a real title here, 2020.", "wrapped line of the first one", "2. Second.", "3. Third.", "4. Fourth.", "5. Fifth.", "6. Sixth."]
body, refs = pk.split_refs(paras)
assert len(refs) == 6 and refs[0].endswith("wrapped line of the first one")
c = pk.check_cites(paras)
assert c["never_cited"] == [6] and not c["missing_from_list"] and c["first_out_of_order"] == (4, 3), c
assert pk.expand("1,3-5; 9") == [1, 3, 4, 5, 9]

# an estimate outside its own interval is caught; good ones, minus signs and year ranges are not
bad = pk.check_numbers(["APC 0.88 % (2.0038-3.8512) overall", "4.21 (95% CI 4.05-4.37)", "HR 1.50 (95% CI, 1.20 to 1.90)",
                        "−2.3% (−4.1 to −0.5)", "in 25 states (1999-2020)", "9.9% (95% CI 1.1% to 3.5%; p < 0.001)", "9.8 (95% CI 1.2-1.9, p<0.001)",
                        "9.7, 95% CI 1.2-1.9", "9.6* (95% CI 1.1 to 3.5)", "1.5, 95% CI 1.2-1.9"])
assert [b[0] for b in bad] == [0.88, 9.9, 9.8, 9.7, 9.6], bad

# a manuscript without a reference list is never sent anywhere
with tempfile.TemporaryDirectory() as t:
    p = Path(t) / "draft.md"
    p.write_text("An unpublished sentence that is certainly longer than forty characters [P012].", encoding="utf-8")
    try:
        lk.load_refs(p)
        raise AssertionError("manuscript text was taken for references")
    except SystemExit:
        pass

# overlap finds a copied run, leaves out quoted text from the count, ignores short matches
src = {"a.txt": ["Because death certificates do not record cancer stage or treatment, the cause could not be determined."]}
hits, _ = pk.find_overlap(["We note that death certificates do not record cancer stage or treatment, so this is a limit.",
                           "As they wrote, “death certificates do not record cancer stage or treatment, the cause” was unclear.",
                           "Nothing here is the same as the source."], src)
assert [(h["words"], h["quoted"]) for h in hits] == [(9, False), (11, True)], hits

# taxonomy outline
dot = pk.outline_to_dot(["AI in dermatology", "  Imaging", "    CNN", "    Transformers", "  Text", "    LLM"])
assert dot.count("->") == 5 and "n1 -> n2" in dot and "n4 -> n5" in dot
for wrong in (["only a root"], ["root", "second root"]):
    try:
        pk.outline_to_dot(wrong)
        raise SystemExit("a bad outline was accepted")
    except ValueError:
        pass

print("all checks passed")
