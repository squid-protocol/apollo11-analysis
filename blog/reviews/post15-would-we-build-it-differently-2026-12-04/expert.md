# Expert review: "Would We Build It Differently Today?" (blog/19, commit f7cdb0f)

Ranked by severity.

## High

**1. The Kepler example contradicts post 16 and the code.** "Programmers relied on that... protects shared data with locks instead of with care." The header (CONIC_SUBROUTINES.agc:131-133) goes on: callers "MUST CALL CSMCONIC OR LEMCONIC WHICH GUARANTEES NO INTERRUPTS", and post 16 shows INTSTALL "works as a lock". The warning is about reentrancy, and Apollo answered it with a lock. *Fix:* say Apollo already guarded Kepler with a sleep-until-free lock.

**2. "Priority inversion, a failure Apollo's cooperative design could not have" is wrong.** INTSTALL puts a waiting job to sleep while a lower-priority job holds the stall area. A medium job can then run ahead of both. Pathfinder's shape; any blocking lock allows it. *Fix:* "could have in principle; we found no record that it happened."

**3. The modern scheduling picture is too simple, and it clashes with post 16.** F Prime drives *rate groups* from a fixed cycle. cFS's Scheduler app runs a minor-frame/major-frame table. Crewed and avionics systems use ARINC 653 time and space partitioning (Orion's flight software is built that way). That is Laning's "boxcar" (post 16) on a priority RTOS, chosen because a timetable can be certified. The Shuttle had this argument first (asynchronous PASS against synchronous BFS). *Fix:* say the modern answer is a hybrid, much like the mix post 16 says flew (READACCS on a timetable, jobs by rank). Add partitioning as a real architectural change.

**4. "Deadlines now provable" overstates practice.** Few flight teams do a formal Liu-Layland analysis. They measure timing on target against required CPU margins (JPL design principles) and test under load. On cached and multicore processors, worst-case timing is an open certification problem (CAST-32A / AMC 20-193). (This supports the thesis.) *Fix:* "analyzable in principle; in practice measured against margins, much as MIT did."

**5. The restart comparison conflates two mechanisms and misses the AGC's own watchdog.** The AGC had a hardware watchdog: Night Watchman, plus TC TRAP and RUPT LOCK, which force a hardware restart (GOJAM). Post 12 covers hardware restarts. The 1202s were *software* restarts that kept erasable memory. Pathfinder's resets were full reboots that lost that day's data. They were less graceful than Apollo's, not "this mechanism". *Fix:* separate the two: the watchdog then and now, and a warm restart from a checkpoint (Apollo) against a cold reboot (Pathfinder).

**6. Omissions that would make a flight engineer say "that's not how we do it now":**
- **Redundancy.** No mention of the LM's dissimilar Abort Guidance System (TRW), the Shuttle's 4+1 computers, or today's voting triplex (Dragon) and backup flight software. The largest architectural change, with a 1969 seed.
- **Fault protection as its own layer.** Deep-space craft default to *safe mode* (stop, point at the Sun, wait for the ground), the opposite of "keep going", except in critical events like landing.
- **Autocoded GNC, static analysis, model checking** (Holzmann's SPIN), software-bus component frameworks (cFS, F Prime).

## Medium

**7. "The alarms of the landing were a plan."** The restart groups were planned. Overload shedding was not: the restart was built for transient faults, and in P64 it "could not shed load" (post 04). The *ground* answer was rehearsed (Garman's list). *Fix:* "The restart was a plan; its rescue of an overloaded computer was partly luck, and the people had rehearsed."

**8. The interpreter was not simply retired.** Spacecraft still fly interpreters: JPL's Virtual Machine Language for sequences (MER, Phoenix, Juno) and ESA's on-board control procedures. The reason changed from saving memory to changing behavior without a code patch. *Fix:* "Retired as a memory saver, kept as a way to change behavior in flight."

**9. "Millions of times more of both."** A RAD750 (MSL, Perseverance) has 256 MB DRAM and 2 GB flash. About 65,000x erasable, 30,000x rope; millions only on COTS boards (Ingenuity's Snapdragon). *Fix:* "tens of thousands of times, more on commercial boards." Name the computer.

**10. The language argument.** "Those are the classes a type system or a memory-safe language would also close." `ZOOM` against `P40ZOOM` names two real routines and type-checks fine. Overlay clashes are time-sharing errors, not unsafe access. And the 25 *survived* testing; what a language prevents earlier is invisible here. *Fix:* "automatic checks" in place of "a type system"; state the survivorship limit.

**11. "Crash-only... Apollo did that, five times."** Crash-only means one stop path and one start path. The AGC had two (software restart against fresh start, V36). The five alarms are right (post 04).

## Low

**12.** "Fixes went up as data or crew keystrokes." Later missions also uplinked Erasable Memory Programs, so small code uploads existed. Apollo 14's abort-bit workaround was keystrokes.
**13.** "IV&V... formal descendant of the review TRW did." NASA IV&V (Fairmont, 1993) grew from Shuttle and post-Challenger reviews; say "counterpart".
**14.** The Pathfinder fix was a change to a mutex initialization flag, made through VxWorks' on-board C interpreter (Reeves). It had appeared in pre-launch tests and was dismissed as a glitch: a better lesson.

## The verdict table

- Row 1: "Held up; became hybrid timetable + priority, partitioned; deadlines measured, not proved."
- Row 3: add "Apollo had the watchdog too."
- Row 4: "Held up for critical events; elsewhere replaced by safe mode."
- Interpreter: "Purpose changed", not "Retired".
- Assembly row: drop "closes a minority" until point 10 is fixed.
- Add rows: Redundancy (AGS → voting/dissimilar backup: *expanded*); Fault protection (*new layer*); Partitioning (*new*).

## Three strongest counterarguments

1. **Isolation, redundancy and safe mode are architecture, not hardware leftovers.** Partitioning, redundant voting computers and fault-protection engines did not exist in this form on the LM. *Concede*: "the core held; an outer layer was added."
2. **Modern GNC went to the timetable Apollo rejected.** *Concede in part:* the flown AGC was already a hybrid (post 16); drop the unqualified "fixed-priority RTOS".
3. **Languages and tools change development cost, not which faults fly.** *Concede the limit*; "most escaped faults were logic and timing" stands.
