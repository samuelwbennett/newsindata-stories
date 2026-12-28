#!/bin/bash
# render.sh tall|wide frames : two halves at once, joined without re-encoding, then the sound goes on
cd /home/claude/work/refsfilm; m=$1; n=$2; h=$((n/2)); t0=$(date +%s)
python3 film.py $m run 0 $h c_${m}_0.mp4 & a=$!; python3 film.py $m run $h $n c_${m}_1.mp4 & b=$!; wait $a && wait $b || { echo "$m failed"; exit 1; }
printf "file 'c_${m}_0.mp4'\nfile 'c_${m}_1.mp4'\n" > c_$m.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i c_$m.txt -c copy v_$m.mp4 && ffmpeg -y -loglevel error -i v_$m.mp4 -i m_$m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart f_$m.mp4 && echo "$m done in $(( $(date +%s)-t0 )) s" && ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 f_$m.mp4 && ls -la f_$m.mp4
