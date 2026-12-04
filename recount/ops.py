"""Opcode tables written from the yaYUL / AGC instruction set (not from the repo's tools)."""
BASIC = set("""TC TCR TCF CCS BZF BZMF CA CAF CAE CS AD ADS AUG DIM MASK MSK TS XCH LXCH QXCH DXCH DCA DCS DAS
INDEX NDX EXTEND INHINT RELINT RESUME NOOP OVSK DTCB DTCF DCOM COM DOUBLE DDOUBL SQUARE ZL ZQ XLQ XXALQ
-CCS RXOR ROR WOR RAND WAND READ WRITE MP DV SU MSU INCR EDRUPT RETURN TCAA BBCON* XLQ""".split())
# interpretive: (opcode, kind) kind: 0 = no operand, 1 = optional operand (push-down if omitted),
# 'T1' = one required transfer operand, 'F' = flag only, 'FT' = flag + transfer target,
# 'R' = required non-transfer operand, 'S' = store (inline operand)
INTERP = {}
for o in "EXIT RVQ PUSH SQRT SIN COS ASIN ACOS ARCSIN ARCCOS DSQ VSQ UNIT ABVAL VCOMP DCOMP ABS SIGN ROUND VDEF STADR SINE COSINE".split():
    INTERP[o] = "0"
for n in range(1, 5):
    for o in ("SL%d" % n, "SR%d" % n, "SL%dR" % n, "SR%dR" % n): INTERP[o] = "0"
for n in range(1, 9):
    INTERP["VSL%d" % n] = "0"; INTERP["VSR%d" % n] = "0"
for o in """DLOAD SLOAD VLOAD TLOAD PDDL PDVL DAD DSU BDSU DMP DMPR DDV BDDV VAD VSU BVSU VXSC V/SC VXV DOT MXV VXM
TAD SL SR SLR SRR VSL VSR SETPD SIGN""".split():
    INTERP[o] = "1"
for o in "CALL GOTO CALRB RTB BZE BPL BMN BOV BOVB BHIZ".split(): INTERP[o] = "T1"
for o in "SET CLEAR CLR INVERT".split(): INTERP[o] = "F"
for o in "BON BOFF BOF BONCLR BOFCLR BONSET BOFSET SETGO CLRGO INVGO".split(): INTERP[o] = "FT"
for o in "ITA SSP CGOTO CCALL NORM".split(): INTERP[o] = "R"
INTERP["SSP"] = "R2"; INTERP["CGOTO"] = "CG"; INTERP["CCALL"] = "CG"
INTERP["STORE"] = "S"
INTERP["STQ"] = "R"
INTERP["VPROJ"] = "1"
for o in "BOFINV BONINV".split(): INTERP[o] = "FT"
INTERP["STODL"] = "S1"; INTERP["STOVL"] = "S1"; INTERP["STCALL"] = "ST"
# index-register ops (suffix ,1 or ,2): AXT AXC LXA LXC SXA XCHX INCR XSU XAD TIX
INDEXOPS = {"AXT": "R", "AXC": "R", "LXA": "R", "LXC": "R", "SXA": "R", "XCHX": "R", "INCR": "R", "XSU": "R", "XAD": "R", "TIX": "T1"}
PSEUDO = set("""DEC 2DEC OCT 2OCT OCTAL DEC* 2DEC* CADR 2CADR FCADR 2FCADR GENADR -GENADR ADRES ECADR REMADR BBCON 2BCADR
DNPTR 1DNADR 2DNADR 3DNADR 4DNADR 5DNADR 6DNADR -1DNADR -2DNADR -3DNADR -4DNADR -5DNADR -6DNADR DNCHAN -DNCHAN -2CADR -CADR
VN MM NV EQUALS = ERASE SETLOC LOC BANK BLOCK COUNT COUNT* EBANK= SBANK= BNKSUM MEMORY SUBRO P CHECK= =MINUS =ECADR
""".split())

def interp_kind(tok):
    if tok.endswith("*") and tok.rstrip("*") in ("SL", "SR", "SLR", "SRR", "VSL", "VSR"): return "R"
    t = tok.rstrip("*")
    if t in INTERP: return INTERP[t]
    if "," in t:
        b, s = t.split(",", 1)
        if b in INDEXOPS and s in ("1", "2"): return INDEXOPS[b]
    return None

def classify(tok):
    if tok in BASIC: return "basic"
    if tok in PSEUDO: return "pseudo"
    if interp_kind(tok) is not None: return "interp"
    return None
