"""Apollo 11 AGC easter eggs: curated list -> eggs.json with a verified source excerpt per egg.
Source: Virtual AGC (virtualagc/virtualagc, commit b2608ca); file names and line numbers are that repository's (owner decision, 2026-12-03).
Each entry: (category, title, program, file, line, must-contain text, blurb, also-in) ; the script asserts the text is on that line."""
import json, sys
from pathlib import Path
SRC = Path(sys.argv[1]); OUT = sys.argv[2]   # a Virtual AGC checkout (series source: virtualagc/virtualagc b2608ca)
L, C = 'Luminary099', 'Comanche055'
F, J, N, W = 'Famous lines', 'Jokes and asides', 'Funny names', 'The weight of it'   # original kinds (kept so the list below reads as it was built)
# Voices (owner, 2026-12-03): the viewer is the "People in the Code" post, about the programmers' personality,
# so eggs are shown by voice. Egg numbers come from list position and links use #egg-N: never reorder, only append.
JOKE, GRAND, THINK, SNARK = 'Childish jokes', 'Grand quotes', 'Thinking out loud', 'Snark'
VOICES = (JOKE, GRAND, THINK, SNARK)
E = [
 (F, 'Burn, baby, burn', L, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 103, 'BURN, BABY, BURN',
  "The program's own table of contents lists the lunar module's master ignition routine, the code that lights the engines, as 'BURN, BABY, BURN'. The phrase began as Los Angeles DJ Magnificent Montague's on-air catchphrase and became the slogan of the 1965 Watts riots.", None),
 (F, 'Noli se tangere', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 81, 'NOLI SE TANGERE',
  "A twist on the Latin 'noli me tangere' ('do not touch me', John 20:17), left in the ignition routine's header as a warning to anyone tempted to edit it.", None),
 (F, '1202: the alarm heard on the way down', L, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 976, '01202',
  "During the Apollo 11 landing the computer flashed 1202 and 1201 alarms. This is the table entry: the Executive ran out of core sets. The software shed low-priority work and kept flying the landing, the priority scheduling Margaret Hamilton's team designed.", None),
 (F, '1201: its sibling', L, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 975, '01201',
  "The other alarm from the landing: no vector-accumulator areas left. Comanche's copy of this table names the routine that answers both alarms: BAILOUT (egg below).", (C, 'ASSEMBLY_AND_OPERATION_INFORMATION.agc', 964)),
 (F, 'Off to see the wizard', L, 'THE_LUNAR_LANDING.agc', 260, 'OFF TO SEE THE WIZARD',
  "The landing program's jump to BURNBABY, the master ignition routine, annotated with The Wizard of Oz.", None),
 (F, 'Temporary, I hope hope hope', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 188, 'TEMPORARY, I HOPE HOPE HOPE',
  "A stop-the-rates call in the landing guidance marked as a stopgap, twice. It flew to the Moon on Apollo 11 anyway.", None),
 (F, 'Pinball game buttons and lights', L, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 46, 'PINBALL GAME BUTTONS AND LIGHTS',
  "The code for the astronauts' keyboard and display (the DSKY) is officially called the pinball game. Its alarms send you to a routine called POODOO.", (C, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 57)),
 (J, 'Hello there.', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 911, 'HELLO THERE.',
  "P40AUTO, which checks before a burn that the computer is in automatic control, greets whoever calls it. It says goodbye 21 lines later.", None),
 (J, 'Goodbye. Come again soon.', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 932, 'GOODBYE.  COME AGAIN SOON.',
  "Twenty-one lines after 'HELLO THERE', the same routine sees its caller out like a shopkeeper.", None),
 (J, 'Now look where you ended up', L, 'THE_LUNAR_LANDING.agc', 323, 'NOW LOOK WHERE YOU ENDED UP',
  "Comments addressed straight to the astronaut. This one sits on the display of the landing site: noun 43, position.", None),
 (J, 'Please crank the silly thing around', L, 'THE_LUNAR_LANDING.agc', 251, 'PLEASE CRANK THE',
  "The landing code asks the crew to swing the landing radar antenna into position. If the astronaut presses PROCEED to say it is done, the code checks: 'SEE IF HE'S LYING'.", None),
 (J, 'Trashy little subroutines', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1385, 'TRASHY LITTLE SUBROUTINES',
  "The official section header for the landing guidance's helper routines.", None),
 (J, 'Consult the POOH people', L, 'FRESH_START_AND_RESTART.agc', 362, 'POOH PEOPLE',
  "P00 is the idle program, read aloud as 'pooh'. Restart code that drops back to it comes with a warning to check with its keepers first.", (C, 'FRESH_START_AND_RESTART.agc', 483)),
 (J, 'Cannot be called using BANKCALL. Sorry.', L, 'POWERED_FLIGHT_SUBROUTINES.agc', 70, 'SORRY.',
  "An apology to other programmers, in both spacecraft: this routine cannot be called the usual way, because it overwrites memory the call needs.", (C, 'POWERED_FLIGHT_SUBROUTINES.agc', 70)),
 (J, 'The famous magic numbers of Schmidt', C, 'IMU_CALIBRATION_AND_ALIGNMENT.agc', 845, 'MAGIC NUMBERS OF SCHMIDT',
  "Inertial platform calibration constants. Schmidt is probably the George Schmidt who signed the same file, phone extension included: 'GEORGE SCHMIDT IL 7-146 EXT. 126'.", None),
 (J, 'Hugh Blair-Smith warns us', L, 'DOWN-TELEMETRY_PROGRAM.agc', 162, 'HUGH BLAIR-SMITH WARNS US',
  "A colleague named in a warning about garbage bits in a bank register. Blair-Smith wrote the AGC's assembler; another Luminary routine is credited 'courtesy Hugh Blair-Smith'.", (C, 'DOWN-TELEMETRY_PROGRAM.agc', 165)),
 (J, 'See that no one has caged the IMU', L, 'IMU_MODE_SWITCHING_ROUTINES.agc', 348, 'NO ONE HAS CAGED THE IMU',
  "Caging locks the inertial platform's gimbals. The code checks that no crew member has done it behind its back.", (C, 'IMU_MODE_SWITCHING_ROUTINES.agc', 350)),
 (J, 'Keep honest for SQRT', C, 'P61-P67.agc', 1100, 'KEEP HONEST FOR SQRT',
  "Squaring and negating a value on its way into a square root, phrased as a matter of honesty.", None),
 (N, 'BURNBABY', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 168, 'BURNBABY',
  "BURNBABY is a routine in the ignition file, 'BURN, BABY, BURN'. Engine-burn restarts come back here.", None),
 (N, 'BAILOUT and POODOO', L, 'ALARM_AND_ABORT.agc', 138, 'BAILOUT',
  "BAILOUT restarts the software instead of crashing. In the command module's program the 1201 and 1202 alarms come here. In the lunar module's they go to its twin, BAILOUT1, lower in the same file. POODOO, 17 lines down, is the harder abort.", (C, 'ALARM_AND_ABORT.agc', 147)),
 (N, 'WHIMPER', L, 'ALARM_AND_ABORT.agc', 149, 'WHIMPER',
  "Part of the abort path. Almost certainly T.S. Eliot: 'This is the way the world ends / Not with a bang but a whimper.'", (C, 'ALARM_AND_ABORT.agc', None)),
 (N, 'CURTAINS', L, 'ALARM_AND_ABORT.agc', 187, 'CURTAINS',
  "As in 'it's curtains'. The routine is milder than its name. It raises alarm 217 and goes back to the code that called it ('RETURN TO USER').", (C, 'ALARM_AND_ABORT.agc', None)),
 (N, 'ENEMA', L, 'FRESH_START_AND_RESTART.agc', 290, 'ENEMA',
  "Forces a software restart. Its sibling GOPROG2 shares the POOH-people warning.", (C, 'FRESH_START_AND_RESTART.agc', None)),
 (N, 'GOTOPOOH', L, 'FRESH_START_AND_RESTART.agc', 651, 'GOTOPOOH',
  "Go to P00, the idle program. The family also has CHKPOOH and VNPOOH.", (C, 'FRESH_START_AND_RESTART.agc', 717)),
 (N, 'KLEENEX', L, 'DISPLAY_INTERFACE_ROUTINES.agc', 523, 'KLEENEX',
  "Cleans out all the mark displays. Named for the tissue.", (C, 'DISPLAY_INTERFACE_ROUTINES.agc', 571)),
 (N, 'SLEEPIE', L, 'IMU_PERFORMANCE_TESTS_4.agc', 317, 'SLEEPIE',
  "A label in the inertial platform tests, in both spacecraft.", (C, 'IMU_CALIBRATION_AND_ALIGNMENT.agc', 557)),
 (N, 'TWIDDLE', L, 'WAITLIST.agc', 133, 'TWIDDLE',
  "A second way into WAITLIST, the timed-task scheduler. It saves one word of memory per call.", (C, 'WAITLIST.agc', 134)),
 (N, 'PURRS4', L, 'DISPLAY_INTERFACE_ROUTINES.agc', 903, 'PURRS4',
  "Stores the desired option code for a display. The routines that call it are GOPERF4 and GOPERF4R, which may explain the purr.", (C, 'DISPLAY_INTERFACE_ROUTINES.agc', 944)),
 (N, 'OCCULT', L, 'P51-P53.agc', 577, 'OCCULT',
  "Checks whether the Earth, Sun or Moon blocks (occults) a navigation star. The name is the astronomer's word for that.", (C, 'P51-P53.agc', 881)),
 (N, 'PITFALL', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1140, 'PITFALL',
  "The landing routine that catches the commander's clicks when he moves the landing point. Its section header reads 'REDESIGNATOR TRAP', and a pitfall is a trap.", None),
 (N, 'STEER? and LEGAL?', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 809, 'STEER?',
  "Labels that end in a question mark. STEER? asks whether to send steering commands; LEGAL? (in P70-P71) asks whether a program change is allowed.", None),
 (N, 'BACKHAND', L, 'Q,R-AXES_RCS_AUTOPILOT.agc', 395, 'BACKHAND',
  "A return address in the lunar module's jet autopilot, kept under the name HANDADR.", None),
 (N, 'HACK', C, 'TVCSTROKETEST.agc', 207, 'HACK',
  "The command module's engine-gimbal stroke test reads like a golf joke. Its names include STROKER, CADDY, CARD and BUNKER, and it is entered at HACK.", None),
 (N, 'MOONTHIS (and AVETOMID)', L, 'INTEGRATION_INITIALIZATION.agc', 882, 'MOONTHIS',
  "MOONTHIS is a flag that means the spacecraft is in the Moon's sphere of influence. AVETOMID, the routine that hands over from a burn to coasting, branches on it (BON MOONTHIS).", None),
 (N, 'MOONGON', L, 'R30.agc', 305, 'MOONGON',
  "In the orbit display, R30, the code branches here for the Moon. Its twin for the Earth is EARTHGON.", (C, 'R30.agc', 314)),
 # The weight of it: launch to splashdown, in mission order
 (W, 'Flying the Saturn by hand', C, 'P11.agc', 796, 'SATURN TAKEOVER',
  "While the command module still rides on the rocket, the astronaut's hand controller can send steering commands to the Saturn itself.", None),
 (W, 'Below 25,000 feet', L, 'SERVICER.agc', 664, 'LESS THAN 25,000 FT',
  "In the lunar module's descent, below this altitude the landing radar starts measuring the real distance to the surface of the Moon.", None),
 (W, 'The philosophy of Guildenstern', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 140, 'PHILOSOPHY OF GUILDENSTERN',
  "A routine (named after a Hamlet character) that watches the commander's throttle and attitude switches during the descent and changes the landing program to match.", None),
 (W, 'Computer or human lands it', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 216, 'CONTINUE WITH AUTOMATIC LANDING',
  "Has the commander clicked his rate-of-descent switch? No: the computer keeps landing. Yes: it hands the descent to him (P66). Armstrong flew the end of Apollo 11's landing in this mode, steering past a field of boulders.", None),
 (W, 'Is an abort commanded?', L, 'P70-P71.agc', 102, 'IS AN ABORT COMMANDED?',
  "Throughout the descent the computer keeps checking whether the crew has hit ABORT; a few lines up it checks ABORT STAGE, which drops the descent stage and fires the ascent engine.", None),
 (W, 'Abort: make sure an engine is burning', L, 'P70-P71.agc', 162, 'INSURE THAT THE ENGINE IS ON',
  "Inside the landing-abort programs (P70 on the descent engine, P71 on the ascent engine), the first job is to make sure an engine is firing.", None),
 (W, 'P68: landing confirmation', L, 'THE_LUNAR_LANDING.agc', 283, 'P68: LANDING CONFIRMATION',
  "A whole program for one event: the spacecraft is standing on another world. It goes on to set the on-the-surface flag.", None),
 (W, 'Time is not critical', L, 'THE_LUNAR_LANDING.agc', 302, 'TIME IS NOT CRITICAL',
  "Everything before touchdown ran against the clock. In the landing confirmation, for the first time, the code notes that time no longer matters.", None),
 (W, 'Remember where we landed', L, 'THE_LUNAR_LANDING.agc', 314, 'COMPUTE RLS AND STORE IT AWAY',
  "RLS is the landing site's position. Right after touchdown the computer works out where on the Moon they actually are, and keeps it for the trip home.", None),
 (W, 'Are we on the surface?', L, 'SERVICER.agc', 208, 'ARE WE ON THE SURFACE?',
  "A single flag test, and the question it asks is whether the spacecraft is standing on the Moon.", None),
 (W, 'The weight leaving the Moon', L, 'CONTROLLED_CONSTANTS.agc', 74, 'LIFTOFF MASS OF',
  "The ascent guidance is built on one number: the ascent stage weighs 4,869.9 kg as it lifts off the Moon (next line), a figure the comment sources to a document dated 7/11/68.", None),
 (W, 'If the ascent engine fails', L, 'ASCENT_GUIDANCE.agc', 371, 'ENGINE FAILURE IS',
  "The guidance that lifts the crew off the Moon has a branch for the engine failing. The ascent engine was the only way home from the surface.", None),
 (W, 'P37: return to Earth', C, 'P37,P70.agc', 50, 'RETURN TO EARTH',
  "The command module's program for computing the burn that brings the crew home from wherever they are.", None),
 (W, 'Entry at 18,000 feet per second', C, 'P61-P67.agc', 362, '18000 FPS',
  "During re-entry the computer chooses its guidance phase at speeds in the tens of thousands of feet per second; the same block uses 27,000.", None),
 (W, 'Distance to splashdown', C, 'P61-P67.agc', 63, 'RANGE ANGLE TO SPLASH',
  "Entry guidance tracks the angle still to go to the splash point in the ocean.", None),
 (W, 'The computer lets go', C, 'P61-P67.agc', 461, '1000 FT/SEC',
  "Near the end of entry, at 1,000 feet per second, the guidance stops steering; the rest of the way down belongs to the parachutes.", None),
 # 52 onward (2026-12-03): added for the voices, each read in place in the source.
 (GRAND, 'Shakespeare on nouns and verbs', L, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 226, 'COURTESY OF THE AUTHORS',
  "The code that ran the crew's keyboard and display opens with Shakespeare: Jack Cade's charge that Lord Say keeps men about him who 'usually talk of a noun and a verb' (Henry VI, Part 2). The crew talked to this computer in verbs and nouns. The programmers cited Act 2, Scene 4; the speech is in Act 4, Scene 7.", (C, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 201)),
 (GRAND, 'Wisheth the astronaut', L, 'LANDING_ANALOG_DISPLAYS.agc', 152, 'WISHETH THE ASTRONAUT',
  "A plain switch test in the landing displays, phrased in mock-archaic English: 'WISHETH THE ASTRONAUT THE ANALOG DISPLAYS?'", None),
 (THINK, 'Last but not least (perhaps not)', L, 'RESTARTS_ROUTINE.agc', 209, 'LAST BUT NOT LEAST',
  "A comment that changes its mind halfway through: the bits should be one, 'AND LAST BUT NOT LEAST (PERHAPS NOT IN IMPORTANCE ANYWAY. BIT 4'. The parenthesis is never closed.", (C, 'RESTARTS_ROUTINE.agc', 219)),
 (THINK, 'Hopefully it did not clobber them', L, 'THE_LUNAR_LANDING.agc', 183, 'HOPEFULLY',
  "Landing code that stores a value and hopes, in writing, that the guidance routine it just called ('?GUIDSUB', question mark included) did not overwrite two others: 'HOPEFULLY ?GUIDSUB DID NOT / CLOBBER RATT1 AND VATT1'.", None),
 (THINK, 'Probably would be good enough', L, 'DAPIDLER_PROGRAM.agc', 124, 'PROBABLY WOULD BE',
  "The autopilot stops the engine-gimbal drives, then admits in a parenthesis that a smaller step 'PROBABLY WOULD BE GOOD ENOUGH'.", None),
 (THINK, 'Better than a no-op, perhaps', L, 'SERVICER.agc', 906, 'BETTER THAN A NOOP, PERHAPS',
  "A no-op is an instruction that does nothing. Here one instruction is chosen because it is, perhaps, slightly better than nothing.", None),
 (THINK, 'Just in detent??', L, 'P-AXIS_RCS_AUTOPILOT.agc', 632, 'JUST IN DETENT??',
  "The jet autopilot has just checked whether the commander's hand controller is out of its detent, its center rest. Next it asks whether it has only just come back. The question gets two question marks.", None),
 (THINK, 'Just possible. No hope.', L, 'INTERPRETER.agc', 2177, 'NO HOPE',
  "Three branches of a division routine, annotated like a doctor's notes: 'NOT NEAR-ONE', '+0 IS JUST POSSIBLE', 'NO HOPE'.", (C, 'INTERPRETER.agc', 2182)),
 (THINK, 'These probably can share', L, 'ERASABLE_ASSIGNMENTS.agc', 1071, 'PROBABLY CAN SHARE',
  "Working memory was 2,048 words, so variables took turns in the same words. This plan for who could share is written as a hunch. The command module's program has its own: 'THESE PROBABLY CAN SHARE INTEGRATION VARIABLES'.", (C, 'ERASABLE_ASSIGNMENTS.agc', 2349)),
 (THINK, 'With care', L, 'ERASABLE_ASSIGNMENTS.agc', 1157, 'WITH CARE',
  "Permission to reuse a piece of memory, with a condition attached in plain words: 'CAN OVERLAY GSAV WITH CARE, USED DURING POWERED DESCENT ONLY.'", None),
 (THINK, 'This was once in E5', L, 'ERASABLE_ASSIGNMENTS.agc', 1973, 'THIS WAS ONCE IN E5',
  "A variable that moved house, and a note left behind so the next person knows where it used to live.", None),
 (THINK, 'Slowly', L, 'RCS_FAILURE_MONITOR.agc', 56, '(SLOWLY)',
  "The thruster-failure monitor's authors describe the one case their code can get wrong, judge it 'QUITE REMOTE, BUT NOT IMPOSSIBLE', and say what would fix it: flip the switch back and forth. Slowly.", None),
 (SNARK, "Let's see you do better", L, 'RESTARTS_ROUTINE.agc', 301, "LET:S SEE YOU DO",
  "Three identical additions in a row, and a dare to the reader: 'THIS MAY LOOK BAD BUT LET:S SEE YOU DO BETTER IN TIME OR NUMBERR [sic] OF LOCATIONS'.", (C, 'RESTARTS_ROUTINE.agc', 310)),
 (SNARK, 'Numero mysterioso', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 676, 'NUMERO MYSTERIOSO',
  "A gain in the landing guidance, labeled in mock Spanish or Italian as the mysterious number.", None),
 (SNARK, 'The operator has somehow allowed', L, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 2321, 'SOMEHOW ALLOWED',
  "The display code documents a case that can only happen if the astronaut has 'SOMEHOW ALLOWED' it.", (C, 'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc', 2346)),
 (JOKE, 'MR.KLEAN', L, 'FRESH_START_AND_RESTART.agc', 189, 'MR.KLEAN',
  "The restart code's clean-up routine, as in the cleaning product. Its relatives are POOKLEAN and V37KLEAN, and it shares the file with ENEMA.", (C, 'FRESH_START_AND_RESTART.agc', 273)),
 (JOKE, "COUNT'EM", L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1184, "COUNT'EM",
  "A label with an apostrophe in it, in the landing guidance. The comment on the jump to it reads 'COUNT 'EM, RESET RUPT, TERMINATE'.", None),
 (JOKE, 'ELVIRA and ZERLINA', L, 'LUNAR_LANDING_GUIDANCE_EQUATIONS.agc', 1171, 'ELVIRA',
  "P64 is the part of the landing where the commander can click the hand controller to move the landing point. Two of its variables are named ELVIRA and ZERLINA, probably after two of the women in Mozart's opera Don Giovanni. One comment asks, 'HAS ZERLINA REACHED ZERO YET?'", None),
 (GRAND, 'Honi soit qui mal y pense', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 75, 'HONI SOIT QUI MAL Y PENSE',
  "The motto of the Order of the Garter, England's oldest order of chivalry: 'shame on him who thinks evil of it'. It sits in the ignition routine's header, just above NOLI SE TANGERE.", None),
 (SNARK, 'Maintained by Adler and Eyles (nota bene)', L, 'BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc', 73, 'NOTA BENE',
  "Two programmers sign their work, and add a warning in Latin, in parentheses. The routine 'WAS CONCEIVED AND EXECUTED, AND (NOTA BENE) IS MAINTAINED BY ADLER AND EYLES.' Peter Adler and Don Eyles wrote the lunar module's ignition code.", None),
]
# Voice of each original egg (by title). Moved eggs are left out of the viewer; their numbers are retired, never reused.
VOICE = {
 'Burn, baby, burn': GRAND, 'Noli se tangere': GRAND, 'Off to see the wizard': GRAND, 'WHIMPER': GRAND,
 'The philosophy of Guildenstern': GRAND,
 'Temporary, I hope hope hope': THINK, 'Hugh Blair-Smith warns us': THINK, 'STEER? and LEGAL?': THINK,
 'Now look where you ended up': SNARK, 'Please crank the silly thing around': SNARK, 'Trashy little subroutines': SNARK,
 'Cannot be called using BANKCALL. Sorry.': SNARK, 'The famous magic numbers of Schmidt': SNARK,
 'See that no one has caged the IMU': SNARK, 'Keep honest for SQRT': SNARK,
}
MOVED = {  # title -> where it went (owner, 2026-12-03: "move the weight eggs")
 'OCCULT': 'dropped 2027-01-01 (owner): the ordinary astronomy word, not a joke',
 '1202: the alarm heard on the way down': 'post 6 Program Alarm', '1201: its sibling': 'post 6 Program Alarm',
 'Computer or human lands it': 'post 6 Program Alarm',
 'Flying the Saturn by hand': 'post 1', 'Below 25,000 feet': 'post 1', 'P68: landing confirmation': 'post 1',
 'Remember where we landed': 'post 1', 'Are we on the surface?': 'post 1', 'P37: return to Earth': 'post 1',
 'Entry at 18,000 feet per second': 'post 1', 'Distance to splashdown': 'post 1', 'The computer lets go': 'post 1',
 'Is an abort commanded?': 'post 8 The Only Way Home', 'Abort: make sure an engine is burning': 'post 8 The Only Way Home',
 'Time is not critical': 'post 8 The Only Way Home', 'The weight leaving the Moon': 'post 8 The Only Way Home',
 'If the ascent engine fails': 'post 8 The Only Way Home',
}
def src(prog, f): return (SRC / prog / f)
eggs = []
for n, (cat, title, prog, f, line, needle, blurb, also) in enumerate(E, 1):
    if title in MOVED:
        continue
    cat = VOICE.get(title, cat if cat in VOICES else JOKE)   # the remaining original kinds are names and jokes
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
        assert needle.split()[0].rstrip('.') in t2[l2 - 1], ('also in', title, l2, t2[l2 - 1])
        al = dict(program=p2, file=f2, line=l2)
    eggs.append(dict(n=n, cat=cat, title=title, program=prog, file=f, line=line, blurb=blurb, also=al,
                     first=lo + 1, code=lines[lo:hi]))
assert set(VOICE) | set(MOVED) <= {e[1] for e in E}, 'a VOICE/MOVED title does not match an egg'
eggs.sort(key=lambda e: (VOICES.index(e['cat']), e['n']))   # browse voice by voice; numbers stay as assigned
json.dump(eggs, open(OUT, 'w'), indent=0)
print(len(eggs), 'eggs;', {c: sum(e['cat'] == c for e in eggs) for c in VOICES}, '; moved out:', len(MOVED))
