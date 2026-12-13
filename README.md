# Research Project Template

A template for AI-assisted academic research projects. Clone or use as a GitHub Template
to bootstrap a new project with a consistent folder layout, LaTeX writing infrastructure,
literature management, and reusable AI prompt library.

## Folder Layout

```
CLAUDE.md         — project instructions for Claude Code (fill in before first session)
TIMELINE.md       — research log, advisor meetings, reading log, and active todo list
writing/          — LaTeX writing projects (w00001, w00002, ...)
  catalog.jsonl   — registry of all writing projects
  w00001_*/       — paper template (article/conference, 6-section)
  w00002_*/       — report/survey template (papercode/personcode clickable links)
  w00003_*/       — worked sample note: builds to a 2-page PDF, includes a
                    figure copied from experiment e00001 (the experiment→paper bridge)
literature/       — paper library and metadata
  bibliography.jsonl  — lightweight metadata index for all registered papers
  pdf_papers/     — papers, organized by topic subfolder
  pdf_books/      — book chapters
  tex/            — TeX sources of manuscripts (collaborator drafts, arXiv sources)
experiments/      — numerical experiments and simulations (e00001, ...)
  catalog.jsonl   — registry of all experiments
  e00001_*/       — worked sample experiment (c008 layout: src/ kernel,
                    scripts/exps/ campaigns, immutable runs/); runnable
drafts/           — email drafts and planning notes for advisor communication
                    (d0001 sample included)
feedbacks/        — advisor feedback notes and revision records
                    (f0001 sample included)
prompt/           — reusable AI prompt templates (c000–c024)
tools/            — programs that enforce the practices, rather than describing them
  commit.py       — commits with the rules checked BEFORE the commit exists
  lookback.py     — every fifth work unit, re-check the previous five in writing
  todo.py         — the open-debt list, printed on that same schedule
  citecheck.py    — quotations must be in the cited work; prints the denominator
  lit_index.py    — literature/ must be a bijection with bibliography.jsonl
  source.py       — what a cited work says, by bib key, in one call
  verify_arxiv.py — check arXiv ids against real titles before downloading
  paperdiff.py    — change PDF against the last APPROVED baseline; freeze on approval
  to_acm.py       — write in article, generate the acmart venue file (citation order optional)
  termcheck.py    — retired terms from GLOSSARY.md, in the text and in figure-script labels
SPRINT.md         — process log: what the process did and what it got wrong
TODO.md           — open debts, read aloud by tools/lookback.py
```

Each tool's docstring explains the failure that caused it to exist. See `tools/README.md`
for why they are programs and not lines in `CLAUDE.md`: a rule that depends on remembering
is not a rule.

`ARC.md` is the reconstruction of the project these were distilled from, taken from its git
history rather than from its own account of itself, and including what it got wrong: fifteen
experiments that stopped with no written ending, a catalog that still marks three of them active,
a two-month gap nothing records, and a front door that described the repository as paused for
three months while it ran. Read it before deciding these tools are overhead. They will look like
overhead until you have paid for one of them yourself.

## Quick Start

**Day 1 — repo setup:**
Open `TIMELINE.md` and work through the *Getting Started — Repo Setup* checklist.
It walks you through filling in `CLAUDE.md`, renaming the template folders to your
project names, registering your first papers, and building your first LaTeX draft.

**Ongoing — AI prompts:**
The `prompt/` folder contains reusable prompt templates. Invoke them by ID in a
Claude Code session:

| ID | Purpose |
|----|---------|
| `c000` | Write a Markdown reading review for a paper |
| `c001` | Read a proof from literature and write a proof sketch |
| `c002` | Split a monolithic LaTeX file into modular sections |
| `c003` | Register a new paper (downloads arXiv PDF + TeX source automatically) |
| `c004` | Write a full LaTeX reading review with TikZ dependency graph |
| `c005` | Abstract and introduction style checklist |
| `c006` | Proof and mathematical writing checklist |
| `c007` | Commit message checklist |
| `c008` | Experiment structure guideline (stable kernel + frozen campaigns + immutable runs) |
| `c009` | Register a paper from its title alone (identify + fetch + add to `literature/`) |
| `c010` | Freeze a computational claim as a runnable verification script |
| `c011` | Measurement and control checklist (falsifiable controls, pre-fixed criteria, noise floors, recorded obstructions) |
| `c012` | Attempt tree: judged record of what was tried, with verdicts and registered obstructions |
| `c013` | Making a practice survive (adoption decay, triggers vs habits, retiring on measurement, numbers that go stale) |
| `c014` | Make the corpus retrievable (ranking per artefact class, validating on real misses, recording for later retrieval) |
| `c015` | Paper sprint: actor, independent critics, steward decision table, 60-minute timeline |
| `c016` | The decisive first calculation: run the one check that decides novelty before committing to a problem |
| `c017` | Writing with a human author: the approval loop (one step, diff vs last approved, explicit yes, commit), and planning the season |
| `c018` | Empirical short paper checklist: abstract in six moves, RQs in place, claim-sentence Results, why-Discussion, wording |
| `c019` | Figures and captions: spec and reference image first, axes and panels, one-sentence pipeline captions, one claim per evidence figure, cached figure scripts |
| `c020` | Review in reading order: one reviewer fed part by part (a filtration), forward promises checked at the end |
| `c021` | Course project deliverables: requirements audit, short report and long appendix, one self-testing archive, presentation video |
| `c022` | Long-lived experiment campaign: restorable states, interventions verified and ledgered, lineage and freeze before counting |
| `c023` | Physical robot beside its simulator: facts vs estimates, one raw-unit interface, irreversible-move rules, fabrication loop, validated instruments, teleop then wipe |
| `c024` | Operating a real device remotely: wall-clock-bounded commands, bus-freeze recovery, second-observer checks, states by trend, a real server that imports the simulator's interface |

Example: *"perform c003 on arXiv:2301.12345"*, *"perform c009 on 'Attention Is All You Need'"*, or *"perform c000 on b00005"*.

**Writing projects:**
- `w00001_project_name/` — paper template (article class; swap for IEEEtran or similar)
- `w00002_report_template/` — survey/report template with clickable `\papercoderef`
  and `\personcoderef` cross-references and a TikZ citation graph placeholder
- `w00003_sample_note/` — a small worked note that actually builds

**Build:**
```bash
cd writing/w00001_project_name
python3 build.py
```

## Worked samples (end-to-end)

The repo ships a runnable example that threads all four areas together, so a new
user can see the intended pipeline before filling in their own project:

1. **Experiment** — `experiments/e00001_damped_oscillator` runs three campaigns
   (`bash scripts/exps/AA.sh` …) from one stable `src/` kernel, writing immutable
   `runs/` outputs. Follows `prompt/c008`.
2. **Figure → paper** — the flagship figure is copied from `runs/latest/` into
   `writing/w00003_sample_note/figures/` (the single traceable bridge).
3. **Writing** — `w00003_sample_note` builds to a 2-page PDF citing one reference
   (`b00002` in `bibliography.jsonl`).
4. **Feedback loop** — `feedbacks/f0001_*` and `drafts/d0001_*` show the advisor
   feedback and email formats, tied to the same note.

## Notes

- `bibliography.jsonl` uses `b00001`-style IDs. See `literature/README.md` for the
  full field schema and the arXiv TeX source convention.
- Experiment `runs/` folders are gitignored (never commit run outputs). A paper
  figure enters a manuscript only by an explicit copy into
  `writing/<project>/figures/`.
- `CLAUDE.md` is read by Claude Code at the start of every session — keep it current.
