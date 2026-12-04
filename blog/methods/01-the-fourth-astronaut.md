---
title: "How we measured: The Fourth Astronaut"
subtitle: "Methods for post 1: glossary, the flight in one table, and where the phrase software engineering came from"
---

> **Draft.** Methods for [The Fourth Astronaut](../06-the-fourth-astronaut.md). Series-wide rules are on [How we measured](index.md).

## Glossary

- **AGC:** Apollo Guidance Computer. Two flew on Apollo 11; the one in the command module is often called the CMC, the one in the lunar module the LGC.
- **DSKY:** display and keyboard, the crew's window into the AGC.
- **Pinball:** the program that ran the DSKY: keys, verbs, nouns, displays.
- **Verb / noun:** two-digit codes for an action and the data it acts on.
- **P-number:** a program (major mode), such as P63 for the landing's braking phase. Verb 37 changes it.
- **Rope memory:** woven, read-only program memory. **Core memory:** rewritable working memory.
- **MET:** mission elapsed time, counted from launch.
- **IMU:** inertial measurement unit, the gyro-stabilised platform that knew which way was which.
- **AGS:** Abort Guidance System, the lunar module's separate backup computer.
- **TLI, LOI, TEI:** trans-lunar injection (leave Earth orbit), lunar orbit insertion, trans-Earth injection (leave the Moon).

## The flight in one table

| Phase | Mission time (MET) | Eastern time (EDT, 1969) | Command module computer | Lunar module computer |
|---|---|---|---|---|
| Launch | 000:00:00 | Wed 16 Jul, 9:32 AM | P11, Earth orbit insertion monitor (the Saturn V's own computer flies the rocket) | off |
| Push toward the Moon (TLI) | 002:44:16 | Wed 16 Jul, 12:16 PM | monitoring; the Saturn's computer fires the burn | off |
| Coasting out | days 1 to 3 | | P23 star sightings, P52 platform alignment, one P40 course correction (MCC, 20.9 ft/s); P37 on standby | off |
| Braking into lunar orbit (LOI) | 075:49:50 | Sat 19 Jul, 1:21 PM | P40, service engine burn behind the Moon | off |
| Undocking | 100:12:00 | Sun 20 Jul, 1:44 PM | P20/P22 tracking | P52 alignment, then P40 for the descent orbit burn |
| Powered descent | 102:33:05 | Sun 20 Jul, 4:05 PM | Collins alone in orbit | P63 braking, P64 approach, P66 rate of descent; alarms 1202 and 1201 |
| Landing | 102:45:40 | Sun 20 Jul, 4:17 PM | Collins in orbit; P22 searches for *Eagle* begin on the next pass | P68 landing confirmation, P57 alignment on the surface |
| Liftoff from the Moon | 124:22:00 | Mon 21 Jul, 1:54 PM | P20 tracking; P72 to P75 work out Eagle's burns as a check | P12, powered ascent |
| Rendezvous and docking | 128:03:00 | Mon 21 Jul, 5:35 PM | P20 tracking | P20 radar, P32 to P35 rendezvous burns |
| Heading home (TEI) | 135:23:42 | Tue 22 Jul, 12:55 AM | P40, service engine burn behind the Moon | left behind in lunar orbit |
| Coasting home | days 6 to 8 | | P23, P52, one small P41 (thruster) correction, 4.8 ft/s | |
| Entry and splashdown | 195:03:06 to 195:18:35 | Thu 24 Jul, 12:35 to 12:50 PM | P61 to P67, entry guidance | |

Mission times are from the [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=18), Table 3-I, counted from range zero, 13:32:00 GMT on 16 July 1969. Eastern times are that clock minus four hours.

## "Software engineering"

The post credits Margaret Hamilton with beginning to use the term, following MIT News (2026), with her Division title from her IEEE Software 2018 biography. The phrase was also in use elsewhere by 1966 (Anthony Oettinger, president's letter, *Communications of the ACM* vol. 9 no. 8, August 1966) and named NATO's 1968 conference. Hamilton herself wrote that the work "would become known years later as 'software engineering'" ([IEEE Software, 2018, p. 1](https://wehackthemoon.com/sites/default/files/2019-07/what-the-errors-tell-us-3%20%281%29.pdf)).

## Still to write

<!-- EDITOR: owed from the post's notes: the verb/noun picker (tools/verbnoun_data.py) method and disclaimer; the 55 W vs 70 W power note. -->

- How the verb/noun picker was built from the code (`tools/verbnoun_data.py`), and what it leaves out.
- The power figure note (55 W vs 70 W).
