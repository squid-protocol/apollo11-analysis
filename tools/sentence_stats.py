#!/usr/bin/env python3
"""Sentence statistics for the blog drafts: length, readability and murk markers, per post.

Reads only what a reader sees: drops front matter, HTML comments, fenced code, tables, "Before publishing" and
everything after it, and link targets. Splits prose into sentences and reports, per file:
  sentences, mean and median words, share over 30 and over 40 words, Flesch reading ease and grade (syllables by a
  vowel-group heuristic, so treat them as rough), and counts of murk markers:
    passive  - a form of "be" followed by a word ending -ed/-en (heuristic; misses irregulars, catches some adjectives)
    nominal  - words ending -tion/-sion/-ment/-ance/-ence/-ity (abstract nouns), per 100 words
    hedge    - about, perhaps, roughly, some, fairly, quite, rather, somewhat, likely, may, might, could
    there/it - sentences opening "There is/are/was/were" or "It is/was"
    paren    - parenthetical asides per sentence
    tells    - stock AI-writing patterns: "not X but Y", "isn't just", "it's not ... it's", colon setups ("Here's
               the thing:"), "the answer is", rhetorical "So what" openers
With --flag, also lists each sentence over 35 words and each sentence with two or more markers, with its line.

Usage: python3 -I tools/sentence_stats.py [--flag] FILE.md [FILE.md ...]
"""
import re, statistics, sys

BE = r'\b(?:is|are|was|were|be|been|being)\b'
PASSIVE = re.compile(BE + r'\s+(?:\w+ly\s+)?\w+(?:ed|en)\b', re.I)
NOMINAL = re.compile(r'\b\w{3,}(?:tion|sion|ment|ance|ence|ity)s?\b', re.I)
HEDGE = re.compile(r'\b(?:about|perhaps|roughly|some|fairly|quite|rather|somewhat|likely|may|might|could)\b', re.I)
THERE = re.compile(r'^(?:There (?:is|are|was|were)|It (?:is|was))\b')
TELLS = re.compile(r"\bnot (?:just |only |merely )?\w+(?: \w+){0,3}, but\b|\bisn't just\b|\bit's not\b.{0,40}\bit's\b|"
                   r"\bhere's (?:the|what|why)\b|\bthe answer is\b|^So what\b|\bthe real (?:question|story|lesson)\b", re.I)


def prose(text):
    """(line number, text) of reader-visible prose."""
    text = re.sub(r'\A---\n.*?\n---\n', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    out, fence = [], False
    for n, line in enumerate(text.split('\n'), 1):
        if line.startswith('```'):
            fence = not fence
            continue
        if re.match(r'^## (Before publishing|Sources)\b', line):
            break
        if fence or line.lstrip().startswith('|') or line.startswith('<iframe') or not line.strip():
            out.append((n, ''))
            continue
        line = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', line)
        line = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', line)
        line = re.sub(r'<[^>]+>', '', line)
        line = re.sub(r'^\s*(?:#+|[-*>]|\d+\.)\s*', '', line)
        line = line.replace('**', '').replace('`', '')
        out.append((n, line))
    return out


def sentences(lines):
    """Join paragraphs and split into sentences, keeping the first line number of each."""
    paras, cur, start = [], [], None
    for n, l in lines + [(0, '')]:
        if l.strip():
            start = start or n
            cur.append(l.strip())
        elif cur:
            paras.append((start, ' '.join(cur)))
            cur, start = [], None
    out = []
    for n, p in paras:
        p = re.sub(r'\b(e\.g|i\.e|etc|vs|Vol|vol|no|pp|p|Fig|Dr|St|approx|Table)\.', r'\1<DOT>', p)
        p = re.sub(r'(\d)\.(\d)', r'\1<DOT>\2', p)
        for s in re.split(r'(?:(?<=[.!?])|(?<=[.!?]["”)]))\s+(?=["“(*]?[A-Z0-9])', p):
            s = s.replace('<DOT>', '.').strip()
            if len(re.findall(r"[A-Za-z0-9']+", s)) >= 3:
                out.append((n, s))
    return out


def syllables(w):
    w = w.lower()
    g = len(re.findall(r'[aeiouy]+', w)) - (1 if w.endswith('e') and not w.endswith('le') else 0)
    return max(1, g)


def stats(path, flag):
    sents = sentences(prose(open(path, encoding='utf-8').read()))
    if not sents:
        return None
    words = [re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", s) for _, s in sents]
    lens = [len(w) for w in words]
    allw = [x for w in words for x in w]
    syl = sum(syllables(x) for x in allw if x[0].isalpha()) + sum(1 for x in allw if not x[0].isalpha())
    nw, ns = len(allw), len(sents)
    ease = 206.835 - 1.015 * nw / ns - 84.6 * syl / nw
    grade = 0.39 * nw / ns + 11.8 * syl / nw - 15.59
    m = {k: 0 for k in ('passive', 'nominal', 'hedge', 'there', 'paren', 'tells')}
    flagged = []
    for (n, s), w in zip(sents, words):
        marks = []
        for k, rx in (('passive', PASSIVE), ('hedge', HEDGE), ('tells', TELLS)):
            c = len(rx.findall(s))
            m[k] += c
            if c and k != 'hedge':
                marks.append(k)
        nom = len(NOMINAL.findall(s))
        m['nominal'] += nom
        if nom >= 3:
            marks.append(f'{nom} abstract nouns')
        if THERE.match(s):
            m['there'] += 1
            marks.append('there/it opener')
        p = s.count('(')
        m['paren'] += p
        if p >= 2:
            marks.append(f'{p} asides')
        if len(w) > 35 or len(marks) >= 2:
            flagged.append((n, len(w), marks, s))
    row = dict(file=path, sentences=ns, words=nw, mean=sum(lens) / ns, median=statistics.median(lens),
               over30=sum(l > 30 for l in lens) / ns, over40=sum(l > 40 for l in lens) / ns, longest=max(lens),
               ease=ease, grade=grade, passive=m['passive'], nominal100=100 * m['nominal'] / nw, hedge=m['hedge'],
               there=m['there'], paren_per_s=m['paren'] / ns, tells=m['tells'])
    return row, flagged


def main():
    flag = '--flag' in sys.argv
    files = [a for a in sys.argv[1:] if a != '--flag']
    if not files:
        sys.exit(__doc__)
    print(f"{'file':44} {'sent':>5} {'mean':>5} {'med':>4} {'>30':>5} {'>40':>5} {'max':>4} {'ease':>5} {'grade':>5}"
          f" {'pass':>4} {'nom%':>5} {'hedg':>4} {'th/it':>5} {'par/s':>5} {'tell':>4}")
    detail = []
    for f in files:
        r = stats(f, flag)
        if not r:
            continue
        row, fl = r
        print(f"{row['file'][-44:]:44} {row['sentences']:5d} {row['mean']:5.1f} {row['median']:4.0f} {row['over30']:5.0%}"
              f" {row['over40']:5.0%} {row['longest']:4d} {row['ease']:5.0f} {row['grade']:5.1f} {row['passive']:4d}"
              f" {row['nominal100']:5.1f} {row['hedge']:4d} {row['there']:5d} {row['paren_per_s']:5.2f} {row['tells']:4d}")
        detail.append((f, fl))
    if flag:
        for f, fl in detail:
            print(f'\n== {f}: {len(fl)} flagged')
            for n, ln, marks, s in fl:
                print(f'  line {n} [{ln} words{"; " + ", ".join(marks) if marks else ""}] {s}')


if __name__ == '__main__':
    main()
