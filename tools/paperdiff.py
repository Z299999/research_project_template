#!/usr/bin/env python3
r"""A change PDF against the last APPROVED baseline, and the baseline frozen only on approval.

When a person approves each step of a revision, every step ends the same way: here is the clean
PDF, here is what changed since the version you last approved. The project this was taken from
did that by hand twenty-seven times in thirty hours, and it went wrong in three ways that each
cost a redo:

  the diff was made against the wrong baseline, twice (an older version that an earlier request
  had named, after the reviewer had moved on to "against the previous one");

  the diff was made in the draft class while the reviewer reads the venue class, so the pages
  shown were not the pages submitted; the fix was to convert BOTH sides first, then diff;

  a figure whose file name changed appeared twice in the diff (old struck out, new added), the
  extra float pushed everything after it a page down, and the diff looked like a layout disaster.

So the baseline is chosen by the program, not by memory: the newest `main_v*.tex` (natural
order: v9 < v10 < v13a < v13b < v13za), unless --base names one. And a new baseline is written
only by --freeze, which you run after the person says yes, never before.

    python3 tools/paperdiff.py writing/w0000X_paper                   # main.tex vs newest main_v*.tex
    python3 tools/paperdiff.py <dir> --base main_v12.tex --label wording
    python3 tools/paperdiff.py <dir> --convert "python3 make_venue.py {src} {dst}"   # diff in venue class
    python3 tools/paperdiff.py <dir> --drop-old-figures              # old \includegraphics not shown
    python3 tools/paperdiff.py <dir> --freeze                        # after approval: main.tex -> next main_vN.tex

Output: <dir>/main-diff-<label>.pdf (and .tex). Deleted text red and small, added text blue
(latexdiff CFONT), which survives citations and maths where \sout does not; --strike uses ulem's
\sout for deletions instead.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


def natural_key(p):
    m = re.match(r"main_v(\d+)([a-z]*)\.tex$", p.name)
    if not m:
        return (-1, "")
    suffix = m.group(2)
    # v13 < v13a < ... < v13z < v13za
    return (int(m.group(1)), (len(suffix), suffix))


def baselines(d):
    return sorted((p for p in d.glob("main_v*.tex") if natural_key(p)[0] >= 0), key=natural_key)


def next_name(d):
    bs = baselines(d)
    if not bs:
        return "main_v1.tex"
    n = natural_key(bs[-1])[0]
    return f"main_v{n + 1}.tex"


def run(cmd, cwd, quiet=True):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=quiet, text=True)
    return r.returncode


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dir", type=Path)
    ap.add_argument("--new", default="main.tex")
    ap.add_argument("--base", help="baseline file; default: newest main_v*.tex")
    ap.add_argument("--label", help="output name main-diff-<label>.pdf; default: <base>-to-now")
    ap.add_argument("--convert", help='command template converting {src} to {dst}, run on both sides')
    ap.add_argument("--drop-old-figures", action="store_true",
                    help="remove deleted \\includegraphics lines so a renamed figure is not shown twice")
    ap.add_argument("--strike", action="store_true", help="deletions as red \\sout (ulem) instead of small red")
    ap.add_argument("--no-build", action="store_true")
    ap.add_argument("--freeze", action="store_true", help="copy main.tex to the next main_vN.tex and stop")
    a = ap.parse_args()
    d = a.dir.resolve()

    if a.freeze:
        dst = d / next_name(d)
        shutil.copy2(d / a.new, dst)
        print(f"frozen: {a.new} -> {dst.name}  (the next diff compares against this)")
        return

    if a.base:
        base = d / a.base
    else:
        bs = baselines(d)
        if not bs:
            sys.exit("no main_v*.tex baseline; run with --freeze once the current text is approved")
        base = bs[-1]
    label = a.label or f"{base.stem.replace('main_', '')}-to-now"
    print(f"baseline: {base.name}   new: {a.new}")

    old, new = base.name, a.new
    if a.convert:
        for src, dst in ((old, "_pd_old.tex"), (new, "_pd_new.tex")):
            if run(a.convert.format(src=src, dst=dst), d) != 0:
                sys.exit(f"convert failed on {src}")
        old, new = "_pd_old.tex", "_pd_new.tex"

    out = d / f"main-diff-{label}.tex"
    cmd = ["latexdiff", "--type=CFONT", "--flatten", old, new]
    r = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("latexdiff failed:\n" + r.stderr[-2000:])
    tex = r.stdout

    if a.drop_old_figures:
        kept = [l for l in tex.splitlines()
                if not (r"\includegraphics" in l and re.search(r"\\DIFdel(FL)?\{", l))]
        dropped = tex.count("\n") + 1 - len(kept)
        tex = "\n".join(kept) + "\n"
        print(f"dropped {dropped} deleted-figure line(s)")
    if a.strike:
        tex = tex.replace(r"\begin{document}",
                          "\\usepackage[normalem]{ulem}\n"
                          "\\renewcommand{\\DIFdel}[1]{{\\protect\\color{red}\\sout{#1}}}\n"
                          "\\renewcommand{\\DIFadd}[1]{{\\protect\\color{blue}#1}}\n"
                          "\\begin{document}", 1)
    out.write_text(tex)
    print(f"wrote {out.name}")
    if a.no_build:
        return

    stem = out.stem
    run(["pdflatex", "-interaction=nonstopmode", stem], d)
    run(["bibtex", stem], d)
    run(["pdflatex", "-interaction=nonstopmode", stem], d)
    rc = run(["pdflatex", "-interaction=nonstopmode", stem], d)
    pdf = d / f"{stem}.pdf"
    log = (d / f"{stem}.log").read_text(errors="replace") if (d / f"{stem}.log").exists() else ""
    m = re.search(r"Output written on .*?\((\d+) pages?", log)
    undefined = len(re.findall(r"Citation `[^']+' .*undefined", log))
    print(f"{pdf.name}: {m.group(1) if m else '?'} pages, exit {rc}, undefined citations {undefined}")
    if not pdf.exists() or undefined:
        sys.exit("check the log before sending this diff to anyone")
    for f in ("_pd_old.tex", "_pd_new.tex"):
        (d / f).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
