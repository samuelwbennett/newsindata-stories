#!/bin/bash
# render.sh tall|wide frames : two halves at once, joined without re-encoding
cd /home/claude/work/xmas/film; m=$1; n=$2; q=$((n/4)); t0=$(date +%s)
(python3 film.py $m run 0 $q c_${m}_0.mp4 && python3 film.py $m run $((2*q)) $((3*q)) c_${m}_2.mp4) & 
(python3 film.py $m run $q $((2*q)) c_${m}_1.mp4 && python3 film.py $m run $((3*q)) $n c_${m}_3.mp4) & wait
for i in 0 1 2 3; do echo "file 'c_${m}_$i.mp4'"; done > c_$m.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i c_$m.txt -c copy -movflags +faststart v_$m.mp4 && echo "$m done in $(( $(date +%s)-t0 )) s" && ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 v_$m.mp4
