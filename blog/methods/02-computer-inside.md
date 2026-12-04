---
title: "How we measured: A Computer Inside the Computer"
subtitle: "Methods for post 2: the interpreter census, the decoding check and the memory-savings model"
---

> **Draft.** Methods for [A Computer Inside the Computer](../09-computer-inside.md). Series-wide rules are on [How we measured](index.md).

## Where the numbers come from

Every number in the post comes from `tools/interpreter_census.py`, which writes `interpreter/summary.json`. It reads Luminary 099 (lunar module) and Comanche 055 (command module) and, for each source line, the words Virtual AGC's assembler (yaYUL) produced for it. Those words are taken from Virtual AGC's assembled listings (`https://www.ibiblio.org/apollo/listings/<program>/<file>.agc.html`), matched to the source by text. Opcode numbers come from the Block II table in yaYUL's `Pass.c`, taken as facts: name, octal code, operand count.

## The census

| | Luminary 099 (LM) | Comanche 055 (CM) |
|---|---|---|
| Words of program memory used | 36,539 of 36,864 (99.1%) | 36,504 of 36,864 (99.0%) |
| Words classified | 36,220 | 36,090 |
| Native (machine) code | 20,732 | 18,027 |
| Interpretive code | 11,275 | 13,622 |
| Data | 4,066 | 4,307 |
| Other | 147 | 134 |
| Interpretive share of code (native + interpretive) | **35.2%** | **43.0%** |
| Interpretive share of all assembled words | 30.9% | 37.5% |
| Interpretive operations | 8,263 | 9,863 |
| The interpreter itself (INTERPRETER.agc) | 2,076 words | 2,074 words |

Words not classified are those we could not match from the listings. The interpreter's size leaves out RTB_OP_CODES (130 words LM, 199 CM). "About a third" in the post means the share of instructions in the lunar module; the command module's share is 43%.

## How a word is classified

Lines are sorted by their operator. The operand words an interpretive opcode expects count as interpretive, even when an operand happens to share a name with a machine instruction (the Kepler loop has a variable named TC). A *mixed* routine is a labelled routine with both native and interpretive words.

## The decoding check

Our decoder unpacks the two opcodes in each interpretive word. It gives the names in the source for all 4,167 opcode words in Luminary 099 and all 5,004 in Comanche 055. This checks our decoder against yaYUL's listings and opcode table, which are a modern reconstruction. It does not check them against 1969 hardware.

## TRNSPSPD, the same routine in both forms

- Command module: [Comanche055 ANGLFIND.agc, lines 298-317](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L298-L317), 19 interpretive words.
- Lunar module: [Luminary099 ATTITUDE_MANEUVER_ROUTINE.agc, lines 682-702](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L682-L702): EXIT, then 18 native words (9 `INDEX FIXLOC` / `DXCH` pairs), then `TC INTPRET` and `RVQ`, 21 words in all.

Source: `twins_v1_literals_offsets/FINDING.md`, line 54.

## Where each language lives (lunar module)

| File | Interpretive words of code words |
|---|---|
| LUNAR_LANDING_GUIDANCE_EQUATIONS | 321 of 915 (35%) |
| SERVICER | 286 of 1,101 (26%) |
| P20-P25 | 39% |

## The savings model

The post estimates how much memory the interpreter saved with a simple model: each interpretive operation, written out in machine code, would have taken *k* words. The saving is

(8,263 × *k*) − (11,275 + 2,076)

for *k* = 2 and *k* = 3, where 11,275 is the interpretive code and 2,076 the interpreter itself. The 8,263 operations include 610 STORE and 250 EXIT. This is a bracket, not a measurement: nobody rewrote the program to find out.

## The interpreter in both programs

The interpreter is 99.6% the same code in Comanche 055 and Luminary 099 (`shared_code/FINDING.md`, line 19). An earlier outline said 99.7%.

## Generated pieces

- `interpreter/index.html` and `interpreter/data.js` (`tools/interpreter_census.py`)
- `img/09-languages.svg` (`tools/interpreter_chart.py`)
