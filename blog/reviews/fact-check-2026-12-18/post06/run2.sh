#!/bin/bash
S=/home/joe/.claude/jobs/9af2fc96/tmp/post06
p=19870
for c in "$@"; do
  p=$((p+1))
  (cd $S/Luminary099 && timeout 50 ../yaAGC/yaAGC --nodebug --port=$p --quiet MAIN.agc.bin >/dev/null 2>&1 &)
  sleep 4
  timeout 40 python3 -I $S/dsky.py $p 12 $c | grep -v boot
done
