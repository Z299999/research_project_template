#!/usr/bin/env python3
r"""Every term the authors retired, wherever it survives: in the text AND in the figure scripts.

A short empirical paper settled its vocabulary in the last three hours before the deadline. A
co-author meeting replaced three everyday words for the setting, a region in it and what a task
yielded with words that were more precise and less common. The text was changed with a search.
The figures were not: their labels still carried the old words until the person reviewing the
figures spotted them, and three figures were re-rendered with less than three hours left. A
label inside a PNG is invisible to a grep of the .tex, and a figure script is the one source
nobody re-reads when a word changes.

The fix is to fix the vocabulary in week one and then let a program hold it. List the retired
terms in GLOSSARY.md next to main.tex, one per line:

    - room -> testbed
    - cost -> fee                (what a task yields, everywhere)
    - /\bupkeep\b/ -> self-maintenance
    - discuss -> propose         (contribution verbs)

The left side is a word (whole-word, case-insensitive) or a /regex/. Anything after the second
term is a comment. A line in the source that legitimately keeps a retired word carries the marker
`term-ok` (in a TeX comment or a Python comment) and is skipped.

    python3 tools/termcheck.py writing/w0000X_paper                 # *.tex, figures/*.py (string literals only)
    python3 tools/termcheck.py <dir> --also ../../experiments/e00001/scripts

Exit status 1 if anything is found, so it can sit in the pre-version gate. Frozen baselines
(main_v*.tex) and generated diffs (*diff*.tex) are skipped: they are allowed to hold old words.
"""
import argparse
import io
import re
import tokenize
import sys
from pathlib import Path

ENTRY = re.compile(r"^\s*[-*]\s*(/.+?/|[^/>]+?)\s*->\s*([^(#]+?)\s*(?:[(#].*)?$")


def load(glossary):
    rules = []
    for ln in glossary.read_text().splitlines():
        m = ENTRY.match(ln)
        if not m:
            continue
        old, new = m.group(1).strip(), m.group(2).strip()
        if old.startswith("/") and old.endswith("/"):
            pat = re.compile(old[1:-1], re.I)
        else:
            pat = re.compile(r"(?<![\w-])" + re.escape(old) + r"(?![\w-])", re.I)
        rules.append((old, new, pat))
    return rules


def strip_tex_comment(line):
    return re.sub(r"(?<!\\)%.*", "", line)


def py_strings(src):
    """{line: text of the string literals on it}: labels live in strings, not in variable names."""
    out = {}
    try:
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.STRING or getattr(tokenize, "FSTRING_MIDDLE", -1) == tok.type:
                for k, part in enumerate(tok.string.splitlines()):
                    out[tok.start[0] + k] = out.get(tok.start[0] + k, "") + " " + part
    except (tokenize.TokenError, IndentationError):
        out = dict(enumerate(src.splitlines(), 1))
    return out


def files(d, extra):
    out = []
    for p in sorted(d.rglob("*.tex")):
        if p.name.startswith("main_v") or "diff" in p.name or p.name.startswith("_"):
            continue
        out.append(p)
    for root in [d / "figures", *extra]:
        if root.exists():
            out += sorted(root.rglob("*.py"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dir", type=Path)
    ap.add_argument("--glossary", type=Path)
    ap.add_argument("--also", type=Path, action="append", default=[],
                    help="another folder of figure scripts to scan")
    a = ap.parse_args()
    g = a.glossary or a.dir / "GLOSSARY.md"
    if not g.exists():
        sys.exit(f"no {g}: write the retired terms there first (see this file's docstring)")
    rules = load(g)
    if not rules:
        sys.exit(f"{g} has no 'old -> new' lines")
    hits = 0
    scanned = files(a.dir, a.also)
    for p in scanned:
        src = p.read_text(errors="replace")
        lines = src.splitlines()
        if p.suffix == ".py":
            items = sorted(py_strings(src).items())
        else:
            items = [(i, strip_tex_comment(l)) for i, l in enumerate(lines, 1)]
        for i, text in items:
            if "term-ok" in lines[i - 1]:
                continue
            for old, new, pat in rules:
                for m in pat.finditer(text):
                    hits += 1
                    print(f"{p.relative_to(a.dir) if p.is_relative_to(a.dir) else p}:{i}: "
                          f"'{m.group(0)}' -> {new}   | {lines[i - 1].strip()[:90]}")
    print(f"{hits} retired term(s) in {len(scanned)} file(s), {len(rules)} rule(s)")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
