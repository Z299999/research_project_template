# Empirical Short Paper: Section-by-Section Checklist

**When to use.** You are drafting or revising a short paper (2–8 pages) that reports an
experiment, such as a simulation study, a system study or an observational study, in front of
reviewers from more than one field. `c005` covers abstract and introduction style in general.
This file is the set of corrections that a human author and a co-author made to such a paper in
its last week, arranged by section, so the next draft starts where that one ended.

## Main Principle

**State the finding first, keep observation apart from interpretation, and claim no more than the
data carry.** Most corrections were one of these three.

## Abstract

Write it in six moves, joined by connectives (*by contrast*, *therefore*):

1. the status quo, meaning how the thing is done now;
2. the contrast that motivates a change, for example from nature, people or another field;
3. *therefore*, what you do differently: the idea;
4. what you did, in one sentence, with no numbers, no procedural detail and no minor components;
5. what emerged: one general sentence per research question;
6. what you propose, and why it matters to the reader's field.

- The motivation must be clear before the method. "Why do it differently at all?" was the question the first abstracts failed to answer.
- No result specific to one experimental detail. "Too specific to the experiment" was the most common objection.
- No absolute words ("never", "always", "only"). They invite hostility from reviewers who know a counterexample.
- No claim stronger than the data. If the agents were seen competing, say they competed. Don't say they "came to regard" one another as anything.
- Count the words against the venue's limit before the last day.

## Choose the framing by the kind of paper

This checklist came from a position paper with hypotheses. A second paper, a short simulation
study of a new control method, applied the checklist as written: it introduced three numbered
hypotheses on the day before its deadline. The owner then reframed it the next day.

- **A method or benchmark paper is results-oriented.** Its "hypothesis" is only "the method works", so do not state H1–H3.
  - End the introduction with one paragraph: "We propose X. In a study of Y it works well in three respects:".
  - Give the respects as a short list. Each item names a regime and the result in it.
  - Each literature paragraph still ends on its gap.
- **A position or explanatory paper keeps hypotheses**, placed and paired as below.
- **Decide the kind in week one.** It sets the introduction, the figure claims (`c019` §5) and the discussion headings.
- **Open the first sentence of the abstract and the introduction at the level of the field.** Start with the broad problem, then narrow to the specific method. A first sentence that names the technique reads as too deep.

## Introduction

- Each paragraph runs literature → gap → the research question or hypothesis that gap motivates, in place.
  - Do not keep a detached block of RQs at the end. Co-authors read that as weak coherence.
  - Hypotheses come in pairs (H and its rival H′) when the data could support either.
- Keep "in our study…" sentences out of the literature paragraphs. Scattered across them, they read as fragments. Gather them in the design section, or in one paragraph.
- Name the contributions strongly and by kind: *a philosophy / position*, *evidence*, *a proposal*. Avoid "observations" and "a discussion".
- Make results the subjects of sentences, not people. Write "Reward shaping speeds learning…", not "Smith showed…". A name belongs only where the result carries it (a named law or system).

## Experiment design

Order: overview → system or agent design → environment and rules → procedure or development → **measures**.

- The overview says how the design answers the RQs, in three or four sentences. It is not a summary of the whole paper.
- Measures name exactly what Results report, no more. If a measure is cut from Results, cut it here as well.
- Rules of the setup (what the environment did, when it changed) belong here, not in Results.
- Disclose every intervention and departure from the protocol here, in one or two plain sentences, for example a message sent by hand or an earlier phase set aside.

## Results

- **Open each paragraph with a full claim sentence.** A reviewer should know the finding before reading the evidence. Do not use a noun-phrase heading or half a sentence.
- Report phenomena only. Interpretation, takeaways and "why" go to the Discussion.
- Report the clearest results, not everything. A co-author called the full version "a lab report".
- Each paragraph should read on its own: give the before and after of any change, with units.
- Avoid evaluative words ("the most skilled", "cleverly"). If one is needed, mark it as your judgement.
- Pair a quotation or anecdote with a count, so it is not an anecdote alone.
- Every symbol, circled number or panel letter in the text must exist in a figure, and the reverse.

## Discussion

- Open with one sentence on what was done. Do not use a "Summary" heading.
- One paragraph per hypothesis. Explain *why* it held or failed, with references, and do not restate the Results.
- Headings are statements, not "Why…?" questions.
- When the evidence cannot show that the idea beats the baseline, say what it *does* offer, for example a method or a direction. Do not hint at superiority.
- Keep safety (or risk) and impact in separate paragraphs. A safety claim needs your own evidence behind it, not only citations.
- Link to the theories of the readers' fields named in the Introduction. Do not write generic "this echoes psychology".
- Under a tight page budget, drop Limitations, Position or Conclusion paragraphs before cutting evidence. A strong impact paragraph can end the paper. Move disclosures to the design section.

## Wording

- **Strong verbs** for your own contribution: *propose*, *show*, *contribute*. Not *discuss*, *offer* or *explore*.
- **Italicise a named new concept** once it is named.
- **Choose precise, less common terms** for the key objects (a word that only means your thing), and fix them in a glossary in week one (`tools/termcheck.py`). Text and figure labels must agree.
- **Use common words for everything else** ("self-maintenance", not "upkeep").
- **Drop numbers that carry no meaning** ("a small society of agents", not "three agents" when the count is not the point).
- Avoid "others" for other researchers; name the group.

## Final pass (day −1)

- [ ] Figures, tables, sections and panels numbered from 1 in order of first reference
- [ ] References numbered in citation order, if the venue or co-authors expect it (`to_acm.py --citeorder`)
- [ ] Every figure and panel reference resolves and points at the right panel
- [ ] Anonymity checked: author fields, PDF metadata, acknowledgements, URLs, self-citations in the third person
- [ ] Final build without review line numbers
- [ ] Abstract within the word limit; alt-text for each figure drafted for the submission form
- [ ] Claim checks run: `quantcheck`, `countcheck`, `dupclaim`, `termcheck`, `citecheck`
