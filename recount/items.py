"""Items 6 (alarm calls), 7 (interpretive share), 9 (COMFAIL), 11 (PHASCHNG family)."""
import collections, parse

ALARMS = ["ALARM", "ALARM1", "ALARM2", "VARALARM", "PRIOLARM", "BAILOUT", "BAILOUT1", "POODOO", "POODOO1",
          "ABORT", "ABORT2", "CURTAINS", "CCSHOLE", "WHIMPER", "GOPOODOO", "ALMNCADR"]
CARRY_ON = {"ALARM", "ALARM1", "ALARM2", "VARALARM", "CURTAINS"}

def item6(prog="Luminary099"):
    R = parse.parse(prog)
    sites = []
    for r in R:
        for k, f, t in r.get("xfer", []):
            if t in ALARMS: sites.append((r["file"], r["line"], f, t))
    # also bare address-constant references (CADR/2CADR/ADRES/GENADR/FCADR) to alarm routines, not via TC
    refs = [(r["file"], r["line"], r["toks"][0], r["toks"][1]) for r in R
            if r["mode"] == "pseudo" and len(r["toks"]) > 1 and r["toks"][0] in ("CADR", "2CADR", "FCADR", "GENADR", "ADRES", "2FCADR")
            and r["toks"][1] in ALARMS]
    print(f"== item 6 {prog}")
    for excl in (False, True):
        s = [x for x in sites if not (excl and x[0] == "ALARM_AND_ABORT.agc")]
        # a BANKCALL/POSTJUMP+CADR site yields two xfers (TC BANKCALL and CADR X); target X only counted once anyway
        c = collections.Counter(x[3] for x in s)
        tot = sum(c.values()); co = sum(v for k, v in c.items() if k in CARRY_ON)
        print(("excluding ALARM_AND_ABORT.agc itself" if excl else "all sites"), "total", tot, "carry-on", co, dict(c.most_common()))
        print("   by form", dict(collections.Counter(x[2] for x in s)))
    print("  address-constant refs to alarm routines (not counted above):", refs)
    return sites

def item7(prog):
    R = parse.parse(prog)
    n = len(R)
    interp_lines = sum(1 for r in R if r["mode"] == "interp" or r.get("owner") is not None)
    basic_lines = sum(1 for r in R if r["mode"] == "basic")
    words = collections.Counter()
    for r in R:
        if r["mode"] == "interp" or r.get("owner") is not None: words["interp"] += r["words"]
        elif r["mode"] == "basic": words["basic"] += r["words"]
        else: words["data/pseudo"] += r["words"]
    iops = sum(len(r.get("iops", [])) for r in R)
    tw = sum(words.values())
    print(f"== item 7 {prog}: def-A lines {n}; interpretive lines (opcode+operand) {interp_lines} = {100*interp_lines/n:.1f}% of all code lines;"
          f" basic instruction lines {basic_lines}; interp share of instruction lines (interp+basic) {100*interp_lines/(interp_lines+basic_lines):.1f}%")
    print(f"   words: {dict(words)} total {tw}; interp = {100*words['interp']/tw:.1f}% of all words, "
          f"{100*words['interp']/(words['interp']+words['basic']):.1f}% of instruction words; interpretive opcodes {iops}"
          f" on {sum(1 for r in R if r['mode']=='interp')} opcode lines")

def item9():
    R = parse.parse("Luminary099")
    f = "BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc"
    idx = [i for i, r in enumerate(R) if r["file"] == f]
    start = next(i for i in idx if R[i]["label"] == "COMFAIL")
    print("== item 9 COMFAIL")
    out = []
    for i in range(start, idx[-1] + 1):
        r = R[i]
        if r["label"] and r["label"] != "COMFAIL" and r["label"] == "INVFLAG": break
        out.append(r)
    seg = []
    for r in out:
        seg.append(r)
        print(f"   {r['line']:5d} {r['mode']:7s} {r['norm']}")
    def count(rows):
        ins = sum(1 for r in rows if r["mode"] == "basic")
        dw = sum(1 for r in rows if r["mode"] == "pseudo" and r["words"] > 0)
        return ins, dw
    # end A: first unconditional exit (TCF ENDOFJOB) before COMFAIL1
    a = []
    for r in out:
        if r["label"] == "COMFAIL1": break
        a.append(r)
    print("   end A (COMFAIL label to TCF ENDOFJOB before COMFAIL1): instructions, data words =", count(a), "lines", len(a))
    print("   end B (COMFAIL .. COMFAIL4/2 family, to TCF ENDOFJOB before INVFLAG): instructions, data words =", count(out), "lines", len(out))

def item11(prog="Luminary099"):
    R = parse.parse(prog)
    fam = collections.Counter(); sites = []
    for r in R:
        if r["mode"] == "basic" and r["toks"][0] in ("TC", "TCF", "TCR") and len(r["toks"]) > 1:
            t = r["toks"][1]
            if "PHS" in t or "PHAS" in t or t in ("NEWPHASE", "FASTCHNG"):
                fam[(r["toks"][0], t)] += 1; sites.append((r["file"], r["line"], r["toks"][0], t))
    print(f"== item 11 {prog}:", dict(fam), "total", sum(fam.values()))
    defs = [ (r["file"], r["label"]) for r in R if r["label"] and ("PHS" in r["label"] or "PHAS" in r["label"])]
    print("   labels containing PHS/PHAS:", defs)

if __name__ == "__main__":
    item6()
    item7("Luminary099"); item7("Comanche055")
    item9()
    item11()

def item11_direct(prog="Luminary099"):
    import re
    R = parse.parse(prog); c = collections.Counter()
    for r in R:
        t = r["toks"]
        if r["mode"] == "basic" and len(t) > 1 and t[0] in ("TS", "DXCH", "XCH", "LXCH", "QXCH", "DAS", "ADS", "INCR") and re.fullmatch(r"-?PHASE[1-6]", t[1]):
            c[(t[0], t[1])] += 1
    print(f"   direct stores into phase registers (not calls; for context): {sum(c.values())} {dict(c)}")
item11_direct()
