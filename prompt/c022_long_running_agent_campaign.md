# Running a Long-Lived Experiment Campaign: Reversible, Delivered, Ledgered

**When to use:** an experiment that is not a batch of independent runs but a *campaign* with these traits:
- one or more stateful subjects (learning agents, trained models, a live simulation) that carry state from one episode to the next;
- experimenters who intervene while it runs: rewards, prices, hints, world edits, new subjects;
- days to weeks of wall time, on one machine;
- a paper that needs both numbers and moments (stills, clips) from it.

`c008` covers batch experiments, where every run is immutable and re-runnable from a config. A campaign is not re-runnable: the state it reached on day five is the result. Everything below follows from that.

The source was a three-week campaign of long-lived agents in a simulated world. The experimenters coached the agents, changed the world's rules while it ran, branched it, and fed a short paper. The costliest failures were not bugs in the simulator. They were:
- a state that could not be restored;
- an intervention that never reached its subject;
- numbers whose lineage was settled after they were sent.

## Main Principle

**A campaign's state is the data. Make every state restorable, every intervention verified and logged, and the main line defined before anything is counted.**

## 1. Reversible by construction

- **Snapshot every subject's whole state at every episode start, and on a timer.** That means every subject's working state and the world's state, not just its logs. Use copy-on-write clones where the filesystem has them, so a snapshot is cheap enough never to skip.
- **The gap this closes.** In the source campaign one subject's state from the night before had not been kept. The next day's restart needed it. The subject had to be rebuilt from an older point, and a whole episode fell off the main line. The owner's rule afterwards: be able to go back hours, a day, or N episodes, for every subject, for both the subject and the world.
- **Name a checkpoint at every milestone**, for example "passed stage 2" or "first success". These are the states a failed later phase restarts from. Keep a register: checkpoint name, time, path, and the archive it went to.
- **Log the world's ground truth at full rate.** Any moment can then be re-entered and re-rendered later from any camera. "We can't go back to that second" is a defect to fix, not an answer to give.
- **Archive off-machine in verified batches.** Use a private remote store, upload batch by batch, and check by hash. Delete a local copy only after its archive is verified, and only with the owner's yes. A copy restored for one job (a re-render, say) is temporary. Delete it when the job ends, again after checking the archive.
- **Rehearse one restore** before the campaign depends on it.

## 2. Verify that each intervention reaches its subject

- **Check the consumer, not the sender.** A hint, reward or message counts only if the subject's own record shows it arrived. In the source campaign one subject received almost none of its coach's questions for a day, because of a delivery bug. Its "coached" condition was in effect reward-only. The owner asked at once whether that day's runs were void.
- **Measure delivery per episode** (sent / received) and print it in the episode summary. A condition is labelled by what was delivered, not by what was sent.
- **The same holds for the world's announcements.** Ask "when did the subject first hear X" of the subject's own record and the world's code, not of memory or the plan.

## 3. One ledger of interventions

- **Every intervention is a timestamped, machine-readable event.** That covers:
  - a manual rescue;
  - a parameter or price change;
  - a world edit (moving or resizing an object);
  - a subject or object added;
  - a branch.

  The analysis reads the ledger. A before/after comparison then holds exactly one change, by construction.
- **Some interventions are hidden from the subject by design**, such as a price it learns only by earning it, or help it is never told about. Note these in the ledger as hidden.
- **Who may intervene.** Changes to the design (new subjects, new objects, new rules) happen only on the owner's word: "only when I say so; do not add them yourself". The agent may fix a bug that stopped a run and relaunch the *same* setup on its own, then report it.
- **A control replaces; it does not remove.** To test whether subjects learn from one another, swap the skilled subject for a naive one that looks the same. Removing it changes the crowd, the resources and the scene as well.

## 4. Smoke test every new configuration

Before a new world, roster or rule set runs for real, run a short smoke test with the *real* roster. Check each feature it depends on: every subject's channel, death and rebirth, the shared resources, the dashboard. In the source campaign the owner required this before the multi-subject phase. A launcher bug that ended the shared world was exactly the kind of failure a roster-level test catches.

## 5. The main line, branches, and freezing

- **Keep one lineage file.** It lists which episodes, branches, windows and world tests count (`c017` §5). Write it when the campaign starts, not when the paper asks. Update it whenever a restore or a branch makes an episode a dead end.
- **Name branches and exclude them by default.** A parallel copy with a different treatment (coached, two resources, and so on) is its own condition. It enters the paper only by an explicit line in the lineage file.
- **Freeze the conditions before the results.** A design change after the freeze becomes a new, named condition, not an edit to the running one. Pause the campaign at the results freeze. Anything run after that is a continuation the paper does not cite.
- **One experiment clock.** Time is measured from the first subject's start, mapped from wall time by one module through the event logs. Every figure and table uses it. This anonymises dates and makes a redefinition (a dropped false start, say) a single recompute.

## 6. Moments are data too

- **Record each first as it happens:** time, subject, and a pointer into the ground truth. Examples are a subject's first success and its first use of a new skill. A short paper's figures and video are built from these. The owner's standard: every such moment must be showable to a reader later.
- **Keep the subject's own words.** Its stated reasoning and notes are evidence, and are worth an appendix. Hidden model reasoning that cannot be saved is acceptable; the visible record must be complete.
- **Verify every render against the logged state.** Check the frame number, every subject present and the pose. The first render of a far-away frame can return a stale scene.
- **Deliver figure assets as layers with anchors:** a transparent render plus a JSON of pixel anchors for parts and fixtures. The paper side can then lay out and label without asking for a re-render.
- **Video:** nothing is cut or rendered for the video until its storyboard is approved. Assert the limits (length, size, anonymity, sound) in the build. Nothing is posted publicly before the venue allows it.

## 7. One machine, one large job

- **Run one memory-heavy job at a time**, after checking free memory. Parallel lives plus rendering ran a small machine out of memory once.
- **Set a disk floor.** Batch jobs stop themselves below it. Report disk at each phase change.
- **Keep counts cheap to recompute.** Each number is one script over the logs and the lineage file, committed with its output. When a definition changes, keep the old tables in a dated folder beside the new ones.

## What was needlessly re-done

- **Overnight mining for every possible measure**, before a claims list existed. Most of it went to the cut log once the framing changed. Mine for the claims list (`c017` §5).
- **The same still re-shot several ways within an hour**, and a teaser re-rendered between viewpoints. Start from a spec and a reference image (`c019`).
- **A day of runs under a broken channel** (§2), and **a rebuilt subject** (§1). Both were cheaper to prevent than to repair.

## Checklist

- [ ] Snapshots of every subject and the world at every episode start; milestone checkpoints registered; one restore rehearsed
- [ ] Off-machine archive, hash-verified; local deletion only after verification and the owner's yes
- [ ] Delivery of every intervention measured from the subject's side, per episode
- [ ] Intervention ledger, machine-readable, read by the analysis; hidden interventions marked
- [ ] Design changes only on the owner's word; bug-fix relaunches of the same setup reported
- [ ] Controls replace with a naive look-alike, never remove
- [ ] Smoke test with the real roster before each new configuration
- [ ] Lineage file from day one; branches excluded by default; conditions frozen before results; campaign paused at the freeze
- [ ] One experiment clock module
- [ ] Firsts recorded with ground-truth pointers; the subject's visible reasoning archived
- [ ] Renders checked against the logged state; assets delivered as layers with anchors
- [ ] Video storyboard approved before any cut; limits in the build; no public post before allowed
- [ ] One large job at a time; disk floor enforced
