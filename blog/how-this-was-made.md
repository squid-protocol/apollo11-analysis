---
title: "How this series was made"
subtitle: "Who asked the questions, who wrote the drafts, and how the facts were checked."
---

## A note before you start

I know some readers will be put off by how much AI went into this series. It was used heavily: to analyse the code, to draft the posts, and to review them. It also left its marks on the writing style. I want to be plain about that, so this page sets out what the machines did and what I did.

The ideas, the questions and the final calls are mine. I chose what to look at and what each post should say. I made the judgment calls when the evidence was thin, and I have read every article. Every stage was reviewed by a person before the next one started.
<!-- OWNER: "every stage was reviewed by a person" is your statement; the evidence shows your review at outline, draft and proof stages, but not that you read every reviewer report. -->

## How it was made

1. **Exploring the code.** It started with [GitGalaxy](https://github.com/squid-protocol/gitgalaxy), my code-scanning tool. To make its map of the Apollo 11 code trustworthy, AI agents (Claude and Gemini) first read the 1969 source themselves, each without seeing the scanner's output. Their answers were graded against the scan, and every disagreement was settled by reading the source. The scanner was fixed and rerun about two dozen times. By the end, its call graph agreed with the readers on 6,005 of 6,006 calls in one set of keys and on 5,666 of 5,666 in the other.
2. **My observations.** From the scans, the side-by-side call graphs and the source itself I wrote down whatever struck me, in no order: the two programs look like twins; there are jokes in the comments; the code plans for its own failure; one routine is about leaving the Moon if the engine fails.
<!-- OWNER: no single "observations" file was found; this is reconstructed from your chat requests 2-3 Dec. Swap in your own examples if you like. -->
3. **Topics.** Over time those notes became topics, then posts, then three tracks: the machine, the flight, and the code as a record.
4. **Checking.** Every claim was checked against the code and the documents, and explored again where the check failed. Some findings changed; some were dropped.
5. **Drafting.** AI wrote the drafts from outlines I approved.
6. **Review.** Each draft went to a panel of AI reviewers, through automatic checks, and to me. Then it was revised and reviewed again.

## The checks, in numbers

- **Quotes.** Every quotation of the Apollo code that cites its lines (197 quotations and code blocks across the series) is matched against the [Virtual AGC](https://github.com/virtualagc/virtualagc) transcription at commit b2608ca by a script, `tools/check_quotes.py`. At the time of writing, 0 failed. A post cannot pass the publication gate until all of them match.
- **Outside sources.** One fact-check covered the claims taken from books, papers, NASA reports and mission transcripts: 131 checked items. Of those, 87 were confirmed, 14 corrected, 8 not found (and softened or cut), and 11 sent to me to decide.
- **Headline numbers.** An agent that was not shown our scripts recounted the main numbers from scratch. Its word counts matched the original Apollo assembler, rebuilt from source, on every line.
- **Review panels.** There are 68 review reports in the repo. They come from up to seven reviewers, each reading alone: a general reader, a domain expert, a Hacker News AI-skeptic, a publisher, a fact-checker, a sentence reviewer and a proofreader. On top of those, the whole series was reviewed three times for framing and structure.
- **A blind test of the edits.** A fresh judge compared 24 paragraphs before and after the sentence pass, without being told which was which. The edited version won 16, the original won 4, and 4 were ties. The four old wordings that won were restored.
- **My decisions.** The posts' "Before publishing" checklists hold 335 items (243 done). 66 of them name a call I made or still have to make.
- **My part in the chats.** Over four days and nine working sessions I sent 140 instructions, questions and corrections. A few of them:
  - "I think the for the curious sections are just too dense now": every fold was cut back to one line of thought.
  - "I agree we should use the Virtual AGC as the proper source."
  - Never claim we were "first" to find something; say "not that we found" and cite the nearest earlier work.
  - "Don't change the length, but make a separate article that is shorter."
  - Check our conclusions about the landing alarms against Don Eyles's own account.
  - "The tech explanation ... gets beyond my head": the post was cut back and the detail moved into the "For the curious" sections.

*How we counted:* quotes by running the checker on every post on 5 December 2026, after the folds were cut back; fact-check items from the verdict table in `blog/outlines/fact-check-2026-12-03.md`; reports as `.md` files under `blog/reviews/` (briefs excluded); checklist lines under "Before publishing" in the 17 series files; messages as my distinct typed messages in the project's chat logs, 2-5 December 2026.

## Who did what

| People (me) | AI (Anthropic's Claude; Google's Gemini for some independent reads) |
|---|---|
| Chose the topics and the questions | Read and analysed the code and wrote the analysis scripts |
| Set the frame, the tracks and the titles | Drafted every post, figure and interactive page |
| Ruled on uncertain facts and wording | Reviewed drafts as seven separate reviewers |
| Proofread printed copies and sent back notes | Checked quotes and outside sources, and recounted the numbers |
| Decided what is published | Applied the fixes I approved |

<!-- OWNER: say here if anyone besides you (a friend, an editor) read drafts; the evidence only shows you. -->

## What might still be wrong

The interactive pages are partly labelled by algorithms and agents: the twin pairs, the easter-egg tags and the interpreter labels. These were spot-checked, not read line by line, so expect some mislabels. If you find a mistake anywhere, please open an issue on [apollo11-analysis](https://github.com/squid-protocol/apollo11-analysis/issues).

## Links

- My GitHub: [github.com/squid-protocol](https://github.com/squid-protocol)
- The analysis, data and scripts: [squid-protocol/apollo11-analysis](https://github.com/squid-protocol/apollo11-analysis)
- GitGalaxy, the scanner: [squid-protocol/gitgalaxy](https://github.com/squid-protocol/gitgalaxy)
- The 1969 source: [Virtual AGC](https://github.com/virtualagc/virtualagc), commit b2608ca
