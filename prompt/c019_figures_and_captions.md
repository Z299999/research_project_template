# Figures and Captions for a Short Paper

**When to use.** You are making or revising the figures of a paper that has room for only
three or four. In the recorded project, figure work was the largest single cost:
- about a third of all commits;
- 20 figure scripts and 130 figure files, for a paper that used 3 figures;
- one figure redrawn about 40 times in two hours.

Almost all of that was iteration on taste with no specification. This file is the specification
that emerged.

## Main Principle

**Spec first, reference image first, then draw.** Iteration converged within a few rounds every
time the owner pointed at something they already liked: their own earlier poster, a slide deck,
a hand sketch. It did not converge while each round guessed again.

## 1. Before drawing

Write a short spec for each figure:
- the one sentence the figure must make a reader believe;
- the panels;
- the width (column or page);
- the aspect ratio;
- the text budget.

Attach a reference image. Then:
- **Freeze the framing first.** Figures drawn for research questions or hypotheses that changed one version later were thrown away: a path map regenerated 20 times, hypothesis figures, a 6-panel figure.
- **Use one module for the clock and the counting rules** (time zero, which runs count, what a death or event is). Three redefinitions of the time axis each forced every figure to be redrawn.
- **Make many figures for a project page; choose the classics for the paper.** A broad set to pick from gives better paper figures than polishing the first idea.

## 2. On the figure

- **Minimal text.** Shapes, colour, position and glyphs carry the story, and sentences go in the caption. Keep short names, numbers and axis units.
- **Nothing should look machine-made.** Use thin lines, gentle low-slope curves, no steep S-bends, no decorative dotted lines, and no glyph the caption does not explain.
- **Axes:**
  - each axis has an arrow, a name and a unit, e.g. "t (h)";
  - plot per period, not cumulative, unless accumulation is the point;
  - panels in a row share an aspect ratio and size.
- **Panels are parallel equals.** Don't split a figure into halves labelled by research question, and don't invent nicknames for the halves.
- **Use the same naming style as the text.** If agents' names are set in typewriter in the text, set them in typewriter inside figures too.
- **Every label, circled number or marker must be referred to in the text.** Otherwise delete it.
- **Key frames and stills:**
  - vary the shot size across panels (four panels at the same distance read as one);
  - keep the camera on one side of the action;
  - put the time stamp on each panel;
  - order panels in time.
- **Photos:** crop the dead floor, keep the native aspect ratio, and don't round the corners.

## 3. Captions

- **Captions and subcaptions go below the image**, and tables keep their caption above.
- **The main caption is one sentence that states the whole pipeline.** Who or what, doing what, under what conditions. One meeting rejected bare captions because a reader "does not know the pipeline" from them. For a multi-panel figure, the caption says which panels are which and which question each one bears on.
- **The caption does not repeat what the figure already shows.** If the labels name the inputs, the caption does not list them again.
- **Subcaptions describe; they do not interpret.** Use plain words a general reader understands, never the lab's internal shorthand. Write "Comparison of mean session length under condition A and condition B", not "sessions still open, A vs B".
- **Use the paper's final glossary terms**, checked with `tools/termcheck.py` over the figure scripts.

## 4. Layout in the paper

- Figures that the text sends readers back and forth between go on the same page.
- One float per page on the early pages keeps text and figure together.
- A figure that crowds the column looks worse than a smaller one with white space around it.
- Prefer LaTeX subfigures, or panel labels the text can cite ("Fig. 3E"). Panel-level references make claims checkable.

## Checklist

- [ ] Spec and reference image agreed before the first render
- [ ] Framing and clock frozen before final renders
- [ ] Axis arrows, names and units on every axis; equal panel sizes
- [ ] No unreferenced label or marker; no machine-looking curves or glyphs
- [ ] Caption: one pipeline sentence, panel roles, nothing the figure already shows
- [ ] Subcaptions below, descriptive, plain words, glossary terms
- [ ] Cross-referenced figures on the same page
