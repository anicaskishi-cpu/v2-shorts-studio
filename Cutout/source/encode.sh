#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
ffmpeg -y -v warning -framerate 24 -i "${OUT:-frames}/%04d.png" -i audio/Stereo.wav -vf 'ass=source/captions.ass,scale=out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset fast -crf 16 -c:a aac -ar 48000 -b:a 192k -movflags +faststart LastSnack.mp4
