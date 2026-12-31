#!/usr/bin/env python3
"""litkit - free research databases from one command (Python standard library only).

  search    find papers in PubMed, Europe PMC, OpenAlex and arXiv, merge duplicates, save CSV + RIS + JSON
  rising    words that are growing fastest in a field right now
  trend     compare topics: last 30 days against the same days a year ago, papers, reviews, trials, GitHub
  map       citation map: the older papers your library cites most (the real landmark papers)
  journals  where papers on this topic get published
  verify    is every reference real, does it match, was it retracted

Only your search words and public reference details are sent. Optional free keys, read from the
environment: OPENALEX_API_KEY (bigger daily budget) and NCBI_API_KEY (faster PubMed).
"""
import argparse
import csv
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

from paperkit import parse_xml, read_text, split_refs

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
OPENALEX = "https://api.openalex.org/"
GAP = {"export.arxiv.org": 3.1, "eutils.ncbi.nlm.nih.gov": 0.12 if os.environ.get("NCBI_API_KEY") else 0.36,
       "api.github.com": 6.2, "api.crossref.org": 0.2}          # seconds between calls, per service
_last, _locks = {}, defaultdict(threading.Lock)


class SourceError(Exception):
    pass


# ---------- web ----------

def get(url, params=None, raw=False):
    """GET with polite spacing and retries. None means 'not found'."""
    host = urllib.parse.urlsplit(url).netloc
    params = dict(params or {})
    if host == "api.openalex.org" and os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    if host == "eutils.ncbi.nlm.nih.gov" and os.environ.get("NCBI_API_KEY"):
        params["api_key"] = os.environ["NCBI_API_KEY"]
    if params:
        url += "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        with _locks[host]:
            wait = GAP.get(host, 0.12) - (time.monotonic() - _last.get(host, 0))
            if wait > 0:
                time.sleep(wait)
            _last[host] = time.monotonic()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "litkit/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            return data if raw else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code not in (429, 500, 502, 503, 504) or attempt == 3:
                hint = " (free daily budget used up: wait a day or set OPENALEX_API_KEY)" if e.code == 429 and "openalex" in host else ""
                raise SourceError(f"{host} answered {e.code}{hint}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as e:
            if attempt == 3:
                raise SourceError(f"{host}: {e}")
        time.sleep(2 ** attempt)


# ---------- small helpers ----------

def norm(text):
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def clean(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text or "")).strip()


def bare_doi(text):
    m = re.search(r"10\.\d{4,9}/[^\s\"<>]+", text or "")
    if not m:
        return ""
    doi = m.group().rstrip(".,;:]}")
    while doi.endswith(")") and doi.count(")") > doi.count("("):
        doi = doi[:-1].rstrip(".,;:")
    return doi.lower()


def years_back(day, n):
    try:
        return day.replace(year=day.year - n)
    except ValueError:                      # 29 February
        return day.replace(year=day.year - n, day=28)


def table(head, rows):
    print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(str(c if c is not None else "?").replace("|", "/") for c in r) + " |")


def record(**kw):
    base = dict(id="", title="", authors=[], year=None, journal="", volume="", issue="", pages="", doi="", pmid="",
                type="", cited_by=None, abstract="", url="", oa_url="", retracted=False, set="recent",
                sources=[], decision="", group="", notes="")
    base.update(kw)
    return base


# ---------- the four databases: each returns (total hits, records) ----------

