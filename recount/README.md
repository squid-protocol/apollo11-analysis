<!-- Added to the repo 2026-12-03 so posts can cite it. Scripts are as run, except agclib.BASE now reads $VIRTUALAGC
(default ../../apollo12/virtualagc). The yaYUL build and *.out files are not included: rebuild yaYUL from the
Virtual AGC checkout to repeat the assembler check. Run: VIRTUALAGC=<checkout> python3 -I recount/share.py (etc.). -->

# Independent recount: Apollo 11 flight-software headline numbers

Blind second count, 2026-12-03. Source: Virtual AGC b2608ca checkout at
`virtualagc/<Program>/*.agc`.
I did not open anything under `tools/`, `twins/`, any `FINDING.md`, `live/sym-*`, or the blog drafts.

All scripts are in `recount/` and were written for this count. Their outputs sit next to them as `*.out`.

- `agclib.py`: reads a program in MAIN.agc include order and excludes HeaderTemplate.agc, MAIN.agc and CONTRACT_AND_APPROVALS.agc. Def-A: cut at the first `#`, collapse whitespace, keep non-empty lines. This also drops `##` lines.
- `ops.py` and `parse.py`: my own line parser. The opcode tables were written from the AGC/yaYUL instruction set.
  - Each line is classed as one of: basic instruction, interpretive opcode line, interpretive operand line, or pseudo-op/data.
  - Interpretive operands are assigned to opcodes. Store codes (STORE/STODL/STOVL/STCALL) carry their operand inline. Push-down operands may be omitted. A ` +3` in the label field is treated as a location marker.
  - Every interpretive operand line found an owner opcode in both programs. One CM line (CM_BODY_ATTITUDE 68) is one operand short.
- **Independent check with the real assembler:** I compiled the checkout's own yaYUL C source into `recount/build/yaYUL` and assembled copies of Luminary099 and Comanche055 (`build/L099/listing.txt`, `build/C055/listing.txt`). Both report 0 fatal errors.
  - My per-line word counts match the assembler on every line: 36,539 words (LM) and 36,504 words (CM), 0 lines differ.
  - My erasable addresses match the yaYUL symbol table: 1,471 of 1,471 E-symbols agree. The other 72 names are register/channel constants (A=0, L=1, …) and also match.

---

## 1. Code lines (def A)

| Program | Code lines |
|---|---|
| Luminary099 (Apollo 11 LM) | **40,039** |
| Comanche055 (Apollo 11 CM) | **39,787** |

Method: `agclib.code_lines()` over all .agc files except the 3 excluded (89 files LM, 83 CM). Script: `agclib.py`. Other programs for reference: Colossus237 38,688; Luminary069 39,143; Luminary210 40,059.

Caveat: an interpretive operand on its own line counts as a code line. So does each pseudo-op line (EQUALS, ERASE, SETLOC, BANK, COUNT*, EBANK=), because def A does not exclude them.

## 2. CM-LM shared code

Three matching rules, all on normalised def-A lines:

- **M, multiset:** sum over distinct lines of min(count in A, count in B), divided by |A|.
- **S, in-order whole program:** the longest common subsequence (LCS) of the two whole-program line sequences in MAIN.agc order, from GNU `diff --minimal`.
- **F, in-order file to file:** the LCS per same-named file, summed.

| | Multiset (M) | In-order whole (S) | In-order file-to-file (F) |
|---|---|---|---|
| LM lines found in CM | 25,597 = **63.9%** | 18,006 = **45.0%** | 17,920 = 44.8% |
| CM lines found in LM | 25,597 = **64.3%** | 18,006 = **45.3%** | 17,920 = 45.0% |

In-order, keeping only matched lines that sit in common runs of at least K lines (`runs.py`):

| Direction | K≥3 | K≥5 | K≥10 |
|---|---|---|---|
| LM in CM | 42.0% | 40.5% | 37.8% |
| CM in LM | 42.2% | 40.7% | 38.0% |

