# Process log

What the process did, and what it got wrong. Kept apart from `TIMELINE.md`, which records what
the research found. Merging them buries the second kind, and the second kind is the one that
improves how you work.

`tools/commit.py` refuses a sixth work unit until a lookback appears here under a heading of the
form `## Lookback at \`#N\``. Run `python3 tools/lookback.py` and answer its four questions in
writing. In writing matters: an answer thought and not typed is indistinguishable from one
skipped.

Each lookback is worth ending with one sentence naming what the stretch taught you. Those
sentences accumulate into the most useful document the project will produce about itself.

---

## Lookback at `#5`

The first real one in this repository, and it exists because `commit.py` refused the sixth unit
until it did. That refusal is the whole mechanism; read it as a demonstration.

**1. What did they claim?**

- `#1` The cadence is three programs, not three good intentions.
- `#2` The citation layer, and the denominator nobody prints.
- `#3` Point at the tools, and say why they are not a checklist.
- `#4` One source, two PDFs, additions red and deletions struck.
- `#5` A red page proves nothing about what is not on it.

**2. Is each still true?**

Yes, and two were tested against this repository's own contents rather than asserted. `#2`'s
citecheck found that the sample note's bibliography entry was metadata-only with nothing recording
what it had been checked against, which is now filled from Open Library; and that reading only
`main.tex` reported zero citations for a note that cites a textbook in `sections/01_model/`. `#5`'s
markupcheck was run against a forged edit in that same note and named it: eleven words of the base
gone with no strikeout.

**3. What was deferred?**

Two items in `TODO.md`. The claim-integrity layer is named in `tools/README.md` and deliberately
not shipped; it belongs here when a project in this repository has a document under review.

**4. The finding worth keeping.**

Every tool added in these five units was first a rule someone wrote down and then stopped
following. That is not a coincidence, it is the selection criterion: a practice that survives on
discipline does not need a program, and a practice that needs a program is one that has already
failed on discipline at least once. When deciding whether something here should become code, the
question is not "is this important" but "has this been written down before and ignored".

**What the next five are for.** Nothing yet. Fill this in before spending them, which is what
question 4 is for.

---

## Lookback at `#10`

**1. What did they claim?**

- `#6` A practice needing a program has already failed once.
- `#7` A red page proves nothing about what is not on it.
- `#8` The revision layer documented, and a defect in `commit.py` recorded not fixed.
- `#9` Both builds of the worked note, so the convention ships runnable.
- `#10` The claim layer, for defects that are not in the numbers.

**2. Is each still true?**

Yes. `#10` was tested against this repository's own sample note rather than asserted, and the
testing paid: `appendices.py` fell back to the whole document when there was no `\appendix`
marker and counted a main-text section as an appendix, silently. A tool in a directory built to
catch plausible wrong answers was producing one. It now refuses and says why.

**3. What was deferred?**

`t01` still describes the example item nobody has replaced. `t02`, `commit.py` losing a parked
message, has now cost three messages across two repositories and is still open by choice.

**4. The finding worth keeping.**

Every tool in `#10` exists for the same blind spot, and naming it is worth more than the six
programs: **a number can be correct and its sentence false, and every checker reads numbers.**
The count resolves, the interval reproduces, the quote is verbatim, and the claim around them is
still wrong, because what failed was the word "every", or the list the count claimed to describe,
or the fact that the correction landed in one of the two places the claim lives.

That is why this layer arrives last and cannot arrive first. Until the numbers are trustworthy
there is nothing to notice the discrepancy against; the sentence and the measurement have to
disagree before anyone can see which one is lying.

**What the next five are for.** The experiment layer, if the reconstruction now under way shows
one worth shipping. Nothing else is planned, which is the honest answer.

## Lookback at `#15`

**1. What did they claim?**

- `#11` A number can be correct and its sentence false.
- `#12` The claim layer, for defects that are not in the numbers.
- `#13` Four layers, and why the last one cannot come first.
- `#14` What a repository claims about itself that is no longer true.
- `#15` The arc of the source project, including what it got wrong.

**2. Is each still true?**

Yes, and `#14` proved itself on this repository within a minute of being written: the writing
catalog's first entry carried an id that did not match its own folder, so the two catalogs here
were using different conventions and nobody had noticed. The checker was keyed on a parsed id and
reported that as six problems instead of one, which is its own small lesson about joining on the
field a file actually carries.

