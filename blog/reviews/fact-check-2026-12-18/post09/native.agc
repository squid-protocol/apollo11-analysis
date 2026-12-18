# Hand-written native versions of three interpretive sequences (scratch, not flight code).
Q		EQUALS	2
		SETLOC	100
MPAC		ERASE	+6
ADDRWD		ERASE
TEMPD		ERASE	+1
X		ERASE	+1
DELV		ERASE	+5
GACC		ERASE	+5
R		ERASE	+5
WM		ERASE	+5
V		ERASE	+5
ANGTERM		ERASE	+5
X1		ERASE
X2		ERASE
		SETLOC	4000
# 1. KEPLOOP  DLOAD DSQ / X   (interpretive: 2 words)
SEQ1		EXTEND
		DCA	X
		DXCH	MPAC
		CAF	ADRMPAC
		TS	ADDRWD
		TC	DMPSUB		# shared DP multiply (DMPSUB-style), squares MPAC
SEQ1END		NOOP
# 2. VLOAD VAD / DELV / GACC / STORE GACC   (interpretive: 4 words)
SEQ2		EXTEND
		DCA	DELV
		DAS	GACC
		EXTEND
		DCA	DELV +2
		DAS	GACC +2
		EXTEND
		DCA	DELV +4
		DAS	GACC +4
SEQ2END		NOOP
# 3. VLOAD VXV / R / WM / VAD VSR2 / V / STORE ANGTERM  (interpretive: 6 words)
#    with a shared native cross-product routine taking two addresses
SEQ3		CAF	ADRR
		TS	X1
		CAF	ADRWM
		TS	X2
		TC	VXVSUB		# result vector in MPAC, MPAC+3, MPAC+5 style; here MPAC..MPAC+5
		EXTEND
		DCA	V
		DAS	MPAC
		EXTEND
		DCA	V +2
		DAS	MPAC +2
		EXTEND
		DCA	V +4
		DAS	MPAC +4
		CAF	TWO
		TC	VSRSUB		# shared vector right-shift by C(A)
		EXTEND
		DCA	MPAC
		DXCH	ANGTERM
		EXTEND
		DCA	MPAC +2
		DXCH	ANGTERM +2
		EXTEND
		DCA	MPAC +4
		DXCH	ANGTERM +4
SEQ3END		NOOP
DMPSUB		TC	Q
VXVSUB		TC	Q
VSRSUB		TC	Q
ADRMPAC		ADRES	MPAC
ADRR		ADRES	R
ADRWM		ADRES	WM
TWO		DEC	2
