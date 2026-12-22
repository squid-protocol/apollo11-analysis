---
title: "How we measured: The Only Way Home"
subtitle: "Methods for post 8: where LETABORT is set and cleared, the liftoff-mass seed, and the radar for the ascent"
---

> **Draft.** Methods for [The Only Way Home](../13-the-only-way-home.md). Series-wide rules are on [How we measured](index.md). Code is Luminary 099. Mission times are from the Mission Report, Table 3-I.

## Every use of LETABORT

We searched for the flag's name and its bit in all of Luminary 099. Apart from its two definitions it appears in:

| Where | What it does |
|---|---|
| BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc, lines 458-460 | sets it at descent ignition (the only place that sets it) |
| THE_LUNAR_LANDING.agc, line 305 | clears it (P68, landing confirmed) |
| P70-P71.agc, lines 78-79 and 386-387 | tests it |
| P70-P71.agc, lines 345-346 | clears it (P71RET) |
| ASCENT_GUIDANCE.agc, lines 568-569 | clears it (TERMASC) |

A fresh start also zeroes the whole flag word (FRESH_START_AND_RESTART.agc, lines 177-178, and SWINIT +9D at line 621).

## The liftoff mass the ascent starts from

The ascent guidance needs the vehicle's mass before it has any measurements. The program carries one, "PREDICATED ON A LIFTOFF MASS OF ... 4869.9 KG (SNA-8-D-027 7/11/68)" ([CONTROLLED_CONSTANTS.agc, lines 71-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONTROLLED_CONSTANTS.agc#L71-L75)). P12INIT loads it ([P12.agc, lines 186-188](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P12.agc#L186-L188); its comment says it is used for P12 and P71) as the first 1/ΔV values, and the ascent guidance replaces them with measured ones on each pass ([ASCENT_GUIDANCE.agc, lines 63-73](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASCENT_GUIDANCE.agc#L63-L73)). For comparison, the Mission Report (Table A-I) gives 10,776.6 lb, about 4,888 kg, at lunar liftoff.

## The radar for the ascent

"In accordance with ground instructions, the rendezvous radar was placed in the antenna SLEW position with the circuit breakers off for ascent to avoid recurrence of the alarms experienced during descent" (Mission Report, p. 4-17). [Landing on the Moon during a Memory Flush](../04-program-alarm.md) tells the descent story.

## A size comparison we dropped

An earlier draft set the abort programs against the engine-failure check. P70-P71.agc is 319 code lines (the whole file, which also holds R10 and R11); COMFAIL is 44; ASCENT_GUIDANCE's engine-failure test is 2. These are not like for like: one is a file, the others routines, and COMFAIL serves every burn. So the post leaves the comparison out.