`#15` is the only unit here that is not a tool, and it exists because the tools without it teach
the wrong thing.

**3. What was deferred?**

`t01`, the example item nobody has replaced. `t02`, `commit.py` losing a parked message, now four
messages across two repositories and still open by choice.

**4. The finding worth keeping.**

Distilling a working method from a real project turned up more by reconstructing what the project
did **badly** than by cataloguing what it did well. The practices worth shipping were already
half-visible in the tools. What was invisible, and what only the git history gave up, was the
shape of the failures: fifteen experiments stopping with no ending in a project that demonstrably
knew how to write one, a status field filled from a folder's existence, a front door that lied
for three months, and a pre-registration discipline that arrived *after* the paper rather than
before it.

A project's own account of itself is written from what its author can remember, which is the
recent part. The history is written from what happened. Where the two disagree, the disagreement
is the finding, and it is not available to anyone working from the account.

**What the next five are for.** Nothing is planned. The distillation that motivated `#1` through
`#15` is complete; further units should wait for a project here to need something.

## Lookback at `#20`

**1. What did they claim?**

- `#16` (folded) The failures distilled better than the successes.
- `#17` The arc of the source project, including what it got wrong.
- `#18` `absencecheck`, the converse of `dupclaim`.
- `#19` `commit.py` stops destroying a parked message, as shipped it did.
- `#20` `settingcheck`, comparing a caption to the configuration behind it.

**2. Is each still true?**

Yes. `#19` is the one worth re-stating: this template shipped with a defect that destroyed work, and it was found by using it rather than by reading it. Four commit messages were lost in the source project before anyone looked at the code.

**3. What was deferred?**

`t01`, the example TODO item nobody has replaced. `t02` is closed by `#19`.

**4. The finding worth keeping.**

Three of the last five units exist because a tool in this directory was wrong, and in every case the tool printed something reassuring while being wrong. `commit.py` printed a refusal and silently destroyed the previous message. `appendices.py` printed a section count for a document with no appendix. `settingcheck.py`, before four separate fixes, printed "nothing to check" while looking directly at the table it had been written for, because a regex stopped at a LaTeX brace.

**A checker's failure mode is not a crash. It is a clean line.** Every one of these would have been caught by running the tool against a case where the answer is already known and confirming it fails, which took minutes in each case and was not done first.

So the rule this directory should follow and did not: **before trusting a checker, break the thing it checks and confirm it complains.** `markupcheck` was built that way, against two forged edits, and is the only tool here that has never been wrong.

**What the next five are for.** Nothing is planned. The distillation is complete and further units should wait for a project here to need something.

## 2026-10-29: a timed paper sprint, distilled into `c015` and `c016`

**What the sprint did.** A 6-page two-column control-conference draft was taken from brief to
submittable in about an hour, using an Actor, independent Critics and a Steward (`c015`). A
literature agent ran first and returned verified section and theorem pointers; it also caught
wrong DOIs and a wrong title in an older bibliography file. Five critic rounds ran, then a
citation-fidelity pass, a readability pass and a late-edit audit. Four checkpoint uploads
(v1 to v4) went out, one after each round.

**What it got wrong.**

- The page count oscillated around the limit for several rounds: cuts and critic-driven
  additions alternated with no line budget per round.
- One critic reviewed a stale PDF; its items were rejected in the Steward table with that reason,
  but the round was partly wasted.
- Two overclaims written by the Actor survived into round 2: one noticed while processing the
  novelty critic, one (a false trade-off) caught by the round-2 fresh referee.
- A model change left the old name for a quantity in two places; only a late reader caught it.

**What it taught.** The mathematics converged by the third round; every later round found prose,
not proofs. So the late rounds should be aimed at prose damage (fidelity to sources, cuts,
terminology), and the citation-fidelity pass belongs early, not last. A second lesson from the
same weeks, about choosing problems rather than writing them, is `c016`: run the one calculation
that decides novelty before committing, and settle what the model means physically first.

## Lookback at `#25`

**1. What did they claim?**