Scripts: `share.py`, `runs.py`.

Caveats:
- The multiset rule credits common one-liners such as `EXTEND`, `TC INTPRET` and `TCF ENDOFJOB` wherever they occur. I read about 45% (in order) as the defensible figure and about 64% as the upper bound.
- Removing all whitespace inside lines changes nothing beyond 0.1 point (`share_nospace.py`).

## 3. Mission carry-over (same rules; share of the Apollo 11 program's lines)

| Pair | Multiset | In-order whole | In-order file-to-file | In-order runs ≥10 |
|---|---|---|---|---|
| (a) Comanche055 found in Colossus237 (Apollo 8 CM) | 92.6% (36,827) | **91.3%** (36,312) | 91.3% | 87.9% |
| (b) Luminary099 found in Luminary069 (Apollo 10 LM) | 94.2% (37,732) | **93.2%** (37,298) | 93.0% | 89.6% |
| (c) Luminary099 found in Luminary210 (Apollo 15-17 LM) | 92.8% (37,175) | **90.4%** (36,208) | 90.4% | 85.0% |

Scripts: `share.py`, `runs.py`.

## 4. Routine names shared by Comanche055 and Luminary099

A routine can be defined three ways:

- **R1:** every column-1 label on an executable line (a basic instruction or an interpretive opcode line). This covers every entry point and internal branch label. Labels on data, EQUALS or ERASE lines are excluded.
- **R2:** R1 labels that are the target of a call-type transfer somewhere in the program. Call-type transfers are:
  - `TC`/`TCR`;
  - `TC BANKCALL|IBNKCALL|ISWCALL|SWCALL|SUPERSW` + CADR;
  - interpretive `CALL`, `STCALL`, `CALRB`, `RTB`;
  - a job or task start: `NOVAC|FINDVAC|SPVAC|WAITLIST|LONGCALL|TWIDDLE|VARDELAY` + 2CADR/ADRES.
- **GG (cross-check only):** GitGalaxy `function_data.func_name` from the rescan DBs.

| Definition | LM routines | CM routines | Shared names | Share of LM | Share of CM |
|---|---|---|---|---|---|
| R1 (all code labels) | 3,325 | 3,412 | **1,986** | 59.7% | 58.2% |
| R2 (called entry points) | 1,117 | 1,188 | **730** | 65.4% | 61.4% |
| GG (GitGalaxy DB) | 1,460 | 1,533 | 967 | 66.2% | 63.1% |

Scripts: `analyse.py` (R1/R2), `gg_names.py` (GG).

Caveat: a shared name is not shared code; it only means the same label exists in both programs.

## 5. Identical links between shared routines

Extraction (`parse.py`):

- **Basic code:** `TC`/`TCR` are calls. `TCF`, `BZF` and `BZMF` are jumps. When the target is BANKCALL/IBNKCALL/POSTJUMP/BANKJUMP or a job/task scheduler, the CADR/2CADR/ADRES word on the next line gives the real target. POSTJUMP and BANKJUMP count as jumps; scheduler starts are kept as a separate kind, "sched".
- **Interpretive code:** `CALL`, `STCALL` and `CALRB` are calls, and `RTB` is a call to an RTB routine. `GOTO`, `BZE`, `BPL`, `BMN`, `BOV`, `BOVB`, `BHIZ` and `TIX,n` are jumps. The flag-and-branch ops (`BON`, `BOFF`, `BONCLR`, `BOFCLR`, `BONSET`, `BOFSET`, `SETGO`, `CLRGO`, `BOFINV`, `BONINV`) are jumps to their second operand.
- **Not resolvable:** indirect transfers (`DTCB`, `INDEX`+TC tables, `CGOTO`/`CCALL`, `BANKJUMP` via A).

