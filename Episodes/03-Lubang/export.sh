#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 captions.py
ffmpeg -nostdin -v error -y -framerate 24 -start_number 1 -i "${OUT:-frames}/%04d.png" -i Mix.wav -filter_complex_threads 2 -filter_complex "[0:v]scale=out_color_matrix=bt709,format=yuv420p,eq=gamma=.97:saturation=.91,split[raw][copy];[copy]scale=720:1280:flags=lanczos,ass=Lubang.ass,split[master][sm];[sm]scale=360:640[small]" \
-map '[master]' -map 1:a -c:v libx264 -threads 3 -crf 16 -preset veryfast -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart Lubang.mp4 \
-map '[raw]' -map 1:a -c:v libx264 -threads 2 -crf 16 -preset veryfast -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart Clean.mp4 \
-map '[small]' -map 1:a -c:v libx264 -threads 2 -crf 23 -preset veryfast -colorspace bt709 -c:a aac -b:a 112k -movflags +faststart Preview.mp4
