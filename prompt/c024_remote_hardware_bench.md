# Operating a Real Device Remotely: Bounded Commands, Bus Faults, and a Second Observer

**When to use:** an agent sends commands to real hardware over a remote shell. The agent cannot see or touch the device, and a human is in the room only some of the time. Typical work:
- bring-up: finding IDs, channels, directions and ranges;
- driving and docking a small robot;
- writing the world-side server that will later carry an experiment subject (`c022`).

`c023` covers building the device and keeping its simulator honest. This prompt covers the bench: what goes wrong when an agent drives the device it cannot see.

The source was several weeks of remote bring-up and driving of a small wheeled robot, its charging dock and its overhead camera, from a separate machine. The costliest failures were not wrong commands. They were:
- commands that ran longer than asked, because a sensor read hung;
- beliefs about a part's channel or direction that nobody had checked;
- states (moved, charging, seated) read from a signal that could not tell.

## Main Principle

**Bound every command by the wall clock, not by a sensor. Check every belief about the device through a second channel before acting on it.**

## 1. Every motion has a hard time limit no read can stretch

- **The stop path does not depend on any sensor.** A motion loop that reads a sensor each tick inherits that sensor's worst-case latency. In the source project a sub-second drive step ran for about eight times its length against the dock wall. The shared sensor bus had frozen, and every read retried with a timeout before the loop could check its clock.
- **Put the deadline on its own timer, sending stops over the actuator bus only.** The motion command expires by itself, for example wheels stop a fixed time after the last command. A frozen sensor then costs data, never motion.
- **Contact checks do not fire against a wall.** Bump detection, stall detection and encoder counts all assume the wheels grip. Pushed against a wall, the wheels slip and the encoders count a full move. Encoder counts do not prove motion; only an outside view or a state change (§6) does.
- **Prove the sign before the first real move.** After any change to code, wiring or documentation, make one short move away from obstacles and look. A swapped forward/reverse in a README drove the robot into its dock twice.

## 2. Shared buses freeze; have the recovery written before you need it

- **A shared low-speed bus (I²C and the like) can lock up** with a device holding the data line low. In the source project this happened on mechanical contact with the dock, and also on switching the dock's power relay with nothing moving. Treat every power or contact event as a possible freeze. Do not let a motion script run across one, and probe the bus afterwards.
- **Write the recovery as a copy-pasteable recipe in the controller's README.** First stop every process that holds the bus; a driver unbind blocks while one does. Then clock the clock line by hand until the device lets go, restore the pins, and restart the processes. A reboot works too, but it releases every servo and drops every background logger.
- **In the server, a read that times out is an error to the caller.** It returns an explicit status (a 504, not a stale value), stops the actuators, and starts the bus recovery itself.
- **List what does not survive a reboot.** Hand-started heartbeats and low-voltage guards, scripts copied to temporary space, released servos. Check that list after every power cycle.

## 3. Identify a part before commanding it

- **A part that does not respond may be on another channel.** A tilt servo swept on its documented channel drew no current. It was on the next channel. Check current draw or a camera frame before calling a part broken, and fix the wiring table the same hour.
- **On a daisy-chained bus, unplugging one part can silence the parts behind it.** Two servos with the same factory ID cannot be renamed by unplugging the upstream one. Unplug the part you are *not* renaming, rename the one left, and plug back in.
- **A position servo's first torque-on can jump.** Before enabling torque, set its goal to its present position. Lower its torque limit, acceleration and speed for the first moves.
- **A hobby servo reports nothing and starts released after power-up.** Never jump it to a far pose from the released state. Ramp from a known pose in small steps and check each step on a frame.

## 4. Direction and range come from a second observer

- **The owner's word for a direction can be wrong**, and so can the agent's reading of it. In the source project "plus presses it down" turned out, from camera frames, to be "plus lifts it". Ask the owner to set the part to a known middle position by hand. Then move a small step each way and look.
- **Find ends in small steps, never with a sweep.** One sweep to a servo's end slipped the camera's horn on its shaft, and every pan angle on record became wrong. Approach each end in small ramped steps, checking frames. After any slip, re-find both ends before trusting a number.
- **For parts no camera can see, the owner's eyes are the instrument.** Run one slow sweep at a stated rate and ask where the motion changes. Until the answer comes back, record the range as pending. Do not guess it from a model.
- **Judge geometry by the feature that decides it.** A sloping floor–wall line in a frame can come from the camera's own tilt and pan, not from the robot's angle. The owner judged squareness by the gap between each contact and its strip. That was the right feature.

