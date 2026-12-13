# Building a Physical Robot Beside Its Simulator: Facts, Fabrication, and the Bench

**When to use:** a project where you, an agent, design and help build a small physical device (a wheeled robot, a rig, an arena). A human builds it by hand, and a simulator of the same device is kept in step with it. Typical traits:
- the human is a beginner in some of the trades involved (electronics, printing, mechanics);
- parts are bought, 3-D printed, measured and changed over weeks;
- several agent sessions share the work, for example design notes, CAD, real-hardware code and the simulator;
- the device is later the body of an experiment subject (`c022`).

`c022` covers running the campaign once the subject lives. This prompt covers what comes before it and runs beside it: getting facts about a physical thing right, fabricating without waste, and keeping the simulator honest.

The source was a two-month build of a small ball-collecting robot, its arena, a charging dock and a physics-simulator twin. A human owner did all hands-on work, from photos and agent-written manuals. The costliest failures were not design mistakes. They were:
- a broken part from one careless move;
- a simulator built from a drawing rather than the as-built device;
- a counting sensor that was trusted without being checked.

## Main Principle

**Every number about the device is a fact (measured, with a source) or an estimate (marked as one). The simulator, the code and the manuals use only facts, or say which estimates they rest on.**

## 1. Facts versus estimates

- **Tag every dimension, channel, address and calibration point FACT or EST, with its source:** a measurement by the owner on a date, a datasheet, or CAD. An EST is never upgraded silently. It becomes a FACT only when someone measures it.
- **Sources rank in this order:** the as-built device, a photo with a ruler in it, the as-built manual, CAD, then the original drawing. Drawings go stale the day a part is modified by hand: cut down, glued, moved, or turned over.
- **The cost in the source project.** The simulator reported that the robot could not deliver a ball into the arena's receiver. The question went to the owner with three redesign options. The cause was two inputs taken from an early drawing: a receiver window set too high and an oversized basket. The as-built facts were already in the experiment log. With those, the simulated delivery succeeded on the first try. Before asking the owner to redesign, rebuild the model from the as-built record.
- **When a peer asks for a pose or a dimension you do not have, answer with what is on record and mark the rest unknown.** Then ask the owner for one photo with a ruler, from the side and from the top. Never fill a gap with a plausible number.

## 2. One interface, in the device's own units

- **The simulator and the real device expose the same API, the same raw units and the same channel numbers.** A servo on output 0 of the real board is on output 0 in the simulator. No mapping layer lies between them; a mapping layer is where the two drift apart.
- **Keep one wiring table of the device as wired**, not as designed: address, channel, direction, range, and the safe limits. Update it the hour something is re-plugged. Change the simulator in the same sitting, and record the change in a shared interface log, so the other sessions see it.
- **Unique addresses before connecting.** Two bus servos left at the same factory ID answer as one. Renumber each part alone on the bus, then record the ID on the part with a marker as well as in the table.
- **Any mechanical change voids the calibration of that axis.** Re-measure its direction and range. After a gear stage was added to a camera pan, "larger pulse turns left" became "larger pulse turns right". A hobby servo reports no position, so the check is by eye or by a second sensor, and the result goes back into the table.

## 3. Physical actions that cannot be undone

- **Write a hard rule the first time something breaks, and name the move that broke it.** In the source project, pivoting the robot while its rear contacts were pressed on the dock snapped a spring pin. The rule: align before touching; once touching, never pivot or push sideways. Every controller and every subject's instructions then carry that rule.
- **Only one session drives the real device at a time.** Two sessions sending motor commands is a collision, not a race condition. Hand the device over explicitly and say when it is released.
- **Power is part of the mechanism.** A servo that stalls in one direction may be under-volted, not broken. A computer that reboots under load may be seeing the motor supply sag. Log voltage alongside every motion test.

## 4. Fabrication: print, fit, fix