A link is (caller, callee). The caller is the routine whose label most recently precedes the transfer in the same file. Self-links are dropped. A link is kept only if both ends are shared names. "Identical" means the same (caller, callee) pair exists in both programs.

| Routine def / link kinds | LM links | CM links | **Identical in both** | Union | Identical / LM | Identical / CM |
|---|---|---|---|---|---|---|
| R1, call+jump | 3,060 | 3,091 | **2,829** | 3,322 | 92.5% | 91.5% |
| R1, call+jump+sched | 3,114 | 3,143 | 2,876 | 3,381 | 92.4% | 91.5% |
| R1, calls only | 1,828 | 1,869 | 1,642 | 2,055 | 89.8% | 87.9% |
| R2, call+jump | 1,643 | 1,620 | **1,443** | 1,820 | 87.8% | 89.1% |
| R2, call+jump+sched | 1,694 | 1,669 | 1,491 | 1,872 | 88.0% | 89.3% |
| R2, calls only | 1,520 | 1,489 | 1,325 | 1,684 | 87.2% | 89.0% |

All transfers extracted: LM 7,717 (4,553 call, 3,018 jump, 146 sched); CM 7,324. Script: `analyse.py`.

Caveat: the result depends on how routines are bounded. Under R1 many links are internal branches between labels.

## 6. Alarm calls in Luminary099

The target set is every entry in ALARM_AND_ABORT.agc: ALARM, ALARM1, ALARM2, VARALARM, PRIOLARM, BAILOUT, BAILOUT1, POODOO, POODOO1, ABORT (= WHIMPER), ABORT2, CURTAINS, CCSHOLE, WHIMPER, GOPOODOO, ALMNCADR. A call site is any of: TC, TCF, BANKCALL+CADR, POSTJUMP+CADR, or an interpretive transfer.

| | All sites | Excluding the 3 sites inside ALARM_AND_ABORT.agc |
|---|---|---|
| **Total alarm/abort calls** | **119** | **116** |
| Light the lamp and carry on (ALARM, ALARM1, ALARM2, VARALARM, CURTAINS) | **69** | **68** |

Breakdown (all sites): ALARM 51, CCSHOLE 22, CURTAINS 11, POODOO 8, BAILOUT1 7, PRIOLARM 7 (all `TC BANKCALL / CADR PRIOLARM`), VARALARM 4, ALARM2 2, POODOO1 2, WHIMPER 2 (TCF), ALARM1 1, ABORT2 1, BAILOUT 1.

By form: 110 TC, 7 BANKCALL/CADR, 2 TCF. None are interpretive. Script: `items.py` (item6), output `items.out`.

Caveats:
- Internal sites: CURTAINS→ALARM2, CCSHOLE→ABORT2 and GOPOODOO→WHIMPER.
- `2CADR GOPOODOO` in RESTART_TABLES is a restart-table entry, not a call, so it is not counted.
- Local alarm wrappers are not counted because they are not in ALARM_AND_ABORT.agc. Examples: ALMCYCLE ×14, GODSPALM ×10, P40ALM, 1406ALM. (ALM/END ×24 is not an alarm call.)
- PRIOLARM is outside the carry-on set as specified. It is a priority display, so it would arguably also count as "carry on", which would make 76 (or 75).

## 7. Interpretive share

What I count: interpretive lines are opcode lines plus their operand lines (a store code with its address counts as one line). Words are assembled 15-bit fixed-memory words: one interpretive opcode line packs 1-2 opcodes into one word, and each operand is one word. These word counts were checked against yaYUL and match on every line.

| | Luminary099 | Comanche055 |
|---|---|---|
| Interpretive code lines | 11,293 | 13,672 |
| **Share of all def-A code lines** | **28.2%** | **34.4%** |
| Share of instruction lines (interpretive + basic, no pseudo/data) | 35.1% | 43.0% |
| Assembled words total (yaYUL) | 36,539 | 36,504 |
| Interpretive words | 11,293 | 13,672 |
| **Share of all assembled words** | **30.9%** | **37.5%** |
| Share of instruction words (excluding constants/tables) | 35.1% | 43.0% |
| Interpretive opcodes (packed 1-2 per line) | 8,281 on 5,498 lines | 9,880 on 6,552 lines |