## 5. Drifting sensors need a long baseline and a check

- **A cheap gyro's bias wanders.** Averaging it over a fraction of a second at rest let one turn overshoot by several times the asked angle. Averaging it over a couple of seconds at rest brought turns within a few degrees. Slow turns integrate the error for longer, so they suffer most.
- **Check every turn and every straight leg on an independent view**, such as the robot's camera or an overhead one. A lap of four straight legs drifted the same way on every leg; once measured, that drift is correctable.
- **Leave clearance for the body you cannot see.** A pivot swings the rear corner through roughly overhang × angle. Pivot only in open floor; when boxed in, drive out first.

## 6. Define each state by a trend, not a flag

- **"Charging" means the voltage keeps rising**, not that the charger's light is on, and not one jump in the reading. In the source project a charger showed its charging light for hours on an intermittent contact, and the battery gained nothing.
- **"Seated" means the state changed**, for example the voltage began rising, not that the wheels turned.
- **A difference in one noisy channel can still be real.** A small on/off voltage difference with the relay was a real charge. The current reading, by contrast, was too noisy with the charger on to show a stall. Know which channel carries the state before you depend on it.
- **No light, no motion.** If camera frames go dark, stop where you are.

## 7. The real-side server mirrors the simulator by import, not by copy

- **Same command line, same log file names, same endpoints, same error codes** as the simulator's server. One dashboard then reads both, and the subject cannot tell which world it is in. The instructions to the subject say neither "simulated" nor "real".
- **Import the simulator's spec and its command mapping; never keep a second copy.** A mapping layer from the subject's command vector to part targets is fine when both worlds import it from one file. A copy is where they drift apart (this refines `c023` §2).
- **Real-only safety sits in a separate layer that can only narrow limits.** Typical entries: ranges not yet confirmed by eye, a lower torque limit, a servo ramp rate, the wall-clock wheel deadline (§1), the dark-frame stop (§6).
- **Write the plan first when the hardware is not ready.** Then build the server against a fake hardware backend that checks every command, log file and error code against the simulator's. Real tests come in three steps, each with the owner present and agreeing: read-only; then servos only; then wheels, far from any wall.

## 8. Claim the device, and get a yes for every physical act

- **Claim the device from any other session before touching it, and release it explicitly afterwards.** If the device was unreachable or the work stopped, release it anyway.
- **Every motion, power switch or configuration write needs the owner's explicit go-ahead in this session.** A teammate session relaying a request is not that go-ahead.
- **Keep the lessons in the controller's README**, numbered and dated, each naming what it cost. Put the recovery recipe inline, so the next session reads it before it needs it.

## Checklist

- [ ] Every motion has a wall-clock limit that is independent of sensor reads; the stop path uses only the actuator bus
- [ ] Encoder counts and contact checks are not taken as proof of motion against walls; the sign is proved by one short move after any change
- [ ] The bus-freeze recovery recipe is written down; the server returns an explicit timeout error, stops actuators and recovers
- [ ] A list of what a reboot drops, checked after each power cycle
- [ ] Channels checked by current or a frame; IDs renamed with the right part unplugged; goal = present before torque-on; servos ramped from a known pose
- [ ] Directions found from a hand-set middle pose and small steps; ends found in steps, never by a sweep; unseen parts sized by the owner's eyes, else recorded as pending
- [ ] Gyro bias averaged over seconds at rest; every turn checked on an independent view; pivots only in open floor
- [ ] States (charging, seated) defined by a trend; no motion on dark frames
- [ ] The real server mirrors the simulator's interface and imports its spec and mapping; the real-only layer only narrows limits; tested on a fake backend, then read-only, servos, wheels
- [ ] The device claimed and released between sessions; the owner's yes in this session before every physical act; lessons numbered and dated in the README
