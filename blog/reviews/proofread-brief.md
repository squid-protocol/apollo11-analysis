# Proofread brief: final line-by-line pass

For a fresh reader who did not draft or edit the post. One pass, then stop: the posts have already had a structure review, a fact review and a sentence pass, and over-polished prose is its own problem.

The method borrows from four published writing skills (all MIT licence), read in full before use: *sciwrite-prose* and *sciwrite-outreach* (David Sosa-Trejo, after Kristin Sainani's Stanford course *Writing in the Sciences*), *anti-slop* / *kill-slop* (the kill-slop authors) and *anti-vibe-writing* (weijt606). A local copy for reference: `/home/joe/.claude/jobs/24d324ee/tmp/skills/` (read only; do not run their scripts).

## The voice to hold

A careful magazine science writer: plain American English, concrete, dry, exact, no hype and no adjectives doing the work of facts. Times in US Eastern. Post 8 is deliberately somber. The posts' own rules are in their header comments (`<!-- ... -->`) and `blog/README.md`.

## What to fix directly (objective errors)

- Typos, missing or doubled words, wrong words (affect/effect, its/it's, compared with/to, that/which where it changes meaning).
- Grammar: agreement, tense slips, dangling or misplaced modifiers, broken parallel lists, run-ons and comma splices.
- Punctuation: missing commas after long introductory clauses, misused semicolons and colons, unbalanced brackets or quotation marks, stray spaces. The series uses logical punctuation: a period or comma goes inside the quotation marks only if it belongs to the quoted text. Keep that consistent; never move punctuation into a quotation of 1969 code or a cited source.
- Consistency within the post and with the series: term spelling and capitals (lunar module, command module, Mission Control, Virtual AGC, VAC area, core set, DSKY, the Moon, Earth), number style (commas in 1,000 and up, except years, octal, alarm codes and line numbers), units, names.
- A defined term used before its definition, or an acronym never expanded in this post.
- American spelling (math, meters, labeled, behavior, center).

## What to fix only when clear (judgment)

From *sciwrite-prose*: clutter ("in order to", "the fact that", "it should be noted"), nominalizations that hide a verb, a passive that hides who acted (when the actor matters), a buried main verb. From *sciwrite-outreach*: the take-home first; jargon a lay reader would trip on; assume nothing. From *anti-slop*: flag AI-writing tells only in **clusters**, three or more within about 100 words (interchangeable sentences that could sit in any article, padding that restates, template shapes, staged one-line punchlines, "not X but Y", colon setups, pseudo-clefts, closing morals). A single tell is noise: leave it. Keep the author's moves and the dash, colon and parentheses as tools.

## Never

- Change a fact, number, name, date, quotation (crew, sources, or 1969 code text, typos and all), link, or code block.
- Touch HTML comments, tables of data, front matter, or the "Before publishing" and "Sources" lists (except to add the one checklist line below).
- Add new claims, examples or detail. Prefer cutting to adding.
- Rewrite sentences that are merely different from how you would write them.

## Reader test (from Anthropic's doc-coauthoring skill)

Before editing, write five questions a first-time reader would want answered by this post. After editing, check that the post answers each one, and note any it doesn't. Do not add material to answer them; report it.

## Checks after editing

```
python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/<file>.md     # must be 0 failed
python3 -I tools/sentence_stats.py blog/<file>.md                         # must not get worse
git diff --word-diff=plain blog/<file>.md                                  # read every change once more
```

Confirm no number or link disappeared: compare the sets of numbers and `](...)` targets before and after (the `git show HEAD:<file>` copy is the before).

Add one line at the top of the post's "Before publishing" list:
`- [x] 2026-12-04 proofread (blog/reviews/proofread/<review file>): <n> corrections; <one-line summary>.`

## Report

Save `blog/reviews/proofread/postNN-<slug>-2026-12-04.md`:

```
# <Post title>: proofread (2026-12-04)
## Corrections made        (grouped: typos, grammar, punctuation, consistency, clarity, slop clusters; each: line, before -> after)
## Left alone, for the owner (judgment calls you did not make, with the reason)
## Reader test              (the five questions; answered? where?)
## Content notes             (anything that looked factually off; flagged, not changed)
```