Scripts: `items.py` (item7), `yayul_words.py` (assembler check), output `yayul_words.out`.

Caveat: a count by opcodes instead of words would put interpretive higher. 8,281 interpretive opcodes against 20,884 basic instructions gives LM 28.4% of operations, but those units are not comparable.

## 8. Luminary099 erasable words with more than one name

Method (`erasable.py`): a mini-assembler for ERASABLE_ASSIGNMENTS.agc.

- It handles SETLOC (octal), ERASE [+n] allocation, and NAME EQUALS/= with a numeric value or a symbol ± offset. Chains are resolved recursively.
- Names with decimal `nnD` values (17 names) are push-down/work-area offsets and are left out.
- All 1,471 resolved E-addresses match yaYUL's symbol table (`yayul_check.py`).
- A name is code-used if it appears as an operand on a def-A line outside ERASABLE_ASSIGNMENTS.agc. EQUALS, =, ERASE, EBANK=, SBANK=, SETLOC, BANK and COUNT lines are excluded. Downlink-list words count as uses.
- A word is named by a name when that name's resolved address equals the word, so the base address only (extents of multi-word ERASE blocks are not spread).
- "Different code" means the sets of using routines differ (routine = R1 enclosing label) or the sets of using files differ.

| Scope | Words named by ≥1 code-used name | ≥2 code-used names | ≥2 names used by different routines | ≥2 names with disjoint routine users | ≥2 names with disjoint file users |
|---|---|---|---|---|---|
| All E-memory 0000-3777 | 917 | **260 (28.4%)** | 260 (28.4%) | 254 (27.7%) | 204 (22.2%) |
| Excluding hardware registers/counters (<0061) | 871 | **241 (27.7%)** | 241 (27.7%) | 238 (27.3%) | 196 (22.5%) |

The busiest word is 2200 (E4) with 8 names: AGSBUFF, ALPHASB, HPERMIN, PITCHANG, RANGE, RR-AZ, RSTACK, WWPOS.

Caveat: overlap of multi-word variables, such as a 6-word vector overlapping another name's middle word, is not counted. That would raise the number.

## 9. COMFAIL instruction count

COMFAIL starts at BURN,_BABY,_BURN line 604.

- **End A (the routine proper):** the first unconditional exit, `TCF ENDOFJOB` at line 618, just before the label COMFAIL1. That gives **11 instructions** (TC UPFLAG, TC UPFLAG, CAF, TS, CCS, TCF +3, TC BANKCALL, CS, TS, TC PHASCHNG, TCF ENDOFJOB), plus 4 inline parameter words (2 ADRES, CADR STCLOK1, OCT 00004). That is 15 lines and 15 words.
- **End B (the whole COMFAIL family, COMFAIL/1/3/4/2):** up to `TCF ENDOFJOB` at line 654, before INVFLAG and the "SUBROUTINES OF THE IGNITION ROUTINE" banner. That gives 31 instructions plus 13 parameter words (44 lines).

Script: `items.py` (item9).

## 10. CALCTFF unchanged across programs

The block is Luminary099's CALCTFF from its label to the line before `T(X)`. It includes its internal labels ENDTFF, NEGTFF, MAXTFF, TFFELL and TFFEL1, and ends with `SL* GOTO / 0 -4,2 / ENDTFF`. That is 165 def-A lines. Test: does the block appear as a contiguous, identical run in each program?

