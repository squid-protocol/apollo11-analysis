"""AGC scheduler emulator: source excerpts the page cites -> emulator/sources.json (and inlined into emulator/index.html).
Each entry: key -> (program, file, first line, last line, {line: must-contain text}).
The script asserts every quoted text is on its line, so the page never cites a line that says something else.
Usage: python3 -I tools/emulator_data.py <repo dir>   (writes emulator/sources.json and emulator/index.html)"""
import json, sys
from pathlib import Path
SYM = Path(sys.argv[1])
L, C = 'Luminary099', 'Comanche055'
S = {
 # Executive: job slots
 'novac': (L, 'EXECUTIVE.agc', 34, 56, {34: 'TO ENTER A JOB REQUEST REQUIRING NO VAC AREA', 37: 'NOVAC', 50: 'REQUIREING A VAC AREA', 52: 'FINDVAC'}),
 'vac': (L, 'EXECUTIVE.agc', 127, 147, {129: 'LOCATE AN AVAILABLE VAC AREA', 134: 'VAC1USE', 142: 'VAC5USE', 146: 'BAILOUT1', 147: 'NO VAC AREAS'}),
 'cores': (L, 'EXECUTIVE.agc', 155, 164, {155: 'FIND A CORE SET', 157: 'SEVEN SETS OF ELEVEN REGISTERS EACH', 162: 'NO.CORES\tDEC\t7'}),
 'cores8': (L, 'ERASABLE_ASSIGNMENTS.agc', 374, 383, {374: 'DYNAMICALLY ALLOCATED CORE SETS FOR JOBS', 381: 'PRIORITY OF PRESENT JOB', 383: 'EIGHT SETS OF 12 REGISTERS EACH'}),
 'cores7cm': (C, 'EXECUTIVE.agc', 154, 161, {156: 'SEVEN SETS OF ELEVEN REGISTERS EACH', 161: 'NO.CORES\tDEC\t6'}),
 'alarm1202': (L, 'EXECUTIVE.agc', 201, 208, {201: 'NEXTCORE', 207: 'NO CORE SETS AVAILABLE', 208: 'OCT\t1202'}),
 'newprio': (L, 'EXECUTIVE.agc', 189, 199, {192: 'THIS INDEX INSTRUCTION INSURES THAT THE', 193: 'HIGHEST ACTIVE PRIORITY WILL BE COMPARED', 194: 'WITH THE NEW PRIORITY TO SEE IF NEWJOB', 195: 'SHOULD BE SET TO SIGNAL A SWITCH'}),
 'endofjob': (L, 'EXECUTIVE.agc', 369, 374, {369: 'RELEASE THIS CORE SET AND VAC AREA AND SCAN FOR THE JOB OF HIGHEST ACTIVE PRIORITY'}),
 'ejscan': (L, 'EXECUTIVE.agc', 388, 398, {388: 'EJSCAN', 393: 'EXAMINE EACH PRIORITY REGISTER TO FIND', 394: 'THE JOB OF HIGHEST ACTIVE PRIORITY'}),
 'idle': (L, 'EXECUTIVE.agc', 459, 470, {459: 'IDLING AND COMPUTER ACTIVITY (GREEN) LIGHT', 464: 'SET NEWJOB TO -0 FOR IDLING', 467: 'TURN OFF THE ACTIVITY LIGHT'}),
 'chang1': (L, 'EXECUTIVE.agc', 70, 72, {70: 'TO SUSPEND A BASIC JOB SO A HIGHER PRIORITY JOB MAY BE SERVICED', 72: 'CHANG1'}),
 # The yield point
 'yield': (L, 'INTERPRETER.agc', 74, 86, {81: 'SEE IF A JOB OF HIGHER PRIORITY IS', 82: 'PRESENT, AND IF SO, CHANGE JOBS'}),
 'timecrit': (L, 'THE_LUNAR_LANDING.agc', 296, 296, {296: 'TO INTERPRETIVE AS TIME IS NOT CRITICAL'}),
 # Waitlist tasks and the 2-second beat
 'beat': (L, 'SERVICER.agc', 69, 74, {73: 'WAIT TWO SECONDS FOR READACCS', 74: 'VARDELAY'}),
 'readaccs': (L, 'SERVICER.agc', 77, 100, {77: 'READACCS', 82: 'APPROXIMATELY 70 MILLISECONDS', 97: 'PRIO20', 98: 'FINDVAC', 100: 'SET UP SERVICER JOB'}),
 'phaschng': (L, 'SERVICER.agc', 173, 178, {175: 'RESTART REREADAC + SERVICER'}),
 'dap': (L, 'DAPIDLER_PROGRAM.agc', 190, 192, {192: 'RETURN IN 100 MSEC'}),
 't4': (L, 'T4RUPT_PROGRAM.agc', 144, 145, {144: 'MONITORED EVERY 120 MILLISECONDS'}),
 'mondo': (L, 'PINBALL_GAME_BUTTONS_AND_LIGHTS.agc', 2378, 2395, {2380: 'ENTER WAITLIST REQUEST FOR MONREQ', 2384: 'CHRPRIO', 2385: 'ENTER EXEC REQUEST FOR MONDO', 2395: 'FOR 1 SEC MONITOR INTERVALS'}),
 'chrprio': (L, 'PINBALL_GAME_BUTTONS_AND_LIGHTS.agc', 3414, 3414, {3414: 'EXEC PRIORITY OF CHARIN'}),
 # Low-priority orbit job
 'v82': (L, 'R30.agc', 264, 274, {266: 'LESS THAN LAMBERT', 267: 'FINDVAC', 268: 'ONCE PER SEC', 272: 'CCS\tNEWJOB', 273: 'CHANG1'}),
 'v82loop': (L, 'R30.agc', 283, 287, {283: 'THIS EXEC PROGRAM PERPETUATES ITSELF', 285: 'HOLDS OFF CCS NEWJOB BETWEEN RN AND', 286: 'VN FETCH SO RN , VN ARE FROM SAME'}),
 'v82wait': (L, 'R30.agc', 316, 323, {320: '1SEC', 321: 'WAIT ONE SECOND BEFORE REPEATING', 322: 'DELAYJOB'}),
 # Kepler
 'kepcost': (L, 'CONIC_SUBROUTINES.agc', 86, 87, {86: '.061 SECONDS FOR INITIALIZATION', 87: '.083 SECONDS FOR EACH ITERATION'}),
 'kepguess': (L, 'CONIC_SUBROUTINES.agc', 104, 109, {106: '+17 FOR EARTH', 107: '+16 FOR MOON', 109: 'A POOR BUT VALID GUESS'}),
 'reentrant': (C, 'CONIC_SUBROUTINES.agc', 125, 126, {125: 'DESTROY THE ERASABLES', 126: 'GUARANTEES NO INTERRUPTS'}),
 'lambert': (L, 'CONIC_SUBROUTINES.agc', 184, 184, {184: '.205 SECONDS FOR EACH ITERATION'}),
 'k_setup': (L, 'CONIC_SUBROUTINES.agc', 597, 629, {597: 'KEPLERN', 605: 'ITERCTR', 606: '20D', 615: 'C1=R.V/ROOTMU', 623: 'C2=RV.V/MU -1', 629: 'ALPHA=(1-C2)/R1'}),
 'k_xmax': (L, 'CONIC_SUBROUTINES.agc', 631, 645, {631: 'MAXIMUM X DEPENDS ON TYPE OF CONIC', 640: '1REV', 642: '2PISC', 645: 'STOREMAX\tSTORE\tXMAX'}),
 'k_bounds': (L, 'CONIC_SUBROUTINES.agc', 666, 700, {666: 'MODDONE', 672: 'BADX', 678: 'STORBNDS', 694: 'BEE22', 696: 'STODL\tEPSILONT', 700: 'STORE\tDELX'}),
 'k_xi': (L, 'CONIC_SUBROUTINES.agc', 702, 709, {702: 'KEPLOOP', 703: 'X=XKEP', 709: 'XI=ALPHA XSQ'}),
 'k_c': (L, 'CONIC_SUBROUTINES.agc', 867, 879, {867: 'DELTIME', 868: 'POLY', 869: 'DEC\t8'}),
 'k_s': (L, 'CONIC_SUBROUTINES.agc', 880, 895, {882: 'S(XI)', 885: 'POLY'}),
 'k_t': (L, 'CONIC_SUBROUTINES.agc', 897, 925, {902: 'XSQC(XI)', 924: 'STORE\tT', 925: 'RVQ'}),
 'k_cmp': (L, 'CONIC_SUBROUTINES.agc', 710, 718, {713: 'TAU.', 714: 'DELT=DELINDEP', 716: 'EPSILONT', 718: 'KEPCONVG'}),
 'k_sec': (L, 'CONIC_SUBROUTINES.agc', 719, 731, {721: 'TC', 731: 'TRIAL DELX'}),
 'k_bound': (L, 'CONIC_SUBROUTINES.agc', 732, 757, {735: 'MOVE MAX BOUND IN', 753: 'POSDELX', 755: 'MOVE MIN BOUND IN'}),
 'k_next': (L, 'CONIC_SUBROUTINES.agc', 763, 781, {763: 'NEWDELX', 765: 'KEPCONVG', 770: 'BRNCHCTR', 771: 'CHECKCTR', 774: 'ITERATE', 776: 'PDXCHNGE', 780: 'DP9/10'}),
 'k_done': (L, 'CONIC_SUBROUTINES.agc', 809, 864, {809: 'KEPCONVG', 858: 'VCV', 860: 'STODL\tTC', 862: 'XPREV', 864: 'KEPRTN'}),
 # Apollo 11 descent jobs (Eyles, Table 1)
 'makeplay': (L, 'DISPLAY_INTERFACE_ROUTINES.agc', 742, 747, {742: "SAVE USER'S PRIORITY", 746: 'RAISE PRIORITY FOR FAST JOBS AFTER WAKE'}),
 'gyro': (L, 'IMU_COMPENSATION_PACKAGE.agc', 107, 110, {107: 'PRIO GREATER THAN SERVICER', 108: 'SEND OUT GYRO TORQUING COMMANDS', 110: '1/GYRO'}),
 'gyrojob': (L, 'IMU_COMPENSATION_PACKAGE.agc', 271, 276, {273: 'IMUPULSE', 274: 'BANKCALL', 275: 'WAIT FOR PULSES TO GET OUT', 276: 'ENDOFJOB'}),
 'charin': (L, 'KEYRUPT_UPRUPT.agc', 47, 50, {47: 'CHRPRIO', 48: 'NOVAC', 50: 'CHARIN'}),
 'lrh': (L, 'SERVICER.agc', 669, 682, {670: 'IS READLR FLAG SET?', 679: 'LR READ OK.  SET JOB TO DO IT', 680: 'ABOUT 50 MS. PRIOR TO PIPA READ', 682: 'LRHJOB'}),
 'lrhjob': (L, 'SERVICER.agc', 1533, 1536, {1533: 'INITIATE LR ALT MEASUREMENT', 1535: 'LRHJOB TO SLEEP ABOUT 95MS', 1536: 'RADSTALL'}),
 'lrv': (L, 'SERVICER.agc', 1381, 1392, {1381: 'SEE IF VELOCITY < 2000 FT/SEC', 1386: 'SET READVEL AND READ', 1389: 'SET UP JOB TO READ VELOCITY BEAMS', 1392: 'LRVJOB'}),
 'lrvjob': (L, 'SERVICER.agc', 1471, 1483, {1471: 'LRVJOB', 1482: 'PUT LRVJOB TO SLEEP ABOUT 500 MS', 1483: 'RADSTALL'}),
 'higat': (L, 'SERVICER.agc', 695, 710, {695: 'HIGATASK IS ENTERED APPROXIMATELY 6 SECS PRIOR TO HIGATE', 697: 'REPOSITION THE LR', 707: 'PRIO32', 708: 'FINDVAC', 710: 'HIGATJOB'}),
 'higatjob': (L, 'SERVICER.agc', 1621, 1623, {1621: 'HIGATJOB', 1623: 'PUT HIGATJOB TO SLEEP UNTIL JOB IS DONE'}),
 'servexit': (L, 'SERVICER.agc', 441, 444, {441: 'PHASCHNG', 444: 'ENDOFJOB'}),
 # Alarms and restart
 'bailout': (L, 'ALARM_AND_ABORT.agc', 189, 196, {189: 'BAILOUT1', 196: 'CHKFAIL1'}),
 'whimper': (L, 'ALARM_AND_ABORT.agc', 141, 149, {144: 'WHIMPER', 149: 'ENEMA'}),
 'enema': (L, 'FRESH_START_AND_RESTART.agc', 281, 290, {281: 'ENEMA', 290: 'VERIFY PHASE TABLE AGREEMENTS'}),
 'redoctr': (L, 'FRESH_START_AND_RESTART.agc', 203, 206, {203: 'RESTART ANY PROGRAMS WHICH MAY HAVE BEEN RUNNING', 206: 'ADVANCE RESTART COUNTER'}),
 'groups': (L, 'FRESH_START_AND_RESTART.agc', 323, 335, {323: 'SEE IF ANY GROUPS RUNNING', 328: 'GROUP ACTIVE', 329: 'GROUP NOT RUNNING'}),
 'freeall': (L, 'FRESH_START_AND_RESTART.agc', 507, 515, {507: 'MAKE ALL EXECUTIVE REGISTER SETS', 508: 'AVAILABLE', 515: 'PRIORITY +84D'}),
}
GH = 'https://github.com/chrislgarry/Apollo-11/blob/master/{p}/{f}#L{a}-L{b}'
out = {}
for k, (prog, f, a, b, must) in S.items():
    lines = (SYM / f'src_{prog}' / prog / f).read_text(errors='replace').split('\n')
    for n, t in must.items():
        assert a <= n <= b, (k, n)
        assert t in lines[n - 1], f'{k}: {f}:{n} lacks {t!r}: {lines[n - 1]!r}'
    out[k] = {'program': prog, 'file': f, 'first': a, 'hits': sorted(must), 'code': [l.expandtabs(8).rstrip() for l in lines[a - 1:b]],
              'url': GH.format(p=prog, f=f, a=a, b=b)}
(SYM / 'emulator' / 'sources.json').write_text(json.dumps(out, indent=0))
tpl = (SYM / 'emulator' / 'template.html').read_text()
assert tpl.count('__DATA__') == 1
# Two pages from one template: the scheduler emulator (emu) and the Apollo 11 landing replay (land).
# <!--emu-->...<!--/emu--> and <!--land-->...<!--/land--> blocks are kept only in their own page.
import re
for mode, name in (('emu', 'index.html'), ('land', 'landing.html')):
    other = 'land' if mode == 'emu' else 'emu'
    assert tpl.count(f'<!--{other}-->') == tpl.count(f'<!--/{other}-->') > 0
    page = re.sub(rf'<!--{other}-->.*?<!--/{other}-->', '', tpl, flags=re.S)
    page = page.replace(f'<!--{mode}-->', '').replace(f'<!--/{mode}-->', '')
    page = page.replace('__DATA__', json.dumps(out, separators=(',', ':'))).replace('__MODE__', mode)
    (SYM / 'emulator' / name).write_text(page)
print(len(out), 'excerpts verified ->', SYM / 'emulator', '(index.html, landing.html)')