def pubmed(q, start, end, n):
    found = get(EUTILS + "esearch.fcgi", dict(db="pubmed", term=q, datetype="pdat", mindate=f"{start:%Y/%m/%d}",
                maxdate=f"{end:%Y/%m/%d}", retmax=min(n, 9999), sort="relevance", retmode="json"))["esearchresult"]
    if "ERROR" in found:
        raise SourceError("PubMed: " + found["ERROR"])
    ids = found.get("idlist", [])
    if not ids:
        return int(found.get("count", 0)), []
    out = []
    pages = (parse_xml(get(EUTILS + "efetch.fcgi", dict(db="pubmed", id=",".join(ids[i:i + 200]), retmode="xml"), raw=True))
             for i in range(0, len(ids), 200))
    for art in (a for page in pages for a in page.iter("PubmedArticle")):
        def txt(path):
            el = art.find(path)
            return clean("".join(el.itertext())) if el is not None else ""
        types = [t.text for t in art.iter("PublicationType")]
        year = re.search(r"\d{4}", txt(".//JournalIssue/PubDate") or txt(".//ArticleDate/Year"))
        doi = next((i.text for i in art.findall("PubmedData/ArticleIdList/ArticleId") if i.get("IdType") == "doi"), "")
        pmid = txt("MedlineCitation/PMID")
        out.append(record(
            title=txt(".//ArticleTitle"), year=int(year.group()) if year else None, journal=txt(".//Journal/Title"),
            authors=[clean(f"{a.findtext('LastName') or a.findtext('CollectiveName') or ''}, {a.findtext('Initials') or ''}").strip(", ")
                     for a in art.findall(".//AuthorList/Author")],
            volume=txt(".//JournalIssue/Volume"), issue=txt(".//JournalIssue/Issue"), pages=txt(".//MedlinePgn"),
            doi=(doi or "").lower(), pmid=pmid, type="; ".join(t for t in types if t and t != "Journal Article") or "Journal Article",
            abstract=clean(" ".join(f"{a.get('Label') + ': ' if a.get('Label') else ''}{''.join(a.itertext())}"
                                    for a in art.findall(".//Abstract/AbstractText"))),
            url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", retracted="Retracted Publication" in types, sources=["PubMed"]))
    return int(found["count"]), out


def europepmc(q, start, end, n):
    found, mark, hits = [], "*", 0
    while len(found) < n:
        d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                dict(query=f"TITLE_ABS:({q}) AND FIRST_PDATE:[{start} TO {end}]", format="json", resultType="core", pageSize=min(n - len(found), 200), cursorMark=mark))
        hits, page = d.get("hitCount", 0), d.get("resultList", {}).get("result", [])
        found += page
        if not page or d.get("nextCursorMark") in (None, mark):
            break
        mark = d["nextCursorMark"]
    out = []
    for r in found:
        info = r.get("journalInfo") or {}
        types = (r.get("pubTypeList") or {}).get("pubType") or []
        out.append(record(
            title=clean(r.get("title")).rstrip("."), year=int(r["pubYear"]) if r.get("pubYear") else None,
            authors=[a.strip() for a in (r.get("authorString") or "").rstrip(".").split(",") if a.strip()],
            journal=(info.get("journal") or {}).get("title") or ("Preprint" if r.get("source") == "PPR" else ""),
            volume=info.get("volume") or "", issue=info.get("issue") or "", pages=r.get("pageInfo") or "",
            doi=(r.get("doi") or "").lower(), pmid=r.get("pmid") or "", type="Preprint" if r.get("source") == "PPR" else "; ".join(types),
            cited_by=r.get("citedByCount"), abstract=clean(r.get("abstractText")),
            url=f"https://europepmc.org/article/{r.get('source')}/{r.get('id')}",
            oa_url=f"https://europepmc.org/articles/{r['pmcid']}" if r.get("pmcid") else "",
            retracted=any("retracted" in t.lower() for t in types), sources=["Europe PMC"]))
    return hits, out


OA_FIELDS = "id,doi,title,publication_year,type,cited_by_count,is_retracted,ids,open_access,primary_location,authorships,biblio,abstract_inverted_index"


def from_openalex(w):
    words = sorted((pos, word) for word, places in (w.get("abstract_inverted_index") or {}).items() for pos in places)
    loc, bib = w.get("primary_location") or {}, w.get("biblio") or {}
    pages = "-".join(p for p in (bib.get("first_page"), bib.get("last_page")) if p)
    return record(
        title=clean(w.get("title")), year=w.get("publication_year"), journal=((loc.get("source") or {}).get("display_name")) or "",
        authors=[(a.get("author") or {}).get("display_name") or "" for a in w.get("authorships", [])],
        volume=bib.get("volume") or "", issue=bib.get("issue") or "", pages=pages, doi=bare_doi(w.get("doi")),
        pmid=re.sub(r"\D", "", (w.get("ids") or {}).get("pmid") or ""), type="Preprint" if w.get("type") == "preprint" else w.get("type") or "", cited_by=w.get("cited_by_count"),
        abstract=" ".join(word for _, word in words), url=w.get("doi") or w.get("id"),
        oa_url=(w.get("open_access") or {}).get("oa_url") or "", retracted=bool(w.get("is_retracted")), sources=["OpenAlex"])


def openalex(q, start, end, n, sort="relevance_score:desc"):
    out, mark, hits = [], "*", 0
    while mark and len(out) < n:
        d = get(OPENALEX + "works", {"filter": f"title_and_abstract.search:{q},from_publication_date:{start},to_publication_date:{end}",
                                     "per-page": min(n - len(out), 200), "sort": sort, "select": OA_FIELDS, "cursor": mark})
        hits, mark = d["meta"]["count"], d["meta"].get("next_cursor")
        out += [from_openalex(w) for w in d["results"]]
        if not d["results"]:
            break
    return hits, out


def arxiv_query(q):
    """'"skin cancer" AND (sepsis OR infection)' -> arXiv syntax, a field name before every term."""
    out, ready = [], False                  # ready: the last piece was a term or ")"
    for t in re.findall(r'"[^"]+"|[()]|[^\s()"]+', q):
        if t in ("AND", "OR", "NOT"):
            out.append("ANDNOT" if t == "NOT" else t)
            ready = False
            continue
        if t != ")" and ready:
            out.append("AND")
        out.append(t if t in "()" else "all:" + t)
        ready = t != "("
    return " ".join(out).replace("AND ANDNOT", "ANDNOT")


def arxiv(q, start, end, n):
    data = get("https://export.arxiv.org/api/query", dict(
        search_query=f"({arxiv_query(q)}) AND submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]", max_results=n, sortBy="relevance"), raw=True)
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom",
          "o": "http://a9.com/-/spec/opensearch/1.1/"}
    root, out = parse_xml(data), []
    for e in root.findall("a:entry", ns):
        link = e.findtext("a:id", "", ns)
        aid = re.sub(r"v\d+$", "", link.rsplit("/abs/", 1)[-1])
        out.append(record(
            title=clean(e.findtext("a:title", "", ns)), year=int(e.findtext("a:published", "0000", ns)[:4]), journal="arXiv", type="Preprint",
            authors=[a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)], abstract=clean(e.findtext("a:summary", "", ns)),
            doi=(e.findtext("x:doi", "", ns) or f"10.48550/arxiv.{aid}").lower(), url=f"https://arxiv.org/abs/{aid}",
            oa_url=f"https://arxiv.org/pdf/{aid}", sources=["arXiv"]))
    return int(root.findtext("o:totalResults", "0", ns)), out


