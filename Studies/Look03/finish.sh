#!/bin/bash
set -eu
cd "$(dirname "$0")"
ep=../../Episodes/02-Salo/Final
sed -e 's/52E3FF/5B82F0/g' -e 's/512,1375/535,1335/g' -e 's/512,1420/535,1360/g' -e 's/fs132/fs108/g' -e 's/fs95/fs89/g' -e 's/1,9,7/1,9,4/g' "$ep/Timing.ass" > Royal.ass
ffmpeg -hide_banner -loglevel error -y -framerate 24 -i "${OUT:-frames}/%04d.png" -i "$ep/Mix.wav" -vf "scale=out_color_matrix=bt709,format=yuv420p,eq=saturation=.91:gamma=.96,ass=Royal.ass" -c:v libx264 -preset veryfast -threads 4 -crf 16 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart Royal-Salo.mp4
