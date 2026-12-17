#!/bin/bash
set -eu
cd "$(dirname "$0")"
src=${OUT:-frames}
ffmpeg -v error -y -framerate 30 -start_number 169 -i "$src/%04d.png" -framerate 30 -i "$src/%04d.png" -i Sound.wav -filter_complex_threads 2 -filter_complex "[0:v]trim=end_frame=72,setpts=PTS-STARTPTS[a];[1:v]trim=end_frame=168,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,scale=out_color_matrix=bt709,format=yuv420p,eq=saturation=0.93,ass=Wharf.ass[v]" -map '[v]' -map 2:a -r 30 -fps_mode cfr -c:v libx264 -preset veryfast -threads 4 -crf 15 -pix_fmt yuv420p -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart Wharf.mp4
ffmpeg -v error -y -i Wharf.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset veryfast -threads 4 -crf 20 -c:a copy -movflags +faststart Review.mp4