- `#19` `commit.py` keeps a parked message instead of destroying it.
- `#20`, `#22` `settingcheck` compares a caption to the configuration behind it.
- `#23` the other half of the park guard (`t03`).
- `#24` `c015` (the timed sprint) and `c016` (the decisive first calculation).

**2. Is each still true?**

- `#24` still holds, and the project of `#26`–`#27` adds evidence for `c016`. Its most expensive failure was that the claims the data could carry were settled on deadline day.
- `#19`–`#23` were not re-measured in this unit. Using `commit.py` today, it parked the refused message as promised.

**3. What was deferred?**

- `TODO.md` still lists `t02` as open, although the lookback at `#20` says `#19` closed it. One of the two is wrong, and this lookback did not settle which. Left open rather than guessed.
- `t03` is still open.
- `t01` is still the unreplaced example.

**4. What are the next five for?**

`#26`–`#27` distil a second source project, a short paper written with one human approver: three tools in `#26`, three prompts in `#27`. The log entry rides with this lookback. After that, nothing is planned.

## 2026-12-09: a short paper written with a human author, distilled into `c017`–`c019`

**What the project did.** It produced a 4-page double-blind empirical short paper over six weeks.
- One person owned the text and approved every step; a co-author fed in through meetings.
- The run produced 285 commits, 89% of them in the last four days.
- It ended in a successful submission.

The retrospective drew on:
- every chat message the owner wrote;
- the owner's comments on the draft posts;
- the context summaries;
- the git history.

**What it got wrong, by cost.**
- *Ordering.*
  - Results became usable two days before the deadline, so the framing changed on deadline day.
  - The draft format changed six times.
  - The vocabulary settled in the final hours, and three figures had to be re-rendered.
  - The venue build first ran 26 hours before the deadline.
- *Figures drawn on taste.* About a third of all commits went to figures, and 3 of 130 figure files were used. Iteration converged only when the owner pointed at a reference image.
- *The agent acting on the unchecked.*
  - About 20 facts were stated from memory and retracted.
  - Eight requests were misread by deliverable type: post or version, structure or draft, which baseline.
  - Content was cut, and a point deleted, without being asked.
  - An old standing rule sent emails the owner had stopped wanting.
  - One scripted edit was committed without its change.
- *The checkers here were never run.* All 19 data corrections were found by hand.

**What it taught.**
- A person who approves each step reviews what they are shown. So the program, not memory, must choose three things: the baseline of the diff (`paperdiff.py`), the class the pages are counted in (`to_acm.py`), and the vocabulary (`termcheck.py`).
- The loop itself (propose, yes, edit, diff, yes, commit) is `c017`.
- The section-by-section corrections the owner and co-author made are `c018`, so the next draft starts where this one ended.
- The figure specification that emerged is `c019`.
- Every tool was tested by breaking what it checks first:
  - termcheck flagged 26 retired terms in an old version;
  - paperdiff picked `v13za` over `v13z`;
  - to_acm reproduced the submitted page count and citation order.

## Lookback at `#30`

**1. What did they claim?**

- `#26` three tools: `paperdiff.py`, `to_acm.py`, `termcheck.py`.
- `#27` three prompts: `c017`–`c019`.
- `#28` the `#25` lookback names the cycles actually used.
- `#29` commit sources, not builds; milestones go to `releases/` with a tag.
- `#31` `c017` §5: rules for numbers that come from a separate experiment. It landed in the same commit as this lookback (29fc0a3), so no commit carries `#30`.

**2. Is each still true?**

- `#26` all three tools were tested on a copy of the source paper before commit and have not changed since.
- `#29` holds, with a caveat that the rule itself states: removing files in a commit does not shrink history.
- `#31` comes from two retrospectives written independently, one by the paper side and one by the experiment side. Both name the same root cause.

**3. What was deferred?**

- `t02`, `t03` and `t01` are as at `#25`.
- The template's own sample `main.pdf` files stay tracked as examples. The `#29` rule applies to projects started from the template.

**4. What are the next five for?**

Nothing is planned. The next source project's retrospective decides.

## 2026-12-12: a course project with a short report and a long appendix, distilled into `c020`–`c021`