DATABASES = {"pubmed": pubmed, "europepmc": europepmc, "openalex": openalex, "arxiv": arxiv}


# ---------- library ----------

def merge(records):
    """One entry per paper: same DOI, same PMID, or same long title within a year of each other."""
    out, seen = [], {}
    for r in records:
        title = norm(r["title"])
        keys = [k for k in (r["doi"] and "d" + r["doi"], r["pmid"] and "p" + r["pmid"]) if k]
        hit = next((seen[k] for k in keys if k in seen), None)
        if hit is None and len(title.split()) >= 5:
            near = seen.get("t" + title)
            if near is not None and abs((near["year"] or 0) - (r["year"] or 0)) <= 1:
                hit = near
        if hit is None:
            hit = r
            out.append(r)
        else:
            hit["sources"] = sorted(set(hit["sources"]) | set(r["sources"]))
            hit["retracted"] = hit["retracted"] or r["retracted"]
            hit["cited_by"] = max((c for c in (hit["cited_by"], r["cited_by"]) if c is not None), default=None)
            if hit["type"] == "Preprint" and r["type"] != "Preprint" and r["doi"]:      # the published version wins
                for k in ("doi", "journal", "volume", "issue", "pages", "type", "year", "url"):
                    hit[k] = r[k] or hit[k]
            for k, v in r.items():
                if not hit.get(k):
                    hit[k] = v
        for k in keys:
            seen.setdefault(k, hit)
        seen.setdefault("t" + title, hit)
    return out


CSV_FIELDS = ["id", "decision", "group", "notes", "set", "title", "authors", "year", "journal", "doi", "pmid", "type",
              "cited_by", "retracted", "sources", "url", "oa_url", "abstract"]


def load_library(folder):
    """Saved papers, with the decision, group and notes you typed into the CSV."""
    path = Path(folder) / "library.json"
    if not path.exists():
        return []
    lib = json.loads(path.read_text(encoding="utf-8"))
    sheet = Path(folder) / "library.csv"
    if sheet.exists():
        with open(sheet, encoding="utf-8-sig", newline="") as f:
            typed = {r.get("id"): r for r in csv.DictReader(f)}
        for r in lib:
            for k in ("decision", "group", "notes"):
                r[k] = (typed.get(r["id"]) or {}).get(k, r[k])
    return lib


def ris(r):
    kind = {"Preprint": "UNPB", "book": "BOOK", "book-chapter": "CHAP"}.get(r["type"], "JOUR")
    first, _, last = r["pages"].partition("-")
    rows = [("TY", kind), ("TI", r["title"])] + [("AU", a) for a in r["authors"]] + [
        ("PY", r["year"]), ("JO", r["journal"]), ("VL", r["volume"]), ("IS", r["issue"]), ("SP", first), ("EP", last),
        ("DO", r["doi"]), ("AN", r["pmid"]), ("UR", r["url"]), ("AB", r["abstract"])]
    return "\n".join(f"{k}  - {v}" for k, v in rows if v) + "\nER  - \n"


def cell(v):
    v = "; ".join(v) if isinstance(v, list) else "" if v is None else str(v)
    return "'" + v if v[:1] in ("=", "+", "-", "@") else v          # keep Excel from running text as a formula


