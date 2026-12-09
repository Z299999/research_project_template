#!/usr/bin/env python3
r"""Write in a plain `article`; get the ACM (acmart) version, with a real page count, by program.

Why. A short double-blind paper was drafted in `article` on purpose: the person approving each
step wanted the text right before the layout ("text first, layout later"), and the article build
is fast and forgiving. But the venue's page limit is counted in acmart sigconf, where the same
text runs 10-15% longer. Hand-porting each version is where things drift. So the venue file is
GENERATED, never edited: the article stays the single source, and every version can show its
venue page count on demand. The first venue preview in that project came 26 hours before the
deadline, and the review-mode line numbers were found one hour before it. Run this from day one.

What it changes, and nothing else:
  - the preamble: acmart with the given options; packages acmart already loads, or that fight it
    (geometry, fonts, natbib, hyperref, microtype), are dropped; \newcommand-style macros kept;
  - the abstract moves before \maketitle (acmart requires it);
  - a figure placed with [!h] becomes the teaserfigure (the page-1 figure under the title);
  - every other `figure` becomes `figure*` (full width) unless --keep-column-figures;
  - \bibliographystyle becomes ACM-Reference-Format, or with --citeorder a copy of it whose two
    SORT commands are commented out, so references number [1], [2], ... in order of first
    citation. (Some venues and co-authors expect that; the stock style sorts by author.)

    python3 tools/to_acm.py main.tex main_acm.tex                       # sigconf,anonymous
    python3 tools/to_acm.py main.tex main_acm.tex --options sigconf,review,anonymous --citeorder
    SRC/DST style for tools/paperdiff.py:  --convert "python3 ../../tools/to_acm.py {src} {dst}"

Check before submitting: the options (remove `review` for the final PDF; keep `anonymous` for
double-blind), the PDF metadata author field, and that no URL names a person or institution.
"""
import argparse
import re
import subprocess
from pathlib import Path

DROP = {"geometry", "fontenc", "lmodern", "natbib", "hyperref", "microtype", "times", "mathptmx",
        "inputenc", "zi4", "inconsolata", "libertine", "newtxmath", "newtxtext", "amsmath",
        "graphicx", "xcolor", "color", "booktabs"}
KEEP_LINE = (r"\newcommand", r"\renewcommand", r"\providecommand", r"\DeclareMathOperator",
             r"\setlist", r"\definecolor", r"\newenvironment", r"\newtheorem", r"\def\\")


def make_citeorder_bst(dest_dir):
    src = subprocess.run(["kpsewhich", "ACM-Reference-Format.bst"], capture_output=True, text=True).stdout.strip()
    if not src:
        raise SystemExit("ACM-Reference-Format.bst not found (is acmart installed?)")
    text = Path(src).read_text()
    out, n = [], 0
    for ln in text.splitlines():
        if re.match(r"^SORT\b", ln):
            out.append("% " + ln + "   % commented out: citation order")
            n += 1
        else:
            out.append(ln)
    if n != 2:
        print(f"warning: expected 2 SORT lines in {src}, found {n}")
    head = "% ACM-Reference-Format.bst with its SORT commands commented out: references in citation order.\n"
    (dest_dir / "ACM-Reference-Format-citeorder.bst").write_text(head + "\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("src", type=Path)
    ap.add_argument("dst", type=Path)
    ap.add_argument("--options", default="sigconf,anonymous")
    ap.add_argument("--conference", default="", help=r"text for \acmConference[short]{long}{date}{place}, e.g. 'CONF ''27|Full Name|March 2027|'")
    ap.add_argument("--citeorder", action="store_true")
    ap.add_argument("--keep-column-figures", action="store_true")
    a = ap.parse_args()

    s = a.src.read_text()
    i = s.index(r"\begin{document}")
    pre, body = s[:i], s[i:]
    title = re.search(r"\\title\{(.*?)\}\s*$", pre, re.M)
    pkgs, macros = [], []
    for ln in pre.splitlines():
        m = re.match(r"\s*\\usepackage(\[[^\]]*\])?\{([^}]*)\}", ln)
        if m:
            names = [x.strip() for x in m.group(2).split(",")]
            if not any(n in DROP for n in names):
                pkgs.append(ln.strip())
        elif ln.lstrip().startswith(KEEP_LINE):
            macros.append(ln)
    conf = ""
    if a.conference:
        short, long_, date, place = (a.conference.split("|") + ["", "", "", ""])[:4]
        conf = f"\\acmConference[{short}]{{{long_}}}{{{date}}}{{{place}}}\n"
    head = (f"\\documentclass[{a.options}]{{acmart}}\n\\settopmatter{{printacmref=false}}\n"
            f"\\setcopyright{{none}}\n{conf}" + "\n".join(pkgs) + "\n" + "\n".join(macros) + "\n"
            + (f"\\title{{{title.group(1)}}}\n" if title else "") + "\\author{Anonymous Author(s)}\n")

    body = body.replace("\\maketitle\n", "", 1)
    if r"\begin{abstract}" in body:
        x = body.index(r"\begin{abstract}")
        y = body.index(r"\end{abstract}") + len(r"\end{abstract}")
        abstract, body = body[x:y], body[:x] + body[y:]
    else:
        abstract = ""
    body = body.replace(r"\begin{document}", "\\begin{document}\n" + abstract + "\n\\maketitle", 1)

    t = body.find(r"\begin{figure}[!h]")
    if t >= 0:
        u = body.index(r"\end{figure}", t) + len(r"\end{figure}")
        teaser = (body[t:u].replace(r"\begin{figure}[!h]", r"\begin{teaserfigure}")
                  .replace(r"\end{figure}", r"\end{teaserfigure}").replace("\\centering\n", "", 1))
        body = body[:t] + body[u:]
        body = body.replace(r"\maketitle", teaser + "\n\\maketitle", 1)
    if not a.keep_column_figures:
        body = re.sub(r"\\begin\{figure\}(\[[^\]]*\])?", lambda m: r"\begin{figure*}" + (m.group(1) or ""), body)
        body = body.replace(r"\end{figure}", r"\end{figure*}")
    style = "ACM-Reference-Format-citeorder" if a.citeorder else "ACM-Reference-Format"
    body = re.sub(r"\\bibliographystyle\{[^}]*\}", lambda m: "\\bibliographystyle{" + style + "}", body)
    if a.citeorder:
        make_citeorder_bst(a.dst.resolve().parent)
    a.dst.write_text(head + body)
    print(f"wrote {a.dst} ({a.options}{', citation order' if a.citeorder else ''})")


if __name__ == "__main__":
    main()
