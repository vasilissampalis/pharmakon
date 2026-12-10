#!/bin/bash
# v65_mkpk.sh BATCH CHECKER WRITERS(comma): a checker's packets built in a copy of the repository with each writer's
# patch applied there only (patches go into main for good only just before the checker's verdicts are applied).
set -e
B=$1; C=$2; W=$3
rm -rf /home/claude/pk-packets && mkdir -p /home/claude/pk-packets
(cd /home/claude/pharmakon && tar cf - --exclude=./.git --exclude=./node_modules --exclude=./site/dist --exclude=./site/public .) | (cd /home/claude/pk-packets && tar xf -)
cd /home/claude/pk-packets
for w in ${W//,/ }; do f=data/claims/_incoming/patch_v65_w$w.json; if [ -f $f ]; then python3 -I scripts/claim_patch.py $f | tail -2; fi; done
python3 -I scripts/editor/v65_packets.py $B $C --writers $W --text /home/claude/v65-scratch/$B/text | tail -3
cp data/verification/v65/$B/c${C}_tasks.json /home/claude/pharmakon/data/verification/v65/$B/