def write_csv(path, head, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows([cell(c) for c in r] for r in rows)
    try:
        os.replace(tmp, path)
    except PermissionError:
        sys.exit(f"{path} is open in another program (Excel?). Close it and run again. The new version is in {tmp}")


def save_library(folder, lib):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    top = max((int(r["id"][1:]) for r in lib if r["id"]), default=0)
    for r in lib:
        if not r["id"]:
            top += 1
            r["id"] = f"P{top:03d}"
    write_csv(folder / "library.csv", CSV_FIELDS, ([r[k] for k in CSV_FIELDS] for r in lib))
    (folder / "library.json").write_text(json.dumps(lib, ensure_ascii=False, indent=1), encoding="utf-8")
    (folder / "library.ris").write_text("\n".join(map(ris, lib)), encoding="utf-8")


def cmd_search(a):
    end = date.fromisoformat(a.to) if a.to else date.today()
    start = date.fromisoformat(a.since) if a.since else years_back(end, a.years)
    names = a.sources.split(",")
    unknown = [n for n in names if n not in DATABASES]
    if unknown:
        sys.exit(f"Unknown source: {', '.join(unknown)}. Choose from {', '.join(DATABASES)}.")
    jobs = [(n, "recent", start, end) for n in names]
    if a.landmarks and start > date(1900, 1, 1):
        jobs.append(("openalex", "landmark?", date(1900, 1, 1), start - timedelta(days=1)))
    log, new = [], []
    with ThreadPoolExecutor(8) as pool:
        futures = [pool.submit(openalex, a.query, s, e, a.landmarks, "cited_by_count:desc") if kind == "landmark?"
                   else pool.submit(DATABASES[n], a.query, s, e, a.max) for n, kind, s, e in jobs]
    for (n, kind, s, e), f in zip(jobs, futures):
        try:
            hits, recs = f.result()
            for r in recs:
                r["set"] = kind
            new += recs
            log.append([date.today(), n, kind, a.query, s, e, hits, len(recs), "ok"])
        except (SourceError, ET.ParseError, KeyError, TypeError) as err:
            log.append([date.today(), n, kind, a.query, s, e, "", 0, f"FAILED: {err}"])
    old = load_library(a.out)
    lib = merge(old + new)
    save_library(a.out, lib)
    logfile, head = Path(a.out) / "search_log.csv", ["date", "database", "set", "query", "from", "to", "hits", "fetched", "status"]
    before = list(csv.reader(open(logfile, encoding="utf-8-sig", newline="")))[1:] if logfile.exists() else []
    write_csv(logfile, head, before + log)
    table(["database", "set", "from", "to", "hits", "fetched", "status"], [[r[1], r[2], *r[4:]] for r in log])
    print(f"\nLibrary: {len(lib)} papers ({len(lib) - len(old)} new) in {Path(a.out).resolve()}")
    gone = [r for r in lib if r["retracted"]]
    if gone:
        print("RETRACTED, do not use as evidence: " + "; ".join(f"{r['id']} {r['title'][:70]}" for r in gone))
    preprints = [r for r in lib if (r.get("type") or "").lower() == "preprint"]
    if preprints:
        print(f"PREPRINTS (not peer-reviewed): {len(preprints)} papers in library. Check for peer-reviewed published versions before citing.")
    short = [f"{r[1]} {r[7]} of {r[6]}" for r in log if r[2] == "recent" and r[8] == "ok" and r[7] < r[6]]
    if short:
        print("NOT ALL FETCHED: " + ", ".join(short) + ". Fine for a quick look. For a systematic review raise --max above the largest number.")
    if any("FAILED" in r[8] for r in log):
        print("WARNING: a database failed, so this search is not complete. Run it again before you report it.")


# ---------- topic trends ----------

def pm_count(term, **dates):
    d = get(EUTILS + "esearch.fcgi", dict(db="pubmed", term=term, retmax=0, retmode="json", **dates))["esearchresult"]
    return int(d.get("count", 0))


def day_range(start, end, kind):
    return dict(datetype=kind, mindate=f"{start:%Y/%m/%d}", maxdate=f"{end:%Y/%m/%d}")


def topic_row(q, days):
    today = date.today()
    ago, y3, y6 = years_back(today, 1), years_back(today, 3), years_back(today, 6)
    span = timedelta(days=days)

    def safe(fn):
        try:
            return fn()
        except (SourceError, KeyError, TypeError, ET.ParseError):
            return None
    calls = dict(
        new=lambda: pm_count(q, **day_range(today - span, today, "edat")),
        year_ago=lambda: pm_count(q, **day_range(ago - span, ago, "edat")),
        last3=lambda: pm_count(q, **day_range(y3, today, "pdat")),
        prior3=lambda: pm_count(q, **day_range(y6, y3 - timedelta(days=1), "pdat")),
        reviews=lambda: pm_count(f"({q}) AND (review[pt] OR systematic[sb] OR meta-analysis[pt])", **day_range(y3, today, "pdat")),
        arxiv=lambda: arxiv(q, today - span, today, 1)[0],
        trials=lambda: get("https://clinicaltrials.gov/api/v2/studies", {"query.term": q, "countTotal": "true", "pageSize": 1, "fields": "NCTId",
                           "filter.overallStatus": "RECRUITING,NOT_YET_RECRUITING,ACTIVE_NOT_RECRUITING"})["totalCount"],
        repos=lambda: get("https://api.github.com/search/repositories",
                          dict(q=f"{re.sub(r'AND|OR|NOT|[()]', ' ', q)} created:>{today - span}", per_page=1))["total_count"])
    with ThreadPoolExecutor(len(calls)) as pool:
        return dict(zip(calls, pool.map(safe, calls.values())), topic=q)


def change(now, before):
    if now is None or before is None:
        return "?"
    if before < 10:
        return f"{now} vs {before} (too few to compare)"
    return f"{100 * (now - before) / before:+.0f}%"


def cmd_trend(a):
    with ThreadPoolExecutor(6) as pool:
        rows = list(pool.map(lambda q: topic_row(q, a.days), a.topics))
    table(["topic", f"PubMed, last {a.days} days", "same days last year", "change", "papers, last 3 years", "change on the 3 years before",
           "reviews, last 3 years", "open trials", f"arXiv, last {a.days} days", f"new GitHub repos, {a.days} days"],
          [[r["topic"], r["new"], r["year_ago"], change(r["new"], r["year_ago"]), r["last3"], change(r["last3"], r["prior3"]),
            r["reviews"], r["trials"], r["arxiv"], r["repos"]] for r in rows])
    print("\n? = that service did not answer. Growth shows interest, not importance: check burden, guidelines and calls separately.")


def cmd_rising(a):
    today = date.today()
    ago = years_back(today, 1)

    def words(start, end):
        d = get(OPENALEX + "works", {"filter": f"title_and_abstract.search:{a.field},from_publication_date:{start},to_publication_date:{end}",
                                     "group_by": "keywords.id", "per-page": 200})
        return d["meta"]["count"], {g["key_display_name"]: g["count"] for g in d["group_by"]}
    span = timedelta(days=a.days)
    with ThreadPoolExecutor(2) as pool:
        now, then = pool.map(lambda w: words(*w), [(today - span, today), (ago - span, ago)])
    if not now[0] or not then[0]:
        sys.exit("Too few papers in this window. Use a broader field or more --days.")
    # OpenAlex lists only the top 200, so a word missing last year may still have had up to `floor` papers
    floor = min(then[1].values()) if len(then[1]) >= 200 else 0
    rows = []
    for word, n in now[1].items():
        if n >= a.least:
            before = then[1].get(word)
            rows.append(((n / now[0]) / (((floor if before is None else before) + 1) / then[0]), word, n, before))
    print(f"{now[0]} papers in the last {a.days} days, {then[0]} in the same days a year ago. Growth compares shares, not raw counts.\n")
    table(["keyword", f"last {a.days} days", "same days last year", "growth in share"],
          [[w, n, f"{floor} or fewer" if b is None else b, f"{'at least ' if b is None else ''}x{g:.1f}"] for g, w, n, b in sorted(rows, reverse=True)[:a.top]])


# ---------- citation map ----------

def cmd_map(a):
    lib = [r for r in load_library(a.folder) if r["decision"].lower() not in ("drop", "exclude", "no")]
    dois = [r["doi"] for r in lib if r["doi"]]
    if not dois:
        sys.exit("No papers with a DOI in library.json. Run search first.")
    works = []
    for i in range(0, len(dois), 50):
        works += get(OPENALEX + "works", {"filter": "doi:" + "|".join(dois[i:i + 50]), "per-page": 50,
                                          "select": "id,doi,title,publication_year,referenced_works"})["results"]
    mine = {w["id"]: w for w in works}
    count = Counter(ref for w in works for ref in w["referenced_works"])
    top = [(ref, n) for ref, n in count.most_common(a.top) if n >= 2]
    if not top:
        sys.exit("No older paper is cited by two or more papers in your library yet. Add more papers first.")
    info = {}
    for i in range(0, len(top), 50):
        ids = "|".join(ref.rsplit("/", 1)[-1] for ref, _ in top[i:i + 50])
        for w in get(OPENALEX + "works", {"filter": f"openalex:{ids}", "per-page": 50, "select": OA_FIELDS})["results"]:
            info[w["id"]] = from_openalex(w)
    rows = [(n, ref, info[ref]) for ref, n in top if ref in info]
    out = Path(a.folder)
    known = {r["doi"] for r in lib if r["doi"]}
    write_csv(out / "landmarks.csv", ["cited_by_your_papers", "title", "first_author", "year", "journal", "doi", "total_citations", "already_in_library", "retracted"],
              [[n, r["title"], (r["authors"] or [""])[0], r["year"], r["journal"], r["doi"], r["cited_by"], "yes" if r["doi"] in known else "no", r["retracted"]]
               for n, _, r in rows])
    with_refs = sum(bool(w["referenced_works"]) for w in works)
    print(f"{len(works)} of {len(lib)} library papers found in OpenAlex, {with_refs} with a reference list.\n")
    table(["cited by", "paper", "year", "total citations", "in library"],
          [[f"{n} of {with_refs}", f"{(r['authors'] or ['?'])[0]}: {r['title'][:90]}", r["year"], r["cited_by"], "yes" if r["doi"] in known else "NO"] for n, _, r in rows[:20]])
    print("\nSaved", out / "landmarks.csv")
    if shutil.which("dot"):
        draw_map(out, works, mine, rows[:15])


def draw_map(out, works, mine, rows):
    """Library papers on the left, the papers they share as sources on the right."""
    keep = {ref for _, ref, _ in rows}

    def label(first, year, title):
        return re.sub(r'["\\]', "", f"{first} {year}") + "\\n" + re.sub(r'["\\]', "", title[:42])
    lines = ["digraph M {", 'rankdir=LR; ranksep=2.4; nodesep=0.08; node [shape=box style="rounded,filled" fontname="Arial" fontsize=9 color="#666666"];',
             'edge [color="#99999988" arrowsize=0.5];']
    for n, ref, r in rows:
        surname = (r["authors"] or ["?"])[0].split()[-1]
        lines.append(f'"{ref}" [label="{label(surname, r["year"], r["title"])}\\ncited by {n} of your papers" fillcolor="#FBE3BF" fontsize={min(9 + n, 16)}];')
    for w in works:
        links = [ref for ref in w["referenced_works"] if ref in keep and ref != w["id"]]
        if links and w["id"] not in keep:
            lines.append(f'"{w["id"]}" [label="{label("", w["publication_year"], w["title"] or "")}" fillcolor="#CFE8F7"];')
        lines += [f'"{w["id"]}" -> "{ref}";' for ref in links]
    done = subprocess.run([shutil.which("dot"), "-Tsvg", "-o", str(out / "citation_map.svg")], input="\n".join(lines + ["}"]).encode("utf-8"), capture_output=True)
    print("Saved" if done.returncode == 0 else "Could not draw", out / "citation_map.svg")


def cmd_journals(a):
    today = date.today()
    d = get(OPENALEX + "works", {"filter": f"title_and_abstract.search:{a.query},from_publication_date:{years_back(today, a.years)},type:article|review",
                                 "group_by": "primary_location.source.id", "per-page": 60})
    counts = {g["key"].rsplit("/", 1)[-1]: g["count"] for g in d["group_by"] if "/S" in (g["key"] or "")}
    if not counts:
        sys.exit("No journals found. Use a broader query.")
    src = get(OPENALEX + "sources", {"filter": "openalex:" + "|".join(counts), "per-page": 60,
                                     "select": "id,display_name,issn_l,type,host_organization_name,is_oa,is_in_doaj,apc_usd,summary_stats"})["results"]
    rows = sorted(((counts[s["id"].rsplit("/", 1)[-1]], s) for s in src if s["type"] == "journal"), key=lambda x: -x[0])[:a.top]
    out = [[s["display_name"], n, f"{(s.get('summary_stats') or {}).get('2yr_mean_citedness') or 0:.1f}", "yes" if s["is_oa"] else "no / hybrid",
            "yes" if s["is_in_doaj"] else "no", s["apc_usd"] if s["apc_usd"] is not None else "not listed", s["host_organization_name"] or "", s["issn_l"] or ""] for n, s in rows]
    head = ["journal", f"papers on this topic, {a.years} years", "citations per paper, 2 years", "open access", "in DOAJ", "APC in USD", "publisher", "ISSN"]
    table(head, out)
    if a.out:
        write_csv(a.out, head, out)
    print("\nThe citation figure is OpenAlex's, not the official Impact Factor. Check scope, indexing and fees on the journal's own site.")


# ---------- reference check ----------

def parse_bib(text):
    """BibTeX -> list of dicts. Follows nested braces."""
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        if m.group(1).lower() in ("comment", "string", "preamble"):
            continue
        i, depth = m.end(), 1
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body, fields = text[m.end():i - 1], {"key": m.group(2)}
        for f in re.finditer(r"(\w+)\s*=\s*", body):
            if body[:f.start()].count("{") != body[:f.start()].count("}"):
                continue                    # inside another field's value
            j = f.end()
            if body[j:j + 1] == "{":
                k, d = j + 1, 1
                while k < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[k], 0)
                    k += 1
                value = body[j + 1:k - 1]
            elif body[j:j + 1] == '"':
                value = body[j + 1:body.find('"', j + 1)]
            else:
                value = re.match(r"[^,\n]*", body[j:]).group()
            fields[f.group(1).lower()] = clean(re.sub(r"[{}]", "", value))
        out.append(fields)
    return out


