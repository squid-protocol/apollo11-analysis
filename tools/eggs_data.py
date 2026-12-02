"""Apollo 11 AGC easter eggs: curated list -> eggs.json with a verified source excerpt per egg.
Each entry: (category, title, program, file, line, must-contain text, blurb, also-in) ; the script asserts the text is on that line."""
import json, sys
from pathlib import Path
SYM = Path(sys.argv[1]); OUT = sys.argv[2]
L, C = 'Luminary099', 'Comanche055'
F, J, N = 'Famous lines', 'Jokes and asides', 'Funny names'
E = [
 (F, 'Burn, baby, burn', L, 'BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc', 45, 'BURN, BABY, BURN',
  "The lunar module's master ignition routine, the code that lights the engines, is titled with the slogan of the 1965 Watts riots, which began as Los Angeles DJ Magnificent Montague's on-air catchphrase.", None),
 (F, 'Noli se tangere', L, 'BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc', 72, 'NOLI SE TANGERE',
  "A twist on the Latin 'noli me tangere' ('do not touch me', John 20:17), left in the ignition routine's header as a warning to anyone tempted to edit it.", None),
 (F, '1202: the alarm heard on the way down', L, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 967, '01202',
  "During the Apollo 11 landing the computer flashed 1202 and 1201 alarms. This is the table entry: the Executive ran out of core sets. The software shed low-priority work and kept flying the landing, the priority scheduling Margaret Hamilton's team designed.", None),
 (F, '1201: its sibling', L, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 966, '01201',
  "The other alarm from the landing: no vector-accumulator areas left. Comanche's copy of this table names the routine that answers both alarms: BAILOUT (egg below).", (C, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 930)),
 (F, 'Off to see the wizard', L, 'THE_LUNAR_LANDING.agc', 254, 'OFF TO SEE THE WIZARD',
  "The jump into the landing program's guidance, annotated with The Wizard of Oz.", None),
 (F, 'Temporary, I hope hope hope', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 179, 'TEMPORARY, I HOPE HOPE HOPE',
  "A stop-the-rates call in the landing guidance marked as a stopgap, twice. It flew to the Moon on Apollo 11 anyway.", None),
 (F, 'Pinball game buttons and lights', L, 'PINBALL_GAME_BUTTONS_AND_LIGHTS.agc', 36, 'PINBALL GAME BUTTONS AND LIGHTS',
  "The keyboard and display code the astronauts used (the DSKY) is officially called the pinball game. Its alarms send you to a routine called POODOO.", (C, 'PINBALL_GAME_BUTTONS_AND_LIGHTS.agc', 37)),
 (J, 'Hello there.', L, 'BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc', 904, 'HELLO THERE.',
  "The automatic burn entry, P40AUTO, greets whoever enters it...", None),
 (J, 'Goodbye. Come again soon.', L, 'BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc', 925, 'GOODBYE.  COME AGAIN SOON.',
  "...and 21 lines later sees them out, like a shop door.", None),
 (J, 'Now look where you ended up', L, 'THE_LUNAR_LANDING.agc', 317, 'NOW LOOK WHERE YOU ENDED UP',
  "Comments addressed straight to the astronaut. This one sits on the display of the landing site: noun 43, position.", None),
 (J, 'Please crank the silly thing around', L, 'THE_LUNAR_LANDING.agc', 245, 'PLEASE CRANK THE',
  "The landing code asks the crew to swing the landing radar antenna into position. The comment runs over two lines: 'PLEASE CRANK THE / SILLY THING AROUND'.", None),
 (J, 'Trashy little subroutines', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1375, 'TRASHY LITTLE SUBROUTINES',
  "The official section header for the landing guidance's helper routines.", None),
 (J, 'Consult the POOH people', L, 'FRESH_START_AND_RESTART.agc', 353, 'POOH PEOPLE',
  "P00 is the idle program, read aloud as 'pooh'. Restart code that drops back to it comes with a warning to check with its keepers first.", None),
 (J, 'Called using BANKCALL. Sorry.', L, 'POWERED_FLIGHT_SUBROUTINES.agc', 62, 'SORRY.',
  "An apology for an awkward calling convention, in both spacecraft.", (C, 'POWERED_FLIGHT_SUBROUTINES.agc', 64)),
 (J, 'The famous magic numbers of Schmidt', C, 'IMU_CALIBRATION_AND_ALIGNMENT.agc', 843, 'MAGIC NUMBERS OF SCHMIDT',
  "Inertial platform calibration constants, apparently famous enough around the lab to need no further explanation.", None),
 (J, 'Hugh Blair-Smith warns us', L, 'DOWN_TELEMETRY_PROGRAM.agc', 150, 'HUGH BLAIR-SMITH WARNS US',
  "A colleague named in a warning about garbage bits in a bank register. Blair-Smith wrote the AGC's assembler; another Luminary routine is credited 'courtesy Hugh Blair-Smith'.", (C, 'DOWN-TELEMETRY_PROGRAM.agc', 154)),
 (J, 'See that no one has caged the IMU', L, 'IMU_MODE_SWITCHING_ROUTINES.agc', 337, 'NO ONE HAS CAGED THE IMU',
  "Caging locks the inertial platform's gimbals. The code checks that no crew member has done it behind its back.", (C, 'IMU_MODE_SWITCHING_ROUTINES.agc', 341)),
 (J, 'Keep honest for SQRT', C, 'P61-P67.agc', 1085, 'KEEP HONEST FOR SQRT',
  "Clearing a value's sign before a square root, phrased as a matter of honesty.", None),
 (N, 'BURNBABY', L, 'BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc', 159, 'BURNBABY',
  "The routine itself, not just the file title. Engine-burn restarts come back here.", None),
 (N, 'BAILOUT and POODOO', L, 'ALARM_AND_ABORT.agc', 133, 'BAILOUT',
  "BAILOUT is where the 1201/1202 alarms go: it restarts the software rather than crashing. POODOO, 17 lines down, is the harder abort.", (C, 'ALARM_AND_ABORT.agc', 143)),
 (N, 'WHIMPER', L, 'ALARM_AND_ABORT.agc', 144, 'WHIMPER',
  "Part of the abort path. Almost certainly T.S. Eliot: 'This is the way the world ends / Not with a bang but a whimper.'", (C, 'ALARM_AND_ABORT.agc', None)),
 (N, 'CURTAINS', L, 'ALARM_AND_ABORT.agc', 182, 'CURTAINS',
  "As in 'it's curtains': the end-of-the-line alarm routine.", (C, 'ALARM_AND_ABORT.agc', None)),
 (N, 'ENEMA', L, 'FRESH_START_AND_RESTART.agc', 281, 'ENEMA',
  "Flushes everything out and restarts the program. Its sibling GOPROG2 shares the POOH-people warning.", (C, 'FRESH_START_AND_RESTART.agc', None)),
 (N, 'GOTOPOOH', L, 'FRESH_START_AND_RESTART.agc', 642, 'GOTOPOOH',
  "Go to P00, the idle program. The family also has POOHCHK and VNPOOH.", (C, 'FRESH_START_AND_RESTART.agc', 713)),
 (N, 'KLEENEX', L, 'DISPLAY_INTERFACE_ROUTINES.agc', 516, 'KLEENEX',
  "Cleans out all the mark displays. Named for the tissue.", (C, 'DISPLAY_INTERFACE_ROUTINES.agc', 552)),
 (N, 'SLEEPIE', L, 'IMU_PERFORMANCE_TESTS_4.agc', 313, 'SLEEPIE',
  "A wait loop in the inertial platform tests. Comanche keeps it in one calibration file; Luminary split that file in two.", (C, 'IMU_CALIBRATION_AND_ALIGNMENT.agc', 549)),
 (N, 'TWIDDLE', L, 'WAITLIST.agc', 120, 'TWIDDLE',
  "An entry into WAITLIST, the timed-task scheduler: a quick 'do this in a moment'.", (C, 'WAITLIST.agc', 129)),
 (N, 'PURRS4', L, 'DISPLAY_INTERFACE_ROUTINES.agc', 896, 'PURRS4',
  "Stores the desired option code for a display. Why it purrs is lost to history.", (C, 'DISPLAY_INTERFACE_ROUTINES.agc', 923)),
 (N, 'OCCULT', L, 'P51-P53.agc', 568, 'OCCULT',
  "Not magic: checks whether the Earth, Sun or Moon blocks (occults) a navigation star.", (C, 'P51-P53.agc', 874)),
 (N, 'PITFALL', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1130, 'PITFALL',
  "A routine in the landing guidance, which you would rather not fall into on the way down.", None),
 (N, 'STEER? and LEGAL?', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 799, 'STEER?',
  "Labels that end in a question mark. STEER? asks whether to send steering commands; LEGAL? (in P70-P71) asks whether a program change is allowed.", None),
 (N, 'BACKHAND', L, 'Q_R-AXIS_RCS_AUTOPILOT.agc', 387, 'BACKHAND',
  "In the lunar module's jet autopilot, which fires thrusters back and forth like a tennis rally.", None),
 (N, 'HACK', C, 'TVCSTROKETEST.agc', 201, 'HACK',
  "The command module's engine-gimbal stroke test is entered at HACK, with HACKWLST next door.", None),
 (N, 'MOONTHIS (and AVETOMID)', L, 'INTEGRATION_INITIALIZATION.agc', 872, 'MOONTHIS',
  "Not a function but a flag: 'this vehicle is orbiting the Moon'. AVETOMID, the routine that hands over from a burn to coasting, branches on it (BON MOONTHIS). In Luminary MOONTHIS EQUALS LMOONFLG; in Comanche it is CMOONFLG.", None),
 (N, 'MOONGON', L, 'R30.agc', 296, 'MOONGON',
  "A label in the orbit-parameter display, R30. Moon gone? Moon go? Readers disagree.", (C, 'R30.agc', 307)),
]
def src(prog, f): return (SYM / f'src_{prog}' / prog / f)
eggs = []
for n, (cat, title, prog, f, line, needle, blurb, also) in enumerate(E, 1):
    lines = src(prog, f).read_text(errors='replace').split('\n')
    assert needle in lines[line - 1], (title, line, lines[line - 1])
    lo, hi = max(0, line - 13), min(len(lines), line + 12)
    al = None
    if also:
        p2, f2, l2 = also
        t2 = src(p2, f2).read_text(errors='replace').split('\n')
        if l2 is None:
            word = needle.split()[0].rstrip('.')
            l2 = next((i + 1 for i, t in enumerate(t2) if t.startswith(word)), None) or next(i + 1 for i, t in enumerate(t2) if word in t)
        al = dict(program=p2, file=f2, line=l2)
    eggs.append(dict(n=n, cat=cat, title=title, program=prog, file=f, line=line, blurb=blurb, also=al,
                     first=lo + 1, code=lines[lo:hi]))
json.dump(eggs, open(OUT, 'w'), indent=0)
print(len(eggs), 'eggs;', {c: sum(e['cat'] == c for e in eggs) for c in (F, J, N)})
