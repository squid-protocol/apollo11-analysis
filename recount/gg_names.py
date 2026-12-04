"""Cross-check only: routine names from the GitGalaxy rescan DBs (function_data.func_name)."""
import sqlite3
import os
# GitGalaxy rescan folder (cross-check only). Override with RESCAN=/path/to/rescan-fbe02c.
D = os.environ.get("RESCAN", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "rescan-fbe02c"))
def names(p):
    c = sqlite3.connect(f"file:{D}/scan_{p}/src_{p}_galaxy_master.db?mode=ro", uri=True)
    return set(r[0] for r in c.execute("select func_name from function_data"))
if __name__ == "__main__":
    import parse, analyse
    L, C = names("Luminary099"), names("Comanche055")
    print("GitGalaxy routines LM", len(L), "CM", len(C), "shared", len(L & C))
    pl = analyse.program("Luminary099"); pc = analyse.program("Comanche055")
    print("GG names that are my R1 labels: LM", len(L & pl[2]), "CM", len(C & pc[2]))