**What the project did.** A two-person graduate course project ran for about four weeks: a
simulation study of a control method, one human owner, and a collaborator who directed simulations
through the shared posts. It produced:
- six experiments;
- a 4-page report that went through 13 versions, 10 of them posted;
- a 3-minute narrated video;
- an 80-page appendix with full code and data listings;
- one submission archive.

There were 66 commits, 20 of them in the final three days. The retrospective drew on every
message the owner wrote, the cut log, the transcript's tool timings and the git history.

**What it got wrong, by cost.**
- *A template rule applied outside its kind.* The report was revised with `c018`, which came from
  a hypothesis-driven position paper. The revision added three numbered hypotheses to a method
  paper the day before its deadline. The next day the owner reframed it as results-oriented ("We
  propose X; it works well in three respects"). Each figure caption, the discussion headings and
  the introduction were rewritten twice.
- *A requirement found the day before the deadline.* The appendix was required by the syllabus
  alone. The handout and the submission page did not mention it. It was found only when the owner
  asked, and it was written overnight. The two documents also gave different video limits.
- *Figure scripts that re-simulated.* A layout script re-ran about 85 s of physics on every
  call. One evening of panel alignment cost about 27 minutes of simulation that changed no number.
- *Blurred renders in the PDF.* Simulator frames were resampled at the plotting default of
  100 dpi. The owner spotted it by eye.
- *Whole-document review.* The near-final version had been read whole and judged ready. A review
  that read it in order then found a figure cited for numbers it does not show, a recommendation
  a later table contradicts, and a condition whose result had been cut.
- *Small packaging slips:*
  - a repository URL the owner did not want shared;
  - a video 6 s over its limit;
  - a shared attachment that opened instead of downloading.

**What was distilled.**
- `c020` is the reading-order review. It feeds one reviewer the document part by part, like a
  filtration: at each point the reviewer has seen only the past. The owner made it a standing
  rule.
- `c021` covers course deliverables: the requirements audit, the short report with a long
  appendix, the identical self-testing archive, the video cut from its transcript, and links
  tested as the recipient.
- `c018` gains a first section: choose results-oriented or hypothesis framing by the kind of
  paper, in week one.
- `c019` gains §5–§6:
  - every evidence figure names the claim it supports;
  - one combined figure per section;
  - figure scripts load cached results;
  - renders are embedded at native resolution.

What went right needed no new prompt. Experiments posted as soon as they ran (`c008`) gave the
collaborator a place to direct them. The cut log (`c017`) became the appendix's list of cut
results.

## Lookback at `#35`

**1. What did they claim?**

- `#31` `c017` §5: rules for numbers that come from a separate experiment, plus the `#30` lookback naming it.
- `#32` `c018` chooses the framing by the kind of paper; `c019` ties each evidence figure to a claim and has figure scripts load cached results.
- `#33` two prompts: `c020` reading-order review, `c021` course deliverables.
- `#34` the 12-12 distillation entry; the prompt lists in `CLAUDE.md` and `README.md` run through `c021`.

**2. Is each still true?**

- `#31` holds. Reading it from the experiment side, the second source project confirms every rule in it. Its gap is that it begins where the numbers leave the experiment; how the campaign itself keeps them sound was nowhere. That is the next unit (`c022`).
- `#32` and `#33` have not been exercised since they landed.
- `#34` was not quite true: `prompt/command_list.jsonl` stopped at `c019`. It is corrected in the next unit, which adds `c020`–`c022` to it.

**3. What was deferred?**

- `t01` and `t03` are as at `#30`. `t03` was worked around in this very lookback: the index was emptied before committing.
- `t02` may already be fixed. When this lookback was piped in with the `c022` message parked, `commit.py` refused to overwrite the park instead of losing it. Close `t02` after checking the code, not on this one observation.

**4. What are the next five for?**

`#36` and `#37` distil the experiment side of the 12-09 paper (`c022` and its dated entry). The rest wait for the next source project's retrospective.

The stretch taught one thing: a list that is updated by hand in three places (`CLAUDE.md`, `README.md`, `command_list.jsonl`) drifts in the one nobody reads.

## 2026-12-12: the experiment campaign behind the 12-09 paper, distilled into `c022`

**What the project did.** A three-week campaign ran on one small machine and fed the 12-09 short paper. The experiment was its own repository and its own agent session. It involved:
- long-lived agents in a simulated world, coached by other agent sessions;
- rules and prices changed while it ran;
- branches;
- one shared world in its final phase.

There were about 400 commits, 70% of them in the last six days. The retrospective drew on:
- every message the owner wrote to the experiment session and to the coaches;
- the git history;
- the paper side's retrospective, which the two sessions cross-linked.

**What it got wrong, by cost.**
- *A state that could not be restored.* One subject's previous-night state had not been kept. The next day's phase needed it. The subject was rebuilt from an older point, and a whole episode fell off the main line. The owner was angry and set the rule: every subject and the world restorable to hours, a day or N episodes back.
- *An intervention that never arrived.* A delivery bug meant one subject heard almost none of its coach's questions for a day. Its "coached" lives were in effect reward-only. This was found from the subject's own record, not the coach's.
- *Lineage settled after the numbers left.* Four corrections reached the paper:
  - world tests counted in the clock;
  - a false start counted in the main line;
  - an orphaned episode;
  - pooled hours across conditions.

  Each was right code answering an unsettled question (`c017` §5 is the paper side of this).
- *A design that changed daily until four days before the deadline.* Each change was a good call, but each one moved the main line.
- *Re-done work.*
  - Overnight mining before a claims list existed.
  - Stills re-shot several ways in an hour.
  - Runs restored from the archive for re-renders, which filled the disk.
- *Machine limits.* Parallel lives plus rendering once ran the machine out of memory. Late in the campaign the disk sat below its floor.

**What went right.**
- Full-rate ground truth meant any moment could be re-rendered days later from any camera.
- One clock module turned every redefinition into one recompute.
- Each number came from one script and one commit.
- The archive was off-machine, uploaded in approved batches.
- Prices were hidden from the subjects by design, and each change went to a csv.

**What was distilled.** `c022`, in seven sections:
1. reversible by construction;
2. delivery verified at the subject;
3. one intervention ledger, with design changes only on the owner's word;
4. a smoke test with the real roster;
5. lineage, branches and the freeze;
6. moments as data, including render checks and the video;
7. one large job per machine.

`c008` still governs batch experiments; `c022` is for campaigns whose state is the result.

## 2026-12-12: a physical robot built beside its simulator, distilled into `c023`

**What the project did.** Over about two months a human owner built a small wheeled robot by hand:
- printed parts, bus and hobby servos, a single-board computer;
- an arena with a charging dock and a ball receiver.

Agent sessions wrote the design notes and manuals, the CAD (in its own repository), the real-hardware controller and a physics-simulator twin. The owner was a beginner in electronics. Every measurement came back as a photo or a message. The device then became the body of the long-lived subjects in `c022`.

The retrospective drew on:
- the owner's messages over the build;
- the build's experiment log and as-built manual;
- the git history of the design, controller and simulator folders.

**What it got wrong, by cost.**
- *A part broken by one move.* Pivoting the robot while its rear contacts pressed the dock snapped a spring pin. Since then, a hard rule is written per breakage, naming the move.
- *A simulator built from a drawing.* It reported that delivery was impossible. That went to the owner as a redesign question. The cause was two dimensions taken from an early drawing. With the as-built facts already in the log, delivery worked at once.
- *An instrument trusted before it was checked.* A reflective IR pair counted deliveries unreliably against what the owner saw.
- *Interfaces that drifted.* Two servos shipped with the same bus ID. A channel table described the design rather than the wiring. An added gear stage reversed an axis's direction. Each was found by a failed command, not by a check.
- *Fabrication waste.*
  - Upright-printed pins snapped.
  - Tall parts on tree supports failed.
  - Over-strong supports would not come off.
  - Some fit loops traded one failure for another.
- *A subject with no mind.* A sandbox whose model login had expired passed its preflight, and the "life" ran empty. Preflight now asks the subject a question and requires the answer.

**What went right.**
- Confirm-before-every-print, with each fit change in numbers.
- An as-built manual section after every assembly step.
- One API in raw units shared by the simulator and the device.
- Teleoperation as a control group before any agent life, then a wipe of the rehearsal material.
- A named fallback platform and a descoped task kept the deadline safe.
- Changing the object (a hollow ball) instead of the mechanism.

**What was distilled.** `c023`, in eight sections:
1. facts versus estimates;
2. one interface in the device's own units;
3. irreversible physical actions;
4. fabrication;
5. working with a beginner builder;
6. instruments that score;
7. rehearse with a human controller, then wipe;
8. keep a retreat.

`c022` still governs the campaign once the subject lives.

## Lookback at `#40`

**1. What did they claim?**

- `#36` `c022`: a long-lived campaign keeps every state restorable, checks each intervention at the subject, keeps a ledger, and fixes the main line before counting. `command_list.jsonl` lists prompts through `c022`.
- `#37` the 12-12 entry for that campaign.
- `#38` `c023`: build a physical device beside its simulator, with facts tagged, one interface in raw units, rules for irreversible moves, a fabrication loop, validated instruments, and teleop before the first life. All three lists run through `c023`.
- `#39` the 12-12 entry for that build.

**2. Is each still true?**

- `#36`/`#37` were not re-tested in this stretch.
- `#38`: the claim "the lists run through `c023`" holds. `CLAUDE.md`, `README.md` and `command_list.jsonl` were each checked by grep, not by eye. The `#35` drift is fixed.
- `#38`, `c023` §2 ("no mapping layer lies between them") needs a refinement. The real-hardware side of the same project did use a mapping: from the subject's anonymous command vector to each part's target. That mapping did not cause drift, because both sides import it from one file. What drifts is a *copy*. The next unit (`c024` §1) states this, and `c023` stands as written for raw sensor units.
- `#39` holds.

**3. What was deferred?**

`t01`–`t03` are as at `#35`. Nothing in `#36`–`#39` promised further work.

**4. What are the next five for?**

- `#41`: `c024`, on remote operation of the real device at the bench. It comes from the real-hardware controller project, the fourth distillation turn.
- `#42`: its dated entry.
- `#43`–`#45`: the remaining distillation turn.

## 2026-12-12: remote bring-up and driving of the same robot, distilled into `c024`

**What the project did.** A separate agent session owned the real-hardware side of the robot from `c023`:
- the bring-up of its bus and hobby servos, IMU, power monitor and camera;
- driving and docking it through a remote shell;
- the world-side pieces: the dock's power relay, the overhead camera, and the plan for a real-side server that mirrors the simulator's.

The agent could not see the device. A beginner owner was in the room for some sessions and reported by message and photo.

The retrospective drew on:
- the agent's session transcripts and the owner's messages in them;
- the controller's README, whose numbered lessons were written as each failure happened;
- the git history of the controller and the world-server plan.

**What it got wrong, by cost.**
- *Commands that outlived their bound.* Motion scripts checked their clock between sensor reads. When the shared sensor bus froze on dock contact, a short step ran many times its length against the wall. Neither the bump check nor the stall check fired, because the wheels were slipping.
- *A bus freeze with no recipe.* The first freeze was solved by trial; the second was a paste. Switching the relay alone later froze it too.
- *Unchecked beliefs about parts.*
  - A sign swap in the README drove the robot into its dock.
  - A servo was on a different channel from the one documented.
  - A direction stated by the owner was the reverse of what the camera showed.
  - Renaming a duplicate ID by unplugging silenced the whole chain behind it.
- *Calibrations lost to the mechanism.* One sweep to a servo's end slipped the camera's horn on its shaft, and every pan angle on record became wrong.
- *A short gyro baseline.* One turn went several times past the angle asked for.
- *States read from the wrong signal.* A charging light that lit for hours on a bad contact, and encoder counts that read as full motion against a wall.

**What went right.**
- Every lesson went into the README the hour it was paid for, numbered and dated, with the recovery recipe inline.
- The device was claimed from the other sessions before each use and released afterwards, including when it was unreachable.
- No motion without the owner's yes in the session.
- Directions settled by a hand-set middle pose plus small steps checked on frames.
- The real-side server planned before any code, mirroring the simulator by import rather than by copy.

**What was distilled.** `c024`, in eight sections:
1. wall-clock bounds;
2. bus freezes and their recovery;
3. identifying parts;
4. direction and range from a second observer;
5. drifting sensors;
6. states as trends;
7. the real-side server mirrors the simulator by import;
8. claiming the device and getting a yes.

`c023` still governs the build and the simulator; `c022` governs the campaign.