- **Confirm before every print.** State each fit change in numbers ("hole 8.0 to 8.2 mm"). No print starts without the owner's explicit yes. Long or overnight plates also get a 3-D view of every part and of the plate layout first.
- **Print orientation is a strength decision.** Pins, pegs and axles lie flat, with layers along their length; upright pins snapped at the first press. Do not print thin screws or pins to replace metal ones; buy the hardware. Check every overhang before staging; tall angled parts on tree supports failed twice.
- **Size to real use, not the worst case.** For a slow device on a flat floor, a safety factor of about 2 against a firm hand press is enough. Use fewer screws, sized to the load, and no joinery for its own sake. Over-designed supports would not come off.
- **Learn on the fly, but stop the loop when it stops converging.** Print, assemble, photograph, fix: this beat perfecting in CAD. But after two passes where each fix broke something else, post the state and the pass history and wait for review.
- **Every finished part ships with an assembly drawing.** After each assembly step, add an as-built section to the manual: picture, holes used, screws used, deviations from the design. The as-built manual is where §1's facts come from.

## 5. Working with a beginner builder

- **Explain from first principles, with a connection map:** which pin goes to which, what each board does, and the wire count before anything is ordered.
- **Ask the deciding question first, name one part, and keep it.** A changed recommendation after the owner ordered reads as not knowing.
- **Relay the owner's words literally.** "Check the supports" does not mean "make them stronger".
- **Collect measurements as photos with a scale reference** and one question per number. A list of ten measurements comes back with three.

## 6. Instruments that score

- **Validate every sensor that counts an outcome against a human count before it scores anything.** A reflective IR pair at the receiver counted some deliveries and missed others the owner saw. It was reading reflections, not beam breaks. An instrument that feeds a reward or a result needs a break-beam geometry, or a second channel.
- **Fix fixed cameras and check them for drift.** Save a reference frame, and before each campaign phase measure the pixel shift of the new frame against it.
- **The simulator's instruments must fail the same way as the real ones**, or the subject learns a world that does not exist.

## 7. Rehearse with a human controller, then wipe

- **Prove each capability by teleoperation before any agent life:** drive, pick up, deliver, dock. A human or agent "god-view" controller with an overhead camera is the control group. Bake each lesson it learns into its code.
- **Then wipe.** Rehearsal scripts, calibration notes and helper code must never be on the subject's side when its first life starts. Calibration is the subject's own job; hand it raw units and let it find its own zero.
- **Preflight checks test the subject, not the box.** A sandbox that starts but whose model login has expired produces a "life" with no mind in it. Before every life, ask the subject a one-word question and require the answer. Count a life void if its record holds synthetic or empty turns.

## 8. Keep a retreat

- **Name a fallback platform early** (a stock robot kit) and a descoped task: for example, "reach the marked zone" instead of "deliver the ball". Agree with the owner on when to switch. A deadline met on the fallback beats a perfect device a week late.
- **Change the object before the mechanism.** A solid printed ball was too heavy to grip and to tip out. A hollow ball of the same size fixed both, with no mechanical change.

## Checklist

- [ ] Every number tagged FACT/EST with a source; nothing upgraded without a measurement
- [ ] Simulator rebuilt from the as-built record before any "it can't work" goes to the owner
- [ ] One API, raw units and channel numbers shared by simulator and device; an as-wired table; an interface change log
- [ ] Unique bus addresses set one part at a time; axes re-measured after any mechanical change
- [ ] A hard rule written, by move, for every breakage; one session on the device at a time; voltage logged during motion tests
- [ ] Explicit yes before every print, fit changes in numbers; pins flat; overhangs checked; no printed thin fasteners
- [ ] Fix loop stopped after two fix-one-break-one passes; as-built manual updated per step
- [ ] Beginner owner: connection maps, wire counts, one recommendation kept, words relayed literally
- [ ] Every scoring instrument validated against a human count; camera drift checked
- [ ] Capabilities proved by teleop; rehearsal material wiped before the first life; preflight requires the subject to answer
- [ ] Fallback platform and descoped task named, with a switch point
