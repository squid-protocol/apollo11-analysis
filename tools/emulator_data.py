"""AGC scheduler emulator: source excerpts the page cites -> emulator/sources.json (and inlined into emulator/index.html).
Each entry: key -> (program, file, first line, last line, {line: must-contain text}).
File names and line numbers are those of the Virtual AGC transcription at commit b2608ca
(github.com/virtualagc/virtualagc); links point there. The script asserts every quoted text is on its line,
so the page never cites a line that says something else.
Usage: python3 -I tools/emulator_data.py <repo dir> <virtualagc checkout at b2608ca>
   (reads <checkout>/<program>/<file>.agc; writes emulator/sources.json, emulator/index.html, emulator/landing.html)"""
import json, sys
from pathlib import Path
SYM = Path(sys.argv[1])
SRC = Path(sys.argv[2])
L, C = 'Luminary099', 'Comanche055'
S = {
 # Executive: job slots
 'novac': (L, 'EXECUTIVE.agc', 39, 61, {39: 'TO ENTER A JOB REQUEST REQUIRING NO VAC AREA', 42: 'NOVAC', 55: 'REQUIRING A VAC AREA', 57: 'FINDVAC'}),
 'vac': (L, 'EXECUTIVE.agc', 132, 152, {134: 'LOCATE AN AVAILABLE VAC AREA', 139: 'VAC1USE', 147: 'VAC5USE', 151: 'BAILOUT1', 152: 'NO VAC AREAS'}),
 'cores': (L, 'EXECUTIVE.agc', 160, 169, {160: 'FIND A CORE SET', 162: 'SEVEN SETS OF ELEVEN REGISTERS EACH', 167: 'NO.CORES\tDEC\t7'}),
 'cores8': (L, 'ERASABLE_ASSIGNMENTS.agc', 386, 395, {386: 'DYNAMICALLY ALLOCATED CORE SETS FOR JOBS', 393: 'PRIORITY OF PRESENT JOB', 395: 'EIGHT SETS OF 12 REGISTERS EACH'}),
 'cores7cm': (C, 'EXECUTIVE.agc', 161, 168, {163: 'SEVEN SETS OF ELEVEN REGISTERS EACH', 168: 'NO.CORES\tDEC\t6'}),
 'alarm1202': (L, 'EXECUTIVE.agc', 206, 213, {206: 'NEXTCORE', 212: 'NO CORE SETS AVAILABLE', 213: 'OCT\t1202'}),
 'newprio': (L, 'EXECUTIVE.agc', 194, 204, {197: 'THIS INDEX INSTRUCTION INSURES THAT THE', 198: 'HIGHEST ACTIVE PRIORITY WILL BE COMPARED', 199: 'WITH THE NEW PRIORITY TO SEE IF NEWJOB', 200: 'SHOULD BE SET TO SIGNAL A SWITCH'}),
 'endofjob': (L, 'EXECUTIVE.agc', 374, 379, {374: 'RELEASE THIS CORE SET AND VAC AREA AND SCAN FOR THE JOB OF HIGHEST ACTIVE PRIORITY'}),
 'ejscan': (L, 'EXECUTIVE.agc', 393, 403, {393: 'EJSCAN', 398: 'EXAMINE EACH PRIORITY REGISTER TO FIND', 399: 'THE JOB OF HIGHEST ACTIVE PRIORITY'}),
 'idle': (L, 'EXECUTIVE.agc', 464, 475, {464: 'IDLING AND COMPUTER ACTIVITY (GREEN) LIGHT', 469: 'SET NEWJOB TO -0 FOR IDLING', 472: 'TURN OFF THE ACTIVITY LIGHT'}),
 'prioword': (L, 'EXECUTIVE.agc', 154, 158, {156: 'ADDRESS OF THE FIRST WORD OF IT IN THE', 157: 'LOW NINE BITS OF THE PRIORITY WORD', 158: 'ADS\tNEWPRIO'}),
 'swap0': (L, 'EXECUTIVE.agc', 215, 225, {215: 'SWAPS CORE SET 0 WITH THAT WHOSE RELATIVE ADDRESS IS IN NEWJOB', 219: 'CHANJOB'}),
 'ejtie': (L, 'EXECUTIVE.agc', 448, 455, {448: 'EJ1', 452: 'NEW HIGH PRIORITY', 455: 'PROCEED WITH SEARCH'}),
 'chang1': (L, 'EXECUTIVE.agc', 75, 77, {75: 'TO SUSPEND A BASIC JOB SO A HIGHER PRIORITY JOB MAY BE SERVICED', 77: 'CHANG1'}),
 # The yield point
 'yield': (L, 'INTERPRETER.agc', 85, 97, {92: 'SEE IF A JOB OF HIGHER PRIORITY IS', 93: 'PRESENT, AND IF SO, CHANGE JOBS'}),
 'timecrit': (L, 'THE_LUNAR_LANDING.agc', 302, 302, {302: 'TO INTERPRETIVE AS TIME IS NOT CRITICAL'}),
 # Waitlist tasks and the 2-second beat
 'beat': (L, 'SERVICER.agc', 78, 83, {82: 'WAIT TWO SECONDS FOR READACCS', 83: 'VARDELAY'}),
 'readaccs': (L, 'SERVICER.agc', 86, 109, {86: 'READACCS', 91: 'APPROXIMATELY 70 MILLISECONDS', 106: 'PRIO20', 107: 'FINDVAC', 109: 'SET UP SERVICER JOB'}),
 'phaschng': (L, 'SERVICER.agc', 182, 187, {184: 'RESTART REREADAC + SERVICER'}),
 'dap': (L, 'DAPIDLER_PROGRAM.agc', 195, 197, {197: 'RETURN IN 100 MSEC'}),
 't4': (L, 'T4RUPT_PROGRAM.agc', 153, 154, {153: 'MONITORED EVERY 120 MILLISECONDS'}),
 'mondo': (L, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 2392, 2409, {2394: 'ENTER WAITLIST REQUEST FOR MONREQ', 2398: 'CHRPRIO', 2399: 'ENTER EXEC REQUEST FOR MONDO', 2409: 'FOR 1 SEC MONITOR INTERVALS'}),
 'chrprio': (L, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 3428, 3428, {3428: 'EXEC PRIORITY OF CHARIN'}),
 # Low-priority orbit job
 'v82': (L, 'R30.agc', 273, 283, {275: 'LESS THAN LAMBERT', 276: 'FINDVAC', 277: 'ONCE PER SEC', 281: 'CCS\tNEWJOB', 282: 'CHANG1'}),
 'v82loop': (L, 'R30.agc', 292, 296, {292: 'THIS EXEC PROGRAM PERPETUATES ITSELF', 294: 'HOLDS OFF CCS NEWJOB BETWEEN RN AND', 295: 'VN FETCH SO RN, VN ARE FROM SAME'}),
 'v82wait': (L, 'R30.agc', 325, 332, {329: '1SEC', 330: 'WAIT ONE SECOND BEFORE REPEATING', 331: 'DELAYJOB'}),
 # Kepler
 'kepcost': (L, 'CONIC_SUBROUTINES.agc', 95, 96, {95: '.061 SECONDS FOR INITIALIZATION', 96: '.083 SECONDS FOR EACH ITERATION'}),
 'kepguess': (L, 'CONIC_SUBROUTINES.agc', 113, 118, {115: '+17 FOR EARTH', 116: '+16 FOR MOON', 118: 'A POOR BUT VALID GUESS'}),
 'reentrant': (C, 'CONIC_SUBROUTINES.agc', 136, 137, {136: 'DESTROY THE ERASABLES', 137: 'GUARANTEES NO INTERRUPTS'}),
 'lambert': (L, 'CONIC_SUBROUTINES.agc', 193, 193, {193: '.205 SECONDS FOR EACH ITERATION'}),
 'k_setup': (L, 'CONIC_SUBROUTINES.agc', 606, 638, {606: 'KEPLERN', 614: 'ITERCTR', 615: '20D', 624: 'C1=R.V/ROOTMU', 632: 'C2=RV.V/MU -1', 638: 'ALPHA=(1-C2)/R1'}),
 'k_xmax': (L, 'CONIC_SUBROUTINES.agc', 640, 654, {640: 'MAXIMUM X DEPENDS ON TYPE OF CONIC', 649: '1REV', 651: '2PISC', 654: 'STOREMAX\tSTORE\tXMAX'}),
 'k_bounds': (L, 'CONIC_SUBROUTINES.agc', 675, 709, {675: 'MODDONE', 681: 'BADX', 687: 'STORBNDS', 703: 'BEE22', 705: 'STODL\tEPSILONT', 709: 'STORE\tDELX'}),
 'k_xi': (L, 'CONIC_SUBROUTINES.agc', 711, 718, {711: 'KEPLOOP', 712: 'X=XKEP', 718: 'XI=ALPHA XSQ'}),
 'k_c': (L, 'CONIC_SUBROUTINES.agc', 876, 888, {876: 'DELTIME', 877: 'POLY', 878: 'DEC\t8'}),
 'k_s': (L, 'CONIC_SUBROUTINES.agc', 889, 904, {891: 'S(XI)', 894: 'POLY'}),
 'k_t': (L, 'CONIC_SUBROUTINES.agc', 906, 934, {911: 'XSQC(XI)', 933: 'STORE\tT', 934: 'RVQ'}),
 'k_cmp': (L, 'CONIC_SUBROUTINES.agc', 719, 727, {722: 'TAU.', 723: 'DELT=DELINDEP', 725: 'EPSILONT', 727: 'KEPCONVG'}),
 'k_sec': (L, 'CONIC_SUBROUTINES.agc', 728, 740, {730: 'TC', 740: 'TRIAL DELX'}),
 'k_bound': (L, 'CONIC_SUBROUTINES.agc', 741, 766, {744: 'MOVE MAX BOUND IN', 762: 'POSDELX', 764: 'MOVE MIN BOUND IN'}),
 'k_next': (L, 'CONIC_SUBROUTINES.agc', 772, 790, {772: 'NEWDELX', 774: 'KEPCONVG', 779: 'BRNCHCTR', 780: 'CHECKCTR', 783: 'ITERATE', 785: 'PDXCHNGE', 789: 'DP9/10'}),
 'k_done': (L, 'CONIC_SUBROUTINES.agc', 818, 873, {818: 'KEPCONVG', 867: 'VCV', 869: 'STODL\tTC', 871: 'XPREV', 873: 'KEPRTN'}),
 # Apollo 11 descent jobs (Eyles, Table 1)
 'makeplay': (L, 'DISPLAY_INTERFACE_ROUTINES.agc', 749, 754, {749: 'SAVE USERS PRIORITY', 753: 'RAISE PRIORITY FOR FAST JOBS AFTER WAKE', 754: 'PRIOCHNG'}),
 'nvdsp': (L, 'DISPLAY_INTERFACE_ROUTINES.agc', 843, 854, {843: 'CA\tPRIORITY', 847: 'IS THIS A FLASHING R DISPLAY', 850: 'YES, MAKE DSPLAY JOB A VAC', 851: 'NO, MAKE DSPLAY JOB A NOVAC', 852: 'NOVAC', 854: 'MAKEPLAY'}),
 'p63disp': (L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 860, 864, {860: 'V06N63', 862: 'REGODSPR', 864: 'ENDOFJOB'}),
 'gyro': (L, 'IMU_COMPENSATION_PACKAGE.agc', 111, 114, {111: 'PRIO GREATER THAN SERVICER', 112: 'SEND OUT GYRO TORQUING COMMANDS', 114: '1/GYRO'}),
 'gyrojob': (L, 'IMU_COMPENSATION_PACKAGE.agc', 275, 280, {277: 'IMUPULSE', 278: 'BANKCALL', 279: 'WAIT FOR PULSES TO GET OUT', 280: 'ENDOFJOB'}),
 'charin': (L, 'KEYRUPT,_UPRUPT.agc', 51, 54, {51: 'CHRPRIO', 52: 'NOVAC', 54: 'CHARIN'}),
 'lrh': (L, 'SERVICER.agc', 680, 693, {681: 'IS READLR FLAG SET?', 690: 'LR READ OK   SET JOB TO DO IT', 691: 'ABOUT 50 MS PRIOR TO PIPA READ', 693: 'LRHJOB'}),
 'lrhjob': (L, 'SERVICER.agc', 1544, 1547, {1544: 'INITIATE LR ALT MEASUREMENT', 1546: 'LRHJOB TO SLEEP ABOUT 95MS', 1547: 'RADSTALL'}),
 'lrv': (L, 'SERVICER.agc', 1392, 1403, {1392: 'SEE IF VELOCITY < 2000 FT/SEC', 1397: 'SET READVEL AND READ', 1400: 'SET UP JOB TO READ VELOCITY BEAMS', 1403: 'LRVJOB'}),
 'lrvjob': (L, 'SERVICER.agc', 1482, 1494, {1482: 'LRVJOB', 1493: 'PUT LRVJOB TO SLEEP ABOUT 500 MS', 1494: 'RADSTALL'}),
 'higat': (L, 'SERVICER.agc', 706, 721, {706: 'HIGATASK IS ENTERED APPROXIMATELY 6 SECS PRIOR TO HIGATE', 708: 'REPOSITION THE LR', 718: 'PRIO32', 719: 'FINDVAC', 721: 'HIGATJOB'}),
 'higatjob': (L, 'SERVICER.agc', 1632, 1639, {1632: 'HIGATJOB', 1634: 'PUT HIGATJOB TO SLEEP UNTIL JOB IS DONE', 1638: 'REDUCE PRIORITY FOR INTERPRETIVE COMPS', 1639: 'PRIOCHNG'}),
 'servexit': (L, 'SERVICER.agc', 450, 453, {450: 'PHASCHNG', 453: 'ENDOFJOB'}),
 # Alarms and restart
 'bailout': (L, 'ALARM_AND_ABORT.agc', 194, 201, {194: 'BAILOUT1', 201: 'CHKFAIL1'}),
 'whimper': (L, 'ALARM_AND_ABORT.agc', 146, 154, {149: 'WHIMPER', 154: 'ENEMA'}),
 'enema': (L, 'FRESH_START_AND_RESTART.agc', 290, 299, {290: 'ENEMA', 292: 'GOPROG2A', 294: 'GOPROG2A', 299: 'VERIFY PHASE TABLE AGREEMENTS'}),
 'redoctr': (L, 'FRESH_START_AND_RESTART.agc', 212, 215, {212: 'COMES HERE FROM LOCATION 4000, GOJAM', 215: 'ADVANCE RESTART COUNTER'}),
 'groups': (L, 'FRESH_START_AND_RESTART.agc', 332, 344, {332: 'SEE IF ANY GROUPS RUNNING', 337: 'GROUP ACTIVE', 338: 'GROUP NOT RUNNING'}),
 'killmon': (L, 'FRESH_START_AND_RESTART.agc', 555, 560, {559: 'KILL MONITOR'}),
 'freeall': (L, 'FRESH_START_AND_RESTART.agc', 516, 524, {516: 'MAKE ALL EXECUTIVE REGISTER SETS', 517: 'AVAILABLE', 524: 'PRIORITY +84D'}),
}
GH = 'https://github.com/virtualagc/virtualagc/blob/b2608ca/{p}/{f}#L{a}-L{b}'
out = {}
for k, (prog, f, a, b, must) in S.items():
    path = SRC / prog / f
    if not path.is_file():
        sys.exit(f'{k}: no {path} (is the second argument a Virtual AGC checkout?)')
    lines = path.read_text(errors='replace').split('\n')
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
