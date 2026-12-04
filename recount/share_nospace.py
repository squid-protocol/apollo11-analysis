"""Sensitivity for items 2/3: same as share.py but with ALL whitespace removed from each def-A line."""
import agclib, share
orig = agclib.code_lines
agclib.code_lines = lambda p: [(a, b, c, d.replace(" ", "")) for (a, b, c, d) in orig(p)]
for pa, pb in share.pairs: share.compare(pa, pb)
