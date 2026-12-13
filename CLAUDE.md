# CLAUDE.md

## Project Overview

[Fill in: one paragraph describing the research project, field, and main writing goals.
Include advisor names, institution, and current active manuscript.]

Advisors: [Fill in: Professor Names, Institution]

## Repository Structure

```
writing/          LaTeX writing projects (w00001, w00002, ...)
literature/       Reference PDFs and TeX sources (b00001, b00002, ...)
  pdf_papers/     Papers, organized by topic subfolder
  pdf_books/      Book chapters
  tex/            TeX sources of manuscripts (e.g., collaborator drafts)
experiments/      Numerical experiments and simulations (e00001, ...)
drafts/           Email drafts and planning notes for advisor communication
feedbacks/        Advisor feedback notes and revision records
prompt/           Reusable prompt templates (c000, c001, ...)
TIMELINE.md       Research timeline, advisor meetings, reading log
```

## Active Writing Project

[Fill in: short project ID and topic. Update as the active project changes.]

Path: `writing/w0000X_project_name/`

**Current focus:** [Fill in: which section, theorem, or revision pass is active]

**Current structure:**
[Fill in: numbered list of section folders, e.g.:
1. Introduction (`01_introduction`)
2. Problem Setup (`02_problem_setup`)
3. Main Results (`03_main_results`)
4. Proof (`04_proof`)
5. Simulations (`05_simulations`)
6. Conclusion (`06_conclusion`)]

**Build:** `cd writing/w0000X_project_name && python3 build.py`

## Prompt Templates

Files in `prompt/` are reusable prompts invoked by ID:
- **c000** — Write a structured Markdown reading review for a paper
- **c001** — Read a proof from literature and write a proof sketch into a writing project
- **c002** — Split/modularize a large LaTeX manuscript into sections
- **c003** — Register a new paper in `literature/`, with arXiv PDF and TeX source download when available
- **c004** — Write a full LaTeX reading review with TikZ dependency graph
- **c005** — Style checklist for abstracts and introductions
- **c006** — Style checklist for theorem statements, proofs, and mathematical exposition
- **c007** — Checklist for typed commit subjects and detailed commit bodies
- **c008** — Experiment structure guideline (stable `src/` kernel, frozen
  `scripts/exps/` campaigns, immutable `runs/`); worked example is
  `experiments/e00001_damped_oscillator`
- **c009** — Register a paper from its title alone (identify, fetch, and add to
  `literature/`); the title-only sibling of c003
- **c010** — Freeze a computational claim as a runnable verification script, with a
  scope line, positive controls, and an explicit `NOT ASSERTED` block
- **c011** — Measurement and control checklist: what a control must be able to
  fail at, fixing acceptance criteria before seeing numbers, noise floors, and
  recording an obstruction whenever a branch is closed
- **c012** — Attempt tree: keep a judged record of what was tried, with kill
  conditions written before the work and obstructions registered at close
- **c013** — Making a practice survive: the adoption decay curve, why what fires
  unasked outlives what must be remembered, retiring on measurement, and why a
  number written about a growing artefact goes stale in silence
- **c014** — Make the corpus retrievable: recording and retrieving are two
  separate builds, ranking on the right field per class of artefact, validating
  a retriever on the misses you actually made, and translating a record into the
  vocabulary you will later query in
- **c015** — Paper sprint: Actor writes, independent Critics review, a Steward
  records accept/reject with a reason for every item; 60-minute timeline,
  checkpoint uploads, and the mathematical-honesty rules the run surfaced
- **c016** — The decisive first calculation: before committing to a problem, run
  the one calculation that decides whether it is new, and agree on the physical
  meaning of the model first
- **c017** — Writing with a human author: propose, get a yes, edit, build venue PDF
  plus a diff against the last approved baseline (`tools/paperdiff.py`), commit the
  step alone; never remove content or reword the owner's text unasked
- **c018** — Empirical short paper checklist, section by section
- **c019** — Figures and captions: spec and reference image before drawing; every
  evidence figure names its claim; figure scripts load cached results
- **c020** — Review in reading order: feed one reviewer the document part by part
  (a filtration), never all at once; check every forward promise at the end
- **c021** — Course project deliverables: requirements audit from every source,
  short report plus long appendix, one self-testing archive, video cut from its transcript
- **c022** — Long-lived experiment campaign: every state restorable, every intervention
  verified at the subject and ledgered, main line defined and conditions frozen before counting
- **c023** — Physical robot beside its simulator: every number a fact or a marked estimate,
  one interface in raw units, hard rules for irreversible moves, confirm-before-print
  fabrication, scoring instruments validated, rehearse by teleop then wipe
- **c024** — Operating a real device remotely: every motion bounded by the wall clock, not a
  sensor; bus-freeze recovery written in advance; channels, directions and ranges checked by a
  second observer; states read from trends; the real server imports the simulator's interface