def load_refs(path):
    """[(text of the reference, doi)]"""
    kind = Path(path).suffix.lower()
    if kind == ".bib":
        return [(" ".join(b.get(k, "") for k in ("author", "title", "journal", "booktitle", "year")), bare_doi(b.get("doi") or b.get("url", "")))
                for b in parse_bib(Path(path).read_text(encoding="utf-8-sig", errors="replace"))]
    if kind == ".ris":
        out = []
        for block in re.split(r"(?m)^ER  -.*$", Path(path).read_text(encoding="utf-8-sig", errors="replace")):
            tags = re.findall(r"(?m)^([A-Z][A-Z0-9])  - ?(.*)$", block)
            text = " ".join(v.strip() for k, v in tags if k in ("AU", "A1", "TI", "T1", "JO", "JF", "T2", "PY", "Y1"))
            if text:
                out.append((text, bare_doi(" ".join(v for k, v in tags if k in ("DO", "UR")))))
        return out
    paras = read_text(path)
    refs = split_refs(paras)[1]
    if not refs and kind != ".txt":         # never send the text of a manuscript out as if it were references
        sys.exit("No reference list found: it needs a heading such as 'References'. Nothing was sent. For a bare list, save it as .txt.")
    refs = refs or [re.sub(r"^\s*\[?\d{1,3}[\].)]\s*", "", p) for p in paras if len(p) > 40]
    return [(r, bare_doi(r)) for r in refs]


