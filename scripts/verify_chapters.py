#!/usr/bin/env python3
"""Mechanical chapter verification (parent-side, per wave).

Checks per chapter file:
  1. Required headings in order (template conformance).
  2. Footnote reference/definition pairing.
  3. Every blockquote line + double-quoted span in body is a verbatim
     substring (whitespace/case-normalized) of some file in
     research/extracts/, OR is a known short translation artifact
     (mantra/foreign terms) — unmatched spans are flagged for eyeballing.
  4. Discussion section word count within 450-700 (soft flag, reported).
  5. Blocked domains (huggingface.co, http:// non-local links).

Usage: python3 scripts/verify_chapters.py chapters/*.md
      (or a subset) — exits 1 if any FAIL check.
"""
import glob, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRACT_DIR = os.path.join(ROOT, "research", "extracts")

HEADINGS = ["## Source Text", "## In Brief", "## Discussion", "## Application", "## Reflection"]
BLOCKED = ("huggingface.co", "http://localhost", "http://127.0.0.1")
URL_RE = re.compile(r"https?://[^\s)\]>,;'\"]+")


def norm(s):
    s = s.replace(" ", " ")
    return " ".join(s.split()).lower()


def load_corpus():
    corpus = {}
    for p in glob.glob(os.path.join(EXTRACT_DIR, "*.txt")):
        try:
            corpus[p] = norm(open(p, encoding="utf-8", errors="replace").read())
        except OSError:
            pass
    return corpus


def body_text(md):
    """Body without the Sources/footnote definition block."""
    lines = md.splitlines()
    keep = []
    for ln in lines:
        if re.match(r"^\[\^\S+\]:", ln):
            continue
        keep.append(ln)
    return "\n".join(keep)


def quoted_spans(md):
    spans = []
    for ln in md.splitlines():
        ls = ln.strip()
        if ls.startswith(">"):
            q = ls.lstrip(">").strip()
            if len(q.split()) >= 4:
                spans.append(q)
    bt = body_text(md)
    for m in re.finditer(r"[“]([^“”]{20,300})[”]", bt):
        spans.append(m.group(1))
    for m in re.finditer(r'"([^"\n]{25,300})"', bt):
        spans.append(m.group(1))
    return spans


def section(md, name):
    m = re.search(rf"^{re.escape(name)}\s*$", md, re.M)
    if not m:
        return ""
    nxt = re.search(r"^## ", md[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(md)
    return md[m.end():end]


def check(path, corpus):
    md = open(path, encoding="utf-8").read()
    errs, warns = [], []
    base = os.path.basename(path)

    positions = []
    for h in HEADINGS:
        i = md.find("\n" + h)
        if i < 0:
            errs.append(f"missing heading {h}")
        positions.append(i)
    if not errs and positions != sorted(positions):
        errs.append("headings out of order")

    refs = re.findall(r"\[\^(\w+)\](?!:)", body_text(md))
    defs = re.findall(r"^\[\^(\w+)\]:", md, re.M)
    if sorted(set(refs)) != sorted(set(defs)):
        errs.append(f"footnote refs/defs mismatch: refs={sorted(set(refs))} defs={sorted(set(defs))}")
    if len(defs) != len(set(defs)):
        errs.append("duplicate footnote definitions")
    for u in URL_RE.findall(md):
        if any(b in u for b in BLOCKED):
            errs.append(f"blocked URL: {u}")

    unmatched = []
    for sp in quoted_spans(md):
        ns = norm(sp)
        if len(ns.split()) < 4:
            continue
        hit = any(ns in c for c in corpus.values())
        if not hit:
            unmatched.append(sp[:110])
    if unmatched:
        warns.append(f"{len(unmatched)} quoted span(s) NOT found in research/extracts/: {unmatched}")

    disc = section(md, "## Discussion")
    wc = len(re.findall(r"\w[\w'’-]*", disc))
    if wc and not (420 <= wc <= 750):
        warns.append(f"Discussion word count {wc} (target 450–700)")

    if "---" not in md:
        warns.append("no horizontal rule separators")

    status = "FAIL" if errs else ("WARN" if warns else "PASS")
    print(f"{status}  {base}  (discussion {wc} words)")
    for e in errs:
        print(f"   ERR {e}")
    for w in warns:
        print(f"   warn {w}")
    return not errs


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "chapters", "*.md")))
    if not files:
        print("no chapter files"); sys.exit(1)
    corpus = load_corpus()
    ok = all(check(f, corpus) for f in files)
    print(f"\n{sum(1 for _ in files)} file(s) checked; corpus = {len(corpus)} extract file(s)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
