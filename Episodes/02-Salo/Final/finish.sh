#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 captions.py
ffmpeg -loglevel error -y -i Dialogue.wav -i ../Music-FX.wav -filter_complex "[0:a]pan=stereo|c0=c0|c1=c0[vo];[1:a]volume='if(between(t,5.04,5.48)+between(t,6.82,7.32)+between(t,2.1,2.37),0.36,0.73)':eval=frame[bg];[vo][bg]amix=inputs=2:normalize=0,alimiter=limit=0.89:attack=4:release=85:level=0:latency=1" -ar 48000 Mix.wav
ffmpeg -loglevel error -y -i ../Salo-Clean.mp4 -i Mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags faststart NoCaptions.mp4
ffmpeg -loglevel error -y -i NoCaptions.mp4 -filter_complex "[0:v]ass=Timing.ass,split=2[hd][pre];[pre]scale=540:960[sm]" -map '[hd]' -map 0:a -c:v libx264 -crf 16 -preset veryfast -threads 3 -c:a copy -movflags faststart Salo-Final.mp4 -map '[sm]' -map 0:a -c:v libx264 -crf 22 -threads 2 -preset veryfast -c:a copy -movflags faststart Preview.mp4