def title_share(ref, title):
    """How much of the found title appears, in order, in the reference text (0 to 1)."""
    t, r = norm(title).split(), norm(ref).split()
    return sum(b.size for b in difflib.SequenceMatcher(None, t, r, autojunk=False).get_matching_blocks()) / len(t) if t else 0


def same_paper(ref, title, surname):
    share = title_share(ref, title)
    return share >= 0.8 and (len(norm(title).split()) >= 4 or bool(surname) and norm(surname) in norm(ref))


PREPRINT_DOI_PREFIXES = ("10.48550/arxiv", "10.1101/", "10.2139/ssrn", "10.21203/rs", "10.20944/preprints")


def crossref_view(m):
    first = next((x.get("family") or x.get("name") or "" for x in m.get("author", [])), "")
    year = ((m.get("issued") or {}).get("date-parts") or [[None]])[0][0]
    years = {((m.get(k) or {}).get("date-parts") or [[None]])[0][0] for k in ("issued", "published-print", "published-online")} - {None}
    title = clean((m.get("title") or [""])[0])
    doi = m.get("DOI", "").lower()
    kinds = {u.get("type", "") for u in m.get("updated-by", [])}
    status = "RETRACTED" if kinds & {"retraction", "withdrawal", "removal"} or title.upper().startswith(("RETRACTED", "WITHDRAWN")) else \
        "EOC" if "expression_of_concern" in kinds else "CORRIGENDUM" if kinds & {"correction", "corrigendum", "erratum"} else ""
    is_preprint = (m.get("type") == "posted-content") or doi.startswith(PREPRINT_DOI_PREFIXES)
    return dict(doi=doi, title=re.sub(r"(?i)^(retracted|withdrawn)( article)?:\s*", "", title), surname=first, year=year, years=years,
                journal=(m.get("container-title") or [""])[0], status=status, preprint=is_preprint)


