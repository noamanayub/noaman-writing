#!/usr/bin/env python3
"""paperkit - offline checks on a manuscript. Nothing here goes online.

  cites     every [n] in the text has a reference, every reference is cited, numbers run in order
  numbers   estimates that fall outside their own confidence interval
  overlap   passages that match your source files word for word
  taxonomy  draw an indented outline as a tree figure (needs Graphviz)

Reads .docx, .txt, .md, .tex, .html, a litkit library.json, and .pdf (PDF needs: python -m pip install pypdf).
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import textwrap
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
REF_HEAD = re.compile(r"^\W*\d*\W*(references?|bibliography|works cited|literature cited|reference list)\W*$", re.I)
NUMBERED = re.compile(r"^\s*\[?(\d{1,3})[\].)]\s*")
CITE = re.compile(r"\[(\d{1,3}(?:\s*[,;–—-]\s*\d{1,3})*)\]")


# ---------- reading ----------

def parse_xml(data):
    """Real papers and database replies never declare entities; hostile files do."""
    if b"<!ENTITY" in data:
        raise ET.ParseError("the XML declares entities, refused")
    return ET.fromstring(data)


def _docx(path):
    root = parse_xml(zipfile.ZipFile(path).read("word/document.xml"))
    for p in root.iter(W + "p"):
        text = ""
        for run in p.iter(W + "r"):
            t = "".join(x.text or "" for x in run.iter(W + "t"))
            mark = run.find(f"{W}rPr/{W}vertAlign")
            if (mark is not None and mark.get(W + "val") == "superscript"
                    and re.fullmatch(r"\s*\d{1,3}(\s*[,–-]\s*\d{1,3})*\s*", t)):
                t = f"[{t.strip()}]"        # superscript citation numbers read as [n]
            text += t
        yield text


def read_text(path):
    """Paragraphs of a manuscript or source file, empty ones dropped."""
    path = Path(path)
    kind = path.suffix.lower()
    if kind == ".docx":
        paras = _docx(path)
    elif kind == ".pdf":
        try:
            import pypdf
        except ImportError:
            sys.exit(f"Cannot read {path.name}: PDFs need pypdf. Run: python -m pip install pypdf")
        paras = "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(path).pages).splitlines()
    elif kind == ".json":
        paras = [f"{r.get('title', '')}. {r.get('abstract', '')}" for r in json.loads(path.read_text(encoding="utf-8"))]
    else:
        raw = path.read_text(encoding="utf-8-sig", errors="replace")
        if kind in (".html", ".htm"):
            raw = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</(p|li|h\d|td|div)>", "\n", raw)))
        paras = raw.splitlines()
    return [re.sub(r"\s+", " ", p).strip() for p in paras if p.strip()]


def split_refs(paras):
    """Split paragraphs into (body, references). Wrapped lines of a numbered reference are joined."""
    heads = [i for i, p in enumerate(paras) if REF_HEAD.match(re.sub(r"[#*_]", "", p))]
    if not heads:
        return paras, []
    body, tail = paras[:heads[-1]], paras[heads[-1] + 1:]
    if not tail or not NUMBERED.match(tail[0]):
        return body, [p for p in tail if len(p) > 40]
    refs = []
    for line in tail:
        n = NUMBERED.match(line)
        if n and int(n.group(1)) == len(refs) + 1:
            refs.append(line[n.end():])
        elif refs and len(refs[-1]) < 600:
            refs[-1] += " " + line
    return body, refs


# ---------- cites ----------

def expand(group):
    """'1,3-5' -> [1, 3, 4, 5]"""
    out = []
    for part in re.split(r"\s*[,;]\s*", group):
        ends = [int(x) for x in re.split(r"\s*[–—-]\s*", part) if x]
        if len(ends) == 2 and 0 <= ends[1] - ends[0] < 100:
            out += range(ends[0], ends[1] + 1)
        else:
            out += ends
    return out


def check_cites(paras):
    body, refs = split_refs(paras)
    order = []
    for p in body:
        for m in CITE.finditer(p):
            order += [n for n in expand(m.group(1)) if n not in order]
    jump = next(((a, b) for a, b in zip(order, range(1, len(order) + 1)) if a != b), None)
    return {"references": len(refs), "cited": len(order),
            "never_cited": [n for n in range(1, len(refs) + 1) if n not in order],
            "missing_from_list": sorted(n for n in order if n > len(refs) or n < 1),
            "first_out_of_order": jump}


def cmd_cites(a):
    r = check_cites(read_text(a.manuscript))
    if not r["references"]:
        sys.exit("No reference list found (looked for a 'References' or 'Bibliography' heading).")
    print(f"References in the list: {r['references']}\nDifferent numbers cited in the text: {r['cited']}")
    if not r["cited"]:
        print("No [n] citations found. If the paper uses author-year citations, match them by reading.")
        return
    print("Never cited:", r["never_cited"] or "none")
    print("Cited but not in the list:", r["missing_from_list"] or "none")
    j = r["first_out_of_order"]
    print("Order of first use:", f"[{j[0]}] appears where [{j[1]}] was expected" if j else "1, 2, 3 ... correct")


# ---------- numbers ----------

NUM = r"[-−–]?\d+(?:\.\d+)?"
ESTIMATE = re.compile(
    rf"(?<![\d.])({NUM})\s*%?\s*[*^†]?\s*(?:[\(\[]\s*|[,;]?\s+(?=9\d(?:\.\d+)?\s*%\s*C))(?:9\d(?:\.\d+)?\s*%\s*(?:C[Il]|confidence interval|CrI)\s*[:,=]?\s*)?"
    rf"({NUM})\s*%?\s*(?:to|,|;|[-–—−])\s*({NUM})\s*%?(?![\d.]*\d)")
MENTION = re.compile(r"\b(?:C[Il]|confidence interval)\b")


def _f(s):
    return float(re.sub("[−–]", "-", s))


def check_numbers(paras):
    """[(estimate, low, high, snippet)] where the estimate is outside its interval, or the interval is reversed."""
    bad = []
    for p in paras:
        for m in ESTIMATE.finditer(p):
            est, low, high = (_f(g) for g in m.groups())
            if all(1900 <= v <= 2100 for v in (low, high)):     # a range of years, not an interval
                continue
            if not low <= est <= high:
                bad.append((est, low, high, p[max(0, m.start() - 60):m.end() + 20]))
    return bad


def cmd_numbers(a):
    body, _ = split_refs(read_text(a.manuscript))
    total = sum(len(ESTIMATE.findall(p)) for p in body)
    bad = check_numbers(body)
    mentions = sum(len(MENTION.findall(p)) for p in body)
    print(f"Checked {total} estimates written with an interval; {len(bad)} do not fit.")
    for est, low, high, where in bad:
        print(f"- {est:g} is outside {low:g} to {high:g}:  ...{where}...")
    if mentions > total:
        print(f"'CI' appears {mentions} times, so some intervals are written in a way this check cannot read. Compare those by eye.")
    if bad:
        print("Compare each one with the analysis output before changing it. Some may not be intervals at all.")


# ---------- overlap ----------

WORD = re.compile(r"[^\W_]+(?:[.'’-][^\W_]+)*")


def _tokens(paras):
    """[(word, paragraph index, start, end)]"""
    return [(m.group().lower().replace("’", "'"), i, m.start(), m.end())
            for i, p in enumerate(paras) for m in WORD.finditer(p)]


def find_overlap(paras, sources, k=8):
    """Longest word-for-word runs of at least k words shared with any source. sources: {name: paragraphs}"""
    doc = _tokens(paras)
    words = [t[0] for t in doc]
    src = {name: [t[0] for t in _tokens(ps)] for name, ps in sources.items()}
    index = {}
    for name, ws in src.items():
        for j in range(len(ws) - k + 1):
            index.setdefault(tuple(ws[j:j + k]), []).append((name, j))
    hits, i = [], 0
    while i <= len(words) - k:
        best = (0, None)
        for name, j in index.get(tuple(words[i:i + k]), []):
            n, ws = k, src[name]
            while i + n < len(words) and j + n < len(ws) and words[i + n] == ws[j + n]:
                n += 1
            best = max(best, (n, name), key=lambda b: b[0])
        if not best[0]:
            i += 1
            continue
        n, name = best
        first, last = doc[i], doc[i + n - 1]
        para = paras[first[1]]
        text = para[first[2]:last[3]] if first[1] == last[1] else para[first[2]:] + " ..."
        before = para[:first[2]]
        quoted = before.count("“") > before.count("”") or before.count('"') % 2 == 1
        hits.append({"words": n, "source": name, "paragraph": first[1] + 1, "quoted": quoted, "text": text})
        i += n
    return hits, len(words)


def cmd_overlap(a):
    files = []
    for s in map(Path, a.sources):
        files += sorted(f for f in s.rglob("*") if f.suffix.lower() in (".docx", ".pdf", ".txt", ".md", ".html", ".json")) \
            if s.is_dir() else [s]
    files = [f for f in files if f.resolve() != Path(a.manuscript).resolve()]
    if not files:
        sys.exit("No source files to compare with.")
    body, _ = split_refs(read_text(a.manuscript))
    hits, total = find_overlap(body, {f.name: read_text(f) for f in files}, a.words)
    open_hits = [h for h in hits if not h["quoted"]]
    share = 100 * sum(h["words"] for h in open_hits) / max(total, 1)
    print(f"Compared {total} words (references left out) with {len(files)} source file(s).")
    print(f"Copied word for word without quotation marks: {len(open_hits)} passage(s), {share:.1f}% of the text.\n")
    for h in sorted(hits, key=lambda h: -h["words"]):
        print(f"- {h['words']} words, paragraph {h['paragraph']}, from {h['source']}{' (in quotation marks)' if h['quoted'] else ''}")
        print(f"  \"{h['text'][:300]}\"")
    print("\nThis only sees the files you gave it. It is not a Turnitin or iThenticate score.")


# ---------- taxonomy ----------

FILLS = ["#CFE8F7", "#FBE3BF", "#CDEBDD", "#F6D6E4", "#FFF5B8", "#D7DDF3", "#F9D5C2", "#E4E4E4"]


def outline_to_dot(lines):
    """Indented lines (tabs or spaces) -> Graphviz source. The first line is the root."""
    rows = [(len(l) - len(l.lstrip()), l.strip().lstrip("-* ").strip()) for l in (x.expandtabs(4).rstrip() for x in lines) if l.strip()]
    if len(rows) < 2:
        raise ValueError("The outline needs a root line and at least one indented line under it.")
    if any(ind <= rows[0][0] for ind, _ in rows[1:]):
        raise ValueError("Only one line can be the root. Indent every other line under it.")
    out = ['digraph T {', '  rankdir=LR; nodesep=0.18; ranksep=0.55;',
           '  node [shape=box style="rounded,filled" fontname="Arial" fontsize=11 color="#555555" margin="0.14,0.07"];',
           '  edge [arrowhead=none color="#777777"];']
    stack, branch = [], -1
    for i, (ind, label) in enumerate(rows):
        while stack and stack[-1][0] >= ind:
            stack.pop()
        if len(stack) == 1:
            branch += 1
        fill = "#FFFFFF" if not stack else FILLS[branch % len(FILLS)]
        text = "\\n".join(textwrap.wrap(label, 30)).replace('"', '\\"')
        out.append(f'  n{i} [label="{text}" fillcolor="{fill}"];')
        if stack:
            out.append(f"  n{stack[-1][1]} -> n{i};")
        stack.append((ind, i))
    return "\n".join(out + ["}"])


def cmd_taxonomy(a):
    dot = shutil.which("dot")
    if not dot:
        sys.exit("Graphviz is not installed. Get it from https://graphviz.org/download/ and try again.")
    try:
        source = outline_to_dot(Path(a.outline).read_text(encoding="utf-8-sig").splitlines())
    except ValueError as e:
        sys.exit(str(e))
    for out in map(Path, a.output):
        subprocess.run([dot, f"-T{out.suffix[1:].lower()}", "-Gdpi=600" if out.suffix.lower() == ".png" else "-Gdpi=72", "-o", str(out)],
                       input=source.encode("utf-8"), check=True)
        print("Saved", out)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(required=True)
    for name, fn in (("cites", cmd_cites), ("numbers", cmd_numbers)):
        p = sub.add_parser(name)
        p.add_argument("manuscript")
        p.set_defaults(fn=fn)
    p = sub.add_parser("overlap")
    p.add_argument("manuscript")
    p.add_argument("sources", nargs="+", help="files or folders to compare with")
    p.add_argument("--words", type=int, default=8, help="shortest run that counts as a match (default 8)")
    p.set_defaults(fn=cmd_overlap)
    p = sub.add_parser("taxonomy")
    p.add_argument("outline")
    p.add_argument("output", nargs="+", help="one or more of .svg, .png (600 dpi), .pdf")
    p.set_defaults(fn=cmd_taxonomy)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
