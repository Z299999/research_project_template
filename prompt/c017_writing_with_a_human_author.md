# Writing a Paper With a Human Author: the Approval Loop

**When to use.** A person owns the paper and approves every step: an operator, a first author, or
an advisor. You draft, revise, build and check. This differs from `c015`, where agents judge each
other inside a time box. Here one person's judgement is the gate, and the main risk is acting on
something that person did not ask for.

This protocol comes from a short double-blind empirical paper written over six weeks with one
operator and one co-author, about 285 commits. 89% of the commits fell in the last four days.
Every rule below exists because breaking it cost a redo.

## Main Principle

**Every expensive mistake was acting with confidence on something not checked at that moment:**
- a fact recalled instead of read;
- a request type assumed instead of confirmed;
- a standing rule applied after a newer instruction had overtaken it.

The loop below puts a check in front of each of these.

## 1. The loop, one step at a time

1. **Propose** the change in the person's language, with your recommendation. When asked "what do you think?", give an opinion and its evidence once. Then do what they decide.
2. **Edit** only after an explicit yes.
3. **Build** two PDFs:
   - the clean PDF in the venue class;
   - a diff against the last approved baseline (`tools/paperdiff.py`; `tools/to_acm.py` gives the venue class).
4. **Send both and wait.** Approval of one step does not carry over to the next.
5. **Commit that step alone**, then freeze the baseline (`paperdiff.py --freeze`).

The baseline is always the **previous approved version**, chosen by the tool. It is never an older version that an earlier request once named. Two redo posts came from diffing against the wrong baseline.

## 2. Hard rules

- **Never remove content unasked.** That covers a cut for length, a dropped citation, and a "redundant" sentence.
  - Report the page count instead and wait for the word "cut".
  - Log every approved cut, with its sources, in `drafts/cut_for_longer_version.md`. The cuts become the longer version.
- **Their text is theirs.** On text the person pastes, change only the words they name, plus grammar. Say so if you think more should change; don't do it.
- **Confirm the deliverable type in one line before building.** Ambiguous pairs that each caused a redo:
  - a new *post* or a new *paper version*;
  - *structure* or *draft*;
  - *summary* or *full translation*;
  - which version the diff compares against;
  - a layout nobody asked for (splitting a figure by research question).
- **Walk-throughs are complete.** "Go through the Results" means every paragraph, translated fully and exactly, not a summary of two of them. "Why did you write this?" means sentence by sentence.
- **Tell voices apart.** Record whether a comment comes from the owner or from a co-author. Crediting the owner's words to the co-author was taken as a real error.
- **Outward actions need a fresh yes:** email, posting, and messages to co-authors. A standing "notify the co-author" rule produced emails the owner later considered a disturbance to the co-author. The emails could not be recalled.
- **Never declare done early.** When the person gives a night for a task, use the night.

## 3. Checks that catch your own slips

- **After any scripted edit:**
  - run `git diff --stat` and grep the new text before you commit;
  - keep a numbered baseline before a regex touches the source.

  In the recorded run, one commit claimed an abstract change that its script had failed to make, and one regex swallowed captions.
- **Before sending a PDF**, rebuild it and check its timestamp. A stale PDF shown to the owner costs more than a rebuild.
- **Facts come from a file and a commit**, never from memory. See `c010` and `c011`.
  - Ask the session or person who owns the data.
  - Before you name a pattern ("they took turns"), run the null test.
  - In the recorded run, about 20 claims stated from memory had to be retracted.
- **Deadlines:** convert AoE to local time explicitly each time. One miscount told the owner that 1.5 h remained when 5 h did.
- **Forms the person pastes:** read them as layout first. A pasted web form's columns are not its fields.

## 4. Plan the season, not just the step

The recorded run lost most of its time to ordering, not to writing:

| What happened | Cost | Do instead |
|---|---|---|
| Results usable 2 days before the deadline | the framing changed on deadline day; overnight analyses went to the cut log | Results freeze at week −3. Until then, write a skeleton with `[number from <experiment>]` markers. |
| Draft format changed six times (bullets → long article → structure → outline+PDF → one-line outline → word-by-word → final cut) | each change reset the review | Agree on the sequence at the start: claims → outline → article → venue → cut. |
| Vocabulary settled in the final hours | three figures re-rendered | Write a glossary in week one; `tools/termcheck.py` holds it. |
| Figures redrawn 15–40 times on taste | a third of all commits | Start each figure from a one-paragraph spec plus a reference image the owner likes (their own earlier poster or slides worked best). |
| Co-author feedback came in bulk at a meeting 2.5 h before the deadline | rushed, correct changes | Give the co-author a complete rough draft at week −2. |
| Venue build first run 26 h before; review line numbers found 1 h before | near miss | Venue PDF as the default output from day one (`tools/to_acm.py`). |
| Supplementary video and project page planned three times, then dropped | effort in two other sessions | Decide go/no-go on supplements together with the scope. |
| Integrity checkers available but never run | 19 data corrections found by hand | Put `quantcheck`, `countcheck`, `dupclaim`, `citecheck` and `termcheck` in the pre-version gate. |

## 5. When the numbers come from a separate experiment

The recorded run had a second agent running the experiment, with facts flowing one way into the paper. Both sides later found that the costliest errors were the same ones: numbers sent before it was settled which runs count.

- **Claims, not figures.** A request names the claim it supports ("panel C must show X at time Y"), so the experiment knows which accuracy matters. One week before the results freeze, the paper side sends a one-page claims list, and mining stops at that list.
- **One lineage file, owned by the experiment.** It lists which runs, branches, windows and exclusions count. Write it before the first number goes out. Every count script reads it, and the paper's source log cites it by commit. In the recorded run, four corrections to the paper traced to its absence.
- **Per condition and per rule window.** Ask for a number per condition, and per window when the rules changed mid-run. A pooled total is asked for only when the claim is about the pool. A before/after window holds exactly one change.
- **Definitions before counts.** Agree what counts as a death, a success or the main line before asking how many there were.
- **One glossary before any render.** Text, figure labels and file names share it.
- **Conditions freeze a week before the results do.** A later change becomes a new named condition. Live edits to the world are logged as timestamped events that the analysis reads.

## Checklist (each step)

- [ ] Deliverable type restated and confirmed
- [ ] Change proposed with a recommendation; explicit yes received
- [ ] Only the named words changed in the owner's text; nothing removed unasked
- [ ] Scripted edits verified to have landed
- [ ] Clean venue PDF and diff against the last approved baseline built fresh and sent
- [ ] Approval received; the step committed alone; baseline frozen
- [ ] Approved cuts logged with sources