def look_up(doi):
    d = get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/()"))
    if d:
        return crossref_view(d["message"])
    d = get("https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe="/()"))       # arXiv, Zenodo, Figshare
    if d:
        x = d["data"]["attributes"]
        who = (x.get("creators") or [{}])[0]
        pub = x.get("publisher") or ""
        is_preprint = doi.lower().startswith(PREPRINT_DOI_PREFIXES) or pub.lower() in {"arxiv", "biorxiv", "medrxiv", "chemrxiv"}
        return dict(doi=doi, title=(x.get("titles") or [{}])[0].get("title", ""), surname=who.get("familyName") or (who.get("name") or "").split(",")[0],
                    year=x.get("publicationYear"), years={x.get("publicationYear")}, journal=pub, status="", preprint=is_preprint)


def check_ref(ref, doi):
    """-> (verdict, note, match or None)"""
    try:
        hit = look_up(doi) if doi else None
        if doi and hit and not same_paper(ref, hit["title"], hit["surname"]):
            return "WRONG PAPER", "the DOI opens a different paper", hit
        if hit is None:
            found = get("https://api.crossref.org/works", {"query.bibliographic": ref[:400], "rows": 5,
                        "select": "DOI,title,author,issued,published-print,published-online,container-title,updated-by,type"})
            views = [crossref_view(m) for m in (found or {"message": {"items": []}})["message"]["items"]]
            good = [v for v in views if same_paper(ref, v["title"], v["surname"])]
            said = {int(y) for y in re.findall(r"\b(?:19|20)\d\d\b", ref)}
            hit = max(good, key=lambda v: (bool(v["surname"]) and norm(v["surname"]) in norm(ref), bool(v["years"] & said), title_share(ref, v["title"])), default=None)
            if hit is None:
                return ("DOI NOT FOUND" if doi else "NOT FOUND"), "no match in Crossref: open the source by hand (books, reports and websites are often not listed)", None
    except SourceError as e:
        return "NOT CHECKED", str(e), None
    notes = []
    if doi and hit["doi"] != doi:
        notes.append(f"this DOI does not exist; the paper is at {hit['doi']}")
    if hit["surname"] and norm(hit["surname"]) not in norm(ref):
        notes.append(f"first author should be {hit['surname']}")
    said = {int(y) for y in re.findall(r"\b(?:19|20)\d\d\b", ref)}
    if said and hit["years"] and not any(abs(y - h) <= 1 for y in said for h in hit["years"]):
        notes.append(f"year should be {hit['year']}")
    if hit["status"] == "RETRACTED":
        return "RETRACTED", "; ".join(["do not use as evidence"] + notes), hit
    if hit["status"] == "EOC":
        return "EOC", "; ".join(["expression of concern: verify before using"] + notes), hit
    if hit["status"] == "CORRIGENDUM":
        return "CORRIGENDUM", "; ".join(["corrected later: verify against the corrected version"] + notes), hit
    if hit.get("preprint"):
        return "PREPRINT", "; ".join(["preprint (not peer-reviewed): check for a published version"] + notes), hit
    return ("FIX" if notes else "OK"), "; ".join(notes), hit


def cmd_verify(a):
    refs = load_refs(a.file)
    if not refs:
        sys.exit("No references found in that file.")
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda r: check_ref(*r), refs))
    rows = [[i, v, note, ref[:300], hit["doi"] if hit else doi, hit["title"] if hit else "", hit["year"] if hit else "", hit["journal"] if hit else ""]
            for i, ((ref, doi), (v, note, hit)) in enumerate(zip(refs, results), 1)]
    if a.out:
        write_csv(a.out, ["n", "verdict", "note", "reference", "doi", "found_title", "found_year", "found_journal"], rows)
    print(f"{len(refs)} references: " + ", ".join(f"{n} {v}" for v, n in Counter(v for v, _, _ in results).most_common()) + "\n")
    problems = [r for r in rows if r[1] != "OK"]
    if problems:
        table(["n", "verdict", "note", "reference"], [[r[0], r[1], r[2], r[3][:110]] for r in problems])
    years, now = [r[6] for r in rows if isinstance(r[6], int)], date.today().year
    if years:
        print(f"\nAge of the {len(years)} dated references: {sum(y > now - 3 for y in years)} from the last 3 years, {sum(y > now - 5 for y in years)} from the last 5, "
              f"{sum(y <= now - 5 for y in years)} older (each older one should be a landmark, a method, a guideline or a data source).")
    print("OK means the reference is real and matches. It does not mean the paper supports your sentence: read it for that.")


