---
title: "Glossary"
subtitle: "The words the Apollo 11 series uses for the computer and its code, one definition each."
---

<!--
One definition per term for the whole series (plan step 3, 2026-12-04). Definitions are taken from the posts'
own wording, so a post and this page never disagree; if a post's definition changes, change it here too.
Not quoted 1969 text; the posts carry the quotes and their line links.
-->

Each post explains its terms where they first appear. This page collects them in one place, in the series' words.

## The machine

- **AGC (Apollo Guidance Computer):** the computer built for Apollo, one in each spacecraft. The command module's is sometimes called the CMC, the lunar module's the LGC.
- **CM, LM:** the command module (*Columbia* on Apollo 11), which carried the crew to the Moon and back, and the lunar module (*Eagle*), which landed.
- **Word:** one cell of the computer's memory, 15 bits plus a check bit. Most instructions take one word.
- **Erasable memory (working memory):** the 2,048 words that held everything that changed in flight: where the spacecraft was, how fast it was going, which program was running.
- **Fixed memory, core rope:** the 36,864 words that held the programs, woven by hand into rope before launch and impossible to change in flight.
- **Octal:** numbers in base 8, the way the programmers wrote addresses and machine words.
- **Fixed point, scale:** the computer had no decimal point it could move. Each number was stored as a fraction, and the programmer chose, and wrote in the margin, what range it stood for ([Every Bit Had a Price](../15-every-bit-had-a-price.md)).
- **DSKY (display and keyboard):** the crew's calculator-like panel of keys, digits and lamps.

## The programs

- **Comanche 055, Luminary 099:** the programs that flew on Apollo 11, Comanche in the command module and Luminary in the lunar module. The number is the revision.
- **Program number (P-number):** a mission program, called up by number: P00 is the idle program, P63 to P66 the landing, P70 and P71 the aborts.
- **Verb and noun:** the crew's grammar at the keyboard. The verb is the action (Verb 16, "monitor decimal": show a value and update it about once a second; Verb 37: change program), the noun the thing acted on. Buzz Aldrin's Verb 16 Noun 68 watched DELTAH, the gap between the landing radar's altitude and the computer's.
- **Pinball:** the part of the program that runs the keyboard and display.
- **Native code:** instructions the computer's hardware runs directly.
- **Interpreter:** a program, about 2,000 words of native code, that reads instructions written for an imaginary machine and carries each one out using native code. There was no second processor ([A Computer Inside the Computer](../09-computer-inside.md)).
- **Interpretive code:** the instructions for that imaginary machine, written in the same source files; entered with `TC INTPRET` and left with `EXIT`.

## Running many things at once

- **Job:** a piece of work the computer runs when it has time, in order of priority.
- **Task:** a short piece of work that must run at a set moment.
- **Executive:** the part of the program that gives each job a priority and decides which job runs next.
- **Waitlist:** the list of timed tasks, each booked to run at its moment.
- **Core set:** the block of 12 words a job needs to run in. The lunar module had eight, so no more than eight jobs could wait at once.
- **VAC area:** a scratch pad for the vectors of a job written in interpretive code. The lunar module had five.
- **SERVICER:** the navigation and guidance job that ran every two seconds during a burn: read the accelerometers, update position and speed, steer.
- **Tenant:** our word, not the programmers', for a variable that shares a word of working memory with others at different times ([Travel tips! How to visit the Moon when your memory budget says no!](../08-many-tenants.md)).

## When things go wrong

- **Program alarm:** a numbered code the computer shows when something is wrong. 1202 meant the Executive had run out of core sets, 1201 out of VAC areas.
- **Restart (software restart):** the computer drops all work in progress and starts again the jobs marked as worth bringing back, from their last checkpoints.
- **Checkpoint (phase change):** a note a program writes as it runs, saying where to resume after a restart.
- **POODOO:** the routine that abandons the current program after an alarm.

## Time

- **MET (mission elapsed time):** hours, minutes and seconds since launch. The series also gives US Eastern time (EDT in July 1969).
