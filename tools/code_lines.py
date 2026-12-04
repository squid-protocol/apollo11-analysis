"""Shared source helpers: what a "code line" is, which files make up a program, and how file names are compared.

Code line (definition A, used for every whole-program number in this repo): a source line that is not blank and not
only a comment. The comment (`#` to end of line) is removed and whitespace is collapsed; what is left is the line's
code text (`code_text`). Counted over the whole program: every .agc file except Virtual AGC's non-program files
(`NON_PROGRAM`). Apollo 11 at Virtual AGC b2608ca: Luminary099 40,039, Comanche055 39,787.

Studies that work routine by routine also count "code lines inside routines" (the lines inside GalaxyScope's routine
spans); they must say so. In Luminary099 those are 33,967 of the 40,039 (85%).

File names: Virtual AGC spells some files differently between programs (and from other copies of the source), e.g.
`P30,P37` / `P30-P37`, `PINBALL_GAME__BUTTONS_AND_LIGHTS` / `PINBALL_GAME_BUTTONS_AND_LIGHTS`. `file_key` folds
case and every run of `-`, `_`, `,` and spaces to one `_`, so those compare equal. `find_files` resolves a list of
expected names against a program and fails loudly on a name that matches nothing or more than one file.

Run with python -I, so import it as:
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from code_lines import ...
"""
import re
from pathlib import Path

NON_PROGRAM = frozenset({'HeaderTemplate.agc', 'MAIN.agc', 'CONTRACT_AND_APPROVALS.agc'})


def code_text(line):
    """A line's code: comment removed, whitespace collapsed. Empty string = not a code line."""
    return re.sub(r'\s+', ' ', line.split('#')[0]).strip()


def is_code(line):
    return bool(code_text(line))


def file_key(name):
    """Normalised file name: no directory or .agc, upper case, runs of - _ , and spaces folded to one _."""
    stem = Path(str(name)).name
    if stem.lower().endswith('.agc'): stem = stem[:-4]
    return re.sub(r'[-_,\s]+', '_', stem.upper()).strip('_')


def program_files(src_dir):
    """The program's source files (definition A): every .agc under src_dir except NON_PROGRAM, sorted by name.
    Fails if two files share a name (the tools key files by name)."""
    files = sorted((p for p in Path(src_dir).rglob('*.agc') if p.name not in NON_PROGRAM), key=lambda p: p.name)
    if not files: raise SystemExit(f'no .agc files under {src_dir}')
    names = [p.name for p in files]
    dup = sorted({n for n in names if names.count(n) > 1})
    if dup: raise SystemExit(f'{src_dir}: duplicate file names {dup}')
    return files


def file_code_lines(path):
    """Number of code lines (definition A) in one file."""
    return sum(1 for ln in Path(path).read_text(errors='replace').splitlines() if is_code(ln))


def program_code_lines(src_dir):
    """{file name: code lines} over the program's files (definition A)."""
    return {p.name: file_code_lines(p) for p in program_files(src_dir)}


def find_files(names, available, what='file'):
    """Map each expected name to the one available file with the same file_key. Raises on no match or an ambiguous one.
    names: iterable of expected names; available: iterable of file names (or stems) in the program."""
    by = {}
    for a in available: by.setdefault(file_key(a), []).append(a)
    out, missing, ambiguous = {}, [], []
    for n in names:
        hit = by.get(file_key(n), [])
        if len(hit) == 1: out[n] = hit[0]
        elif not hit: missing.append(n)
        else: ambiguous.append((n, hit))
    if missing or ambiguous:
        raise SystemExit(f'{what}: no match for {missing}; ambiguous {ambiguous}')
    return out


if __name__ == '__main__':   # python3 -I tools/code_lines.py src_Luminary099 ...  -> definition-A totals
    import sys
    for d in sys.argv[1:]:
        c = program_code_lines(d)
        print(f'{d}: {len(c)} files, {sum(c.values()):,} code lines (definition A)')