Usage: "perform c000 on b00006 chapter 3" means run the reading review prompt on that source.

## Key References

[Fill in: table of frequently cited papers and their repo IDs, e.g.:

| ID | BibTeX key | Notes |
|----|-----------|-------|
| b00001 | vaswani2017attention | Attention Is All You Need (example paper) |
]

## Literature Storage Convention

Papers are stored in `literature/pdf_papers/` organized by topic subfolder.

For each paper, **prefer storing the arXiv TeX source** alongside the PDF, because TeX
is directly searchable for equation numbers, theorem labels, and proof structure. PDF is
used only when no arXiv preprint exists.

When an arXiv TeX source is available, it is stored in a `tex_source/` subfolder within
the paper's folder.

Each paper has two identifiers recorded in `literature/bibliography.jsonl`:
- `id`: repo ID (e.g., `b00001`)
- `bib_key`: BibTeX key used in writing projects (e.g., `vaswani2017attention`)

**When the user refers to a paper by its bib key**, always look up the local path in
`literature/bibliography.jsonl` and read the file directly — do not fetch from the web.

## Conventions

- BibTeX keys must match between `literature/bibliography.jsonl` and per-project
  `references.bib` files
- Do not use internal IDs (b000xx, w000xx) in LaTeX prose — use proper citations
- Section folders use snake_case with numeric prefix (e.g., `03_main_results/`)
- Each section folder contains `section.tex` with `% !TeX root = ../../main.tex` header

## Workflow Preferences

- Always build and verify after LaTeX edits: `python3 build.py`
- Keep mathematical writing precise and concise; prefer short paragraphs and display
  equations
- When reorganizing sections, update both folder names and `main.tex` \input paths
- Commit sources, not builds: `.tex`, `.bib`, figure scripts and their data. Built PDFs,
  latexdiff outputs, zips and script-rendered figures are rebuilt, not committed (one
  project reached 1.4 GB, nearly all of it one `main.pdf` committed 70 times). A milestone
  (submitted, camera-ready, sent to a co-author) goes into `releases/<date>_<what>/` with a
  git tag on the commit that built it. If a repository still grows too large, remove the big
  files in a commit and keep their sources; that does not shrink history, which only a
  rewrite does (it changes every hash, so agree on it first)
- Commit meaningful source changes only; do not add unrelated caches or artifacts
  unless they are already intentionally tracked
- Use `TIMELINE.md` to track research progress, advisor feedback, and next steps
- Commit through `python3 tools/commit.py`, with a `Cycle: #N` trailer on every work unit.
  It refuses an over-long subject, a missing trailer, and an overdue lookback, and parks the
  message rather than destroying it. The refusals exist because each of these rules was first
  written down, obeyed for a while, and then quietly dropped
- Every fifth work unit, run `python3 tools/lookback.py` and answer its four questions in
  writing into `SPRINT.md`. This is the single highest-yield habit in this repository; `commit.py`
  will not let a sixth unit through without it
- Record anything deferred in `TODO.md`, not in prose. `lookback.py` prints it, which is the
  only reason it gets read
- Before claiming what a source says, check it: `python3 tools/citecheck.py <main.tex>` for
  quotations and the reference denominator, `python3 tools/source.py <bib_key> "<phrase>"` to
  read the passage at first hand. A reference you cite but do not hold gets a `metadata_only`
  entry in `bibliography.jsonl` with a `verified_against` field naming what you checked it
  against
- Read `tools/README.md` once, and each tool's docstring when you first use it. The docstrings
  carry the failures the tools were built from, which is the part worth transferring
- During a revision round, every edit goes through `\add{}` / `\del{}` from `writing/revision.sty`.
  Never delete base text outright. `python3 build.py` produces `main.pdf` (marked up) and
  `main_clean.pdf` (what you submit); `python3 tools/markupcheck.py <project>` then checks that the
  markup is an honest diff against the ref in that project's `REVISION_BASE`. Freeze the base when
  the round starts, move it when the round is accepted and the markup is cleared
- Commit messages should always use a typed subject line; see
  `prompt/c007_commit_message_checklist.md` for the full prefix list
- When a session touches several distinct areas, split into multiple focused commits
  rather than one large bundle
- Commit messages should always include a blank line plus a detailed flat bullet-point
  body explaining what changed, why it changed, and any rebuilt artifacts or synced
  outputs

## Writing Preferences

- Keep claims precise: name the exact theorem or result; do not oversell
- When discussing literature or proofs, explicitly distinguish between:
  - facts already present in the manuscript or cited literature
  - inferences or judgments based on those facts
- For explanations to the user, [Fill in: preferred language]
- In introductions, prefer citation-only style; avoid using people's names in prose
- For proof writing, prefer concrete mathematical language over abstract wording;
  step titles should say exactly what quantity is being bounded and on which domain
- Use `aligned` chains whenever they make a proof easier to read

[Fill in: any additional domain-specific or project-specific writing conventions]
