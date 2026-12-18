#!/bin/bash
S=/home/joe/.claude/jobs/9af2fc96/tmp/post06
p=19810
for c in V16N68E V05N68E V06N36E V01N36E V06N06E V03N04E V24N68E V21N68E V21N68E+00001E V21N36E+00001E V25N36E+00001E+00002E+00300E V05N09E V22N61E V15N04E; do
  p=$((p+1))
  (cd $S/Luminary099 && timeout 40 ../yaAGC/yaAGC --nodebug --port=$p --quiet MAIN.agc.bin >/dev/null 2>&1 &)
  sleep 1
  timeout 35 python3 -I $S/dsky.py $p 12 $c | grep -v boot
done
