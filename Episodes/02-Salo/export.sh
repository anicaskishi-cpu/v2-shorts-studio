#!/bin/bash
set -eu
src=${OUT:-frames}
python3 captions.py
ffmpeg -y -loglevel error -framerate 24 -i "$src/%04d.png" -i Music-FX.wav -filter_complex "[0:v]scale=out_color_matrix=bt709,format=yuv420p,split=2[clean][base];[base]ass=Timing.ass,split=2[sub][pr];[pr]scale=540:960[small]" \
-map '[clean]' -map 1:a -c:v libx264 -threads 3 -crf 17 -preset veryfast -colorspace bt709 -c:a aac -b:a 192k -movflags faststart Salo-Clean.mp4 \
-map '[sub]' -map 1:a -c:v libx264 -threads 3 -crf 18 -preset veryfast -colorspace bt709 -c:a aac -b:a 192k -movflags faststart Salo.mp4 \
-map '[small]' -map 1:a -c:v libx264 -threads 2 -crf 22 -preset veryfast -colorspace bt709 -c:a aac -b:a 128k -movflags faststart Preview.mp4
