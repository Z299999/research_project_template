# Review in Reading Order (a Filtered Review)

**When to use.** An agent reviews a paper, a report or a proposal: a critic in `c015`, a
pre-submission check in `c017`, or any "read this and tell me what is wrong". Use this every time
the reviewer is a model that would otherwise get the whole document in one prompt.

## Main Principle

**At position t the reviewer has read only what comes before t.** Think of a filtration in a
stochastic process: at time t you can see the past, not the future. A human referee reads a paper
that way. A model given the whole PDF has read the present and the future together. It resolves
an undefined term from a later section without noticing, and it never feels a claim arrive before
its evidence. So it cannot report what a reader stumbles on, and that is most of what a review
is for.

The owner of the source project made this a standing rule for every review that follows.

## Protocol

1. **Split the document at the reader's natural stops.** Use about 6–10 parts, for example:
   - title and abstract;
   - each introduction paragraph group;
   - the problem statement;
   - the method;
   - each Results subsection;
   - the discussion;
   - the conclusion.
   Captions go with the figure's first reference. The appendix goes last, or is left out if
   readers of the main text never see it.
2. **Use one reviewer agent for the whole document.** Send it part 1 only, then each later part
   as a follow-up message to the *same* agent, so it keeps its memory of the earlier parts and
   nothing else. A new agent per part has no past. Pasting everything at once has the future too.
3. **After each part, ask for exactly three things:**
   - what is unclear *at this point*, including terms used before they are defined and claims not yet supported;
   - what the reader now expects to be shown later;
   - anything that contradicts an earlier part.
4. **The reviewer does not revise its earlier notes when later parts arrive.** It adds a line
   instead, such as "resolved in part 5", or "never resolved". A forward reference that is
   never resolved is a finding.
5. **At the end, check each promise.** Go through the expectations recorded in step 3 and mark
   each one met, unmet or contradicted. Unmet promises and contradictions are the review's
   strongest items.
6. **Route the items like any critic's** (the Steward table in `c015`, the approval loop in
   `c017`). A fix that changes an early part is checked again in reading order from that part.

## What it found that a whole-document read did not

In the source project the first reading-order review ran on the near-final version of a 4-page
paper, which the writing agent had read whole and judged ready. It found:

- **A figure cited for numbers it does not show.** A Results paragraph quoted one setting and
  pointed to a figure drawn at another. Whole-document reviewers had matched the figure to the
  paragraph by topic. A reader arriving at the paragraph looked for the numbers in the figure and
  did not find them.
- **A recommendation that a later table contradicts.** "Method A is the safe default" came
  several sections before a table where A failed badly in one regime.
- **A condition listed in the design whose result had been cut** three versions earlier.
- **A model name used before it was defined**, defined only by a citation.

Each of these is a mismatch *across* positions. Only a reader who meets them in order sees them.

## Notes

- **Give the reviewer a reader persona at the paper's target level**, for example a first-year
  master's student who has taken the one prerequisite course. In the source project, a smaller
  model with the same persona also read the paper. What it could not follow marked the places
  where a definition or a sentence of background was missing.
- This costs more turns than one prompt, not more tokens: each part is read once.
- It works for human-facing slides and video scripts as well. Split at slide boundaries.
- If the document is short enough that the whole of it fits on one page, the rule still holds.
  The order of first reading is what the review checks.

## Checklist

- [ ] Document split at natural stops; captions with first reference
- [ ] One reviewer agent fed part by part; never the whole document at once
- [ ] Per part: unclear now / expected later / contradicts earlier
- [ ] Earlier notes not rewritten; forward references marked resolved or never resolved
- [ ] Final pass over the recorded expectations: met, unmet, contradicted