- **In 14 of the 15 listed programs** (Luminary099 itself plus 13 others): Comanche055, Colossus237, Luminary069, Luminary210, Luminary116, Luminary131, Luminary178, Comanche067, Comanche072, Colossus249, Artemis072, Skylark048, Comanche045.
- **Differs only in Sundance306ish:** `VONE'`→`VONE`, `DOT SL3`→`DOT` + `SL2 DDV / TFF/RTMU`, and a different ENDTFF tail (`SR1 DDV`, `BOV RVQ`). Its version is 167 lines.
- The extended block that also includes the T(X) polynomial (175 lines) gives the same 14/15 once all whitespace is ignored. With whitespace only collapsed, it matches in Luminary099 alone, because other transcriptions write `E-1*` where Luminary099 has `E-1 *`, a transcription-spacing difference.

Script: `calctff.py`, output `calctff.out`.

## 11. Restart checkpoint calls (PHASCHNG family) in Luminary099

| Form | Count |
|---|---|
| `TC PHASCHNG` | **120** |
| `TC 2PHSCHNG` | **10** |
| `TC PHSCHNGA` | **1** |
| Subtotal: PHASE_TABLE_MAINTENANCE entries | **131** |
| `TC FASTCHNG` (Luminary's specialised PHASCHNG in LUNAR_LANDING_GUIDANCE_EQUATIONS) | 9 |
| Including FASTCHNG | **140** |

No TCF forms and no interpretive forms. Script: `items.py` (item11).

Not counted:
- TCF PHASJUMP (1), TCF NEWPHASE (a landing-guidance label), TCF DNPHASE1 and TCF P40PHS1, because they are not restart checkpoints.
- For context: 38 direct stores into the phase registers (`DXCH -PHASEn` ×35, `TS PHASE1`/`-PHASE1` ×3). These are restart-state writes that bypass PHASCHNG.

---

## Summary table

| # | Quantity | My count |
|---|---|---|
| 1 | Code lines, LM / CM | 40,039 / 39,787 |
| 2 | CM-LM shared, in-order (LM / CM) | 45.0% / 45.3% (file-to-file 44.8 / 45.0; runs ≥10 37.8 / 38.0) |
| 2 | CM-LM shared, multiset (LM / CM) | 63.9% / 64.3% |
| 3a | Comanche055 in Colossus237 (in-order / multiset) | 91.3% / 92.6% |
| 3b | Luminary099 in Luminary069 | 93.2% / 94.2% |
| 3c | Luminary099 in Luminary210 | 90.4% / 92.8% |
| 4 | Shared routine names, R1 all code labels | 1,986 (LM 3,325 → 59.7%; CM 3,412 → 58.2%) |
| 4 | Shared routine names, R2 called entry points | 730 (LM 1,117 → 65.4%; CM 1,188 → 61.4%) |
| 4 | (GitGalaxy DB cross-check) | 967 (LM 1,460; CM 1,533) |
| 5 | Identical links, R1, call+jump | 2,829 of LM 3,060 / CM 3,091 (union 3,322) |
| 5 | Identical links, R2, call+jump | 1,443 of LM 1,643 / CM 1,620 (union 1,820) |
| 6 | LM alarm calls total / carry-on | 119 / 69 (excluding internal sites: 116 / 68) |
| 7 | Interpretive share of code lines, LM / CM | 28.2% / 34.4% |
| 7 | Interpretive share of assembled words, LM / CM | 30.9% / 37.5% (of instruction words 35.1% / 43.0%) |
| 8 | LM erasable words with ≥2 code-used names | 260 of 917 (28.4%); excluding registers 241 of 871; disjoint-file users 204 |
| 9 | COMFAIL instructions | 11 (+4 parameter words) to the first TCF ENDOFJOB; 31 (+13) for the whole COMFAIL family |
| 10 | Programs with CALCTFF unchanged | 14 of 15 (all but Sundance306ish) |
| 11 | PHASCHNG-family calls in LM | 131 (120 PHASCHNG + 10 2PHSCHNG + 1 PHSCHNGA); 140 with 9 FASTCHNG |
