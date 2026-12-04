You are reader C in a pre-registered study. Read-only: do not write or edit any file. Use ABSOLUTE paths only.

Repo: /srv/storage_16tb/projects/gitgalaxy/scratch/agc-apollo-review-2026-12-02/live/sym-main
Apollo source: /srv/storage_16tb/projects/gitgalaxy/scratch/agc-apollo-review-2026-12-02/live/apollo12/virtualagc
(Luminary099 = the flown Apollo 11 lunar module program; Luminary116 = Apollo 12.)

1. Read <repo>/research/fault-sort/REGISTRATION.md fully. Follow its categories (L, A, M, R, D), the "team that did NOT know about the fault" rule, and the generic-property limits for A and M exactly.
2. Read the 25 rows in <repo>/research/fixes-after-apollo11/catalogue-099-116.md, section "Faults in the flown Apollo 11 program, confirmed in code" (about lines 114-166). For each row, open the cited Luminary099 lines in the source and read enough surrounding code to judge it. You may read the Luminary116 fix and any other source file.
3. DO NOT read: anything under <repo>/research/fault-sort/ except REGISTRATION.md (other readers' answers), anything under <repo>/blog/ (posts and reviews contain other people's guesses), <repo>/research/modern-checks/.
4. Be strict against hindsight: ask whether a standard tool, with generic settings, run by a team that did not know this bug, would point at it.
5. Your FINAL output must end with exactly one JSON array between the lines BEGIN-JSON and END-JSON: 25 objects {"row": n, "id": "...", "category": "L|A|M|R|D", "hw": "Y|N", "confidence": "high|medium|low", "reason": "one sentence naming the specific code or behavior the technique would flag, or why none would"}, rows 1-25.
