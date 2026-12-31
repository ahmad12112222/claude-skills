cd /tmp/claude-0/s/438989015424/scratchpad/bld
python3 garden.py out/a 1920 1080 48 wide two mum car 2>&1 | grep -E "^[a-z]+ [0-9.]+$|Error"
python3 room.py out/b 1920 1080 64 room lamp 2>&1 | grep -E "^[a-z]+ [0-9.]+$|Error"
python3 street.py out/c 1920 1080 48 street pole 2>&1 | grep -E "^[a-z]+ [0-9.]+$|Error"
echo STILLS
python3 clip.py plate pl 36 q1 q2 q3 q4 q5 q6 q7 2>&1 | grep -E "^q[0-9] [0-9.]+$|Error"
echo PLATES
for k in 0 1 2 3; do python3 clip.py people cf $k 4 1 1 2>&1 | grep -E "Error|^done" & done; wait
echo PEOPLE