# ---------- command line ----------

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("search")
    p.add_argument("query", help='for example: \'("skin cancer" OR melanoma) AND sepsis\'')
    p.add_argument("--years", type=int, default=3, help="how many years back (default 3)")
    p.add_argument("--from", dest="since", help="start date YYYY-MM-DD, instead of --years")
    p.add_argument("--to", help="end date YYYY-MM-DD (default today)")
    p.add_argument("--max", type=int, default=50, help="papers to fetch from each database (default 50)")
    p.add_argument("--landmarks", type=int, default=10, help="also fetch this many most-cited older papers (default 10, 0 for none)")
    p.add_argument("--sources", default="pubmed,europepmc,openalex,arxiv")
    p.add_argument("--out", default="research", help="library folder (default: research)")
    p.set_defaults(fn=cmd_search)
    p = sub.add_parser("rising")
    p.add_argument("field")
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--least", type=int, default=5, help="ignore keywords with fewer papers than this")
    p.add_argument("--top", type=int, default=25)
    p.set_defaults(fn=cmd_rising)
    p = sub.add_parser("trend")
    p.add_argument("topics", nargs="+")
    p.add_argument("--days", type=int, default=30)
    p.set_defaults(fn=cmd_trend)
    p = sub.add_parser("map")
    p.add_argument("folder", nargs="?", default="research")
    p.add_argument("--top", type=int, default=40)
    p.set_defaults(fn=cmd_map)
    p = sub.add_parser("journals")
    p.add_argument("query")
    p.add_argument("--years", type=int, default=3)
    p.add_argument("--top", type=int, default=20)
    p.add_argument("--out", help="also save as CSV")
    p.set_defaults(fn=cmd_journals)
    p = sub.add_parser("verify")
    p.add_argument("file", help=".bib, .ris, .docx, .md, .txt or .pdf")
    p.add_argument("--out", help="also save as CSV")
    p.set_defaults(fn=cmd_verify)
    a = ap.parse_args()
    try:
        a.fn(a)
    except SourceError as e:
        sys.exit(f"Stopped: {e}")


if __name__ == "__main__":
    main()
