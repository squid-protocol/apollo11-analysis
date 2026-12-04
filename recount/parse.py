"""Line-level parse of an AGC program: label, mode, opcodes, operands, transfers."""
import re, agclib, ops
CALLERS_CADR = {"BANKCALL", "IBNKCALL", "POSTJUMP", "ISWCALL", "SWCALL", "BANKJUMP", "SUPERSW"}
SCHED = {"NOVAC", "FINDVAC", "SPVAC", "WAITLIST", "LONGCALL", "TWIDDLE", "VARDELAY", "FINDVAC2", "NOVAC2", "PRIOCHNG"}
ADDRWORDS = {"CADR", "FCADR", "2CADR", "2FCADR", "ADRES", "GENADR", "2BCADR"}
DATA1 = {"VN", "OCT", "DEC", "ECADR", "ADRES", "GENADR", "CADR", "FCADR", "REMADR"}
NAME = re.compile(r"^[A-Za-z0-9.+\-*/&()'=,_]+$")

def target(operand_tokens):
    """first token is the symbol; ignore pure numbers and offsets"""
    if not operand_tokens: return None
    t = operand_tokens[0]
    if re.fullmatch(r"[+-]?\d+D?", t): return None
    t = t.split(",")[0] if re.search(r",[12]$", t) else t
    return t

def parse(prog):
    recs = []
    for fn, n, raw, s in agclib.code_lines(prog):
        body = raw.split("#")[0]
        toks = body.split()
        lab = None
        if not body[0].isspace():
            lab = toks[0]; toks = toks[1:]
        elif re.match(r"^ +[+-]\d+D?\s", body):
            toks = toks[1:]          # ' +3' relative-location marker in the label field
        elif body[0] == " " and len(toks) > 1 and ops.classify(toks[0]) is None and ops.classify(toks[1]) is not None:
            lab = toks[0]; toks = toks[1:]   # label typed with leading spaces
        r = dict(file=fn, line=n, raw=raw, norm=s, label=lab, toks=toks, mode=None, words=0)
        if not toks:
            r["mode"] = "labelonly"
        else:
            col = len(body.split(toks[0])[0].expandtabs(8))
            k = ops.classify(toks[0])
            if k is None and re.fullmatch(r"\d+", toks[0]) and len(toks) > 1: k = "basic"     # raw numeric instruction word
            if lab is None and col >= 24: k = None      # token sits in the operand field: interpretive operand
            if k == "pseudo" and len(toks) == 1 and toks[0] in ("VN", "MM", "NV"): k = None  # operand named VN
            r["mode"] = k or "operand"
        recs.append(r)
    # words + interpretive operand assignment + transfers
    i = 0
    while i < len(recs):
        r = recs[i]; m = r["mode"]; t = r["toks"]; r["xfer"] = []
        if m == "basic":
            r["words"] = 1
            op = t[0]
            if op in ("TC", "TCR", "TCF", "BZF", "BZMF") and len(t) > 1:
                x = target(t[1:])
                if x:
                    kind = "jump" if op in ("TCF", "BZF", "BZMF") else "call"
                    r["xfer"].append((kind, op, x))
                    if x in CALLERS_CADR or x in SCHED:
                        # next code line holds the CADR / 2CADR / ADRES (skip EBANK= etc)
                        j = i + 1
                        while j < len(recs) and recs[j]["toks"] and recs[j]["toks"][0] in ("EBANK=", "SBANK="): j += 1
                        if j < len(recs) and recs[j]["toks"] and recs[j]["toks"][0] in ADDRWORDS and len(recs[j]["toks"]) > 1:
                            y = target(recs[j]["toks"][1:])
                            if y:
                                kk = "sched" if x in SCHED else ("jump" if x in ("POSTJUMP", "BANKJUMP") else "call")
                                r["xfer"].append((kk, x + "/" + recs[j]["toks"][0], y))
        elif m == "pseudo":
            op = t[0]
            if op in ("2DEC", "2DEC*", "2OCT", "2CADR", "2FCADR", "2BCADR", "-2CADR"): r["words"] = 2
            elif op in ("EQUALS", "=", "ERASE", "SETLOC", "LOC", "BANK", "BLOCK", "COUNT", "COUNT*", "EBANK=", "SBANK=", "BNKSUM", "MEMORY", "SUBRO", "CHECK=", "=MINUS", "=ECADR"): r["words"] = 0
            else: r["words"] = 1
        elif m == "interp":
            r["words"] = 1
            # opcodes on this line
            opl = []
            inline = []
            rest = list(t)
            while rest and ops.interp_kind(rest[0]) is not None and len(opl) < 2:
                o = rest.pop(0); opl.append(o)
                if ops.interp_kind(o)[0] == "S" and rest:
                    inline.append(rest.pop(0))   # store operand on same line
            # gather following operand lines
            j = i + 1; operands = []
            slots = []
            for o in opl:
                k = ops.interp_kind(o)
                req = {"0": 0, "1": 0, "T1": 1, "F": 1, "FT": 2, "R": 1, "R2": 2, "CG": 2, "S": 0, "S1": 0, "ST": 1}[k]
                opt = 1 if k in ("1", "S1") else 0
                slots.append((o, k, req, opt))
            need = sum(s[2] for s in slots)
            while j < len(recs) and (recs[j]["mode"] == "operand" or (recs[j]["label"] is None and
                    recs[j]["mode"] == "pseudo" and recs[j]["toks"][0] in DATA1 and len(operands) < need)):
                if recs[j]["mode"] == "pseudo": operands.append(recs[j]["toks"][1:])
                else: operands.append(recs[j]["toks"])
                recs[j]["owner"] = i; recs[j]["words"] = 1; j += 1
            surplus = len(operands) - need
            pos = 0; r["iops"] = []
            for o, k, req, opt in slots:
                take = req + (1 if opt and surplus > 0 else 0)
                if opt and surplus > 0: surplus -= 1
                got = operands[pos:pos + take]; pos += take
                r["iops"].append((o, got))
                base = o.rstrip("*")
                if k == "T1" and got:
                    x = target(got[0])
                    kind = "jump" if base in ("GOTO", "BZE", "BPL", "BMN", "BOV", "BOVB", "BHIZ") or base.startswith("TIX") else "call"
                    if x: r["xfer"].append((kind, base, x))
                elif k == "FT" and len(got) == 2:
                    x = target(got[1])
                    if x: r["xfer"].append(("jump", base, x))
                elif k == "ST" and got:
                    x = target(got[0])
                    if x: r["xfer"].append(("call", "STCALL", x))
            r["interp_unassigned"] = len(operands) - pos
        elif m == "operand" and r.get("owner") is None:
            r["words"] = 1   # labelled operand / constant table word
        i += 1
    return recs
