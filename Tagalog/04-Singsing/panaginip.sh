#!/bin/bash
# Pass the folder containing the three extracted Panaginip stems.
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
ffmpeg -v error -y -i "$1"/*-Bass-*.mp3 -i "$1"/*-Drums-*.mp3 -i "$1"/*-Other-*.mp3 -filter_complex 'amix=inputs=3:duration=shortest:normalize=0,atrim=start=5.10:duration=309.89,asetpts=PTS-STARTPTS,afade=t=in:d=0.6,afade=t=out:st=308.89:d=1,volume=-2dB' -ar 44100 -c:a pcm_f32le "$d/bed.wav"
ffmpeg -v error -y -i voice.mp3 -i "$d/bed.wav" -filter_complex '[0:a]pan=stereo|c0=c0|c1=c0,volume=15dB[v];[v][1:a]amix=inputs=2:normalize=0:duration=first,volume=-13dB,alimiter=limit=0.84:level=0:latency=1' -c:a pcm_f32le "$d/mix.wav"
for pair in bed:BGM mix:Mix; do
 ffmpeg -v error -y -i "$d/${pair%:*}.wav" -c:a libmp3lame -b:a 256k "Singsing-${pair#*:}.mp3"
done
ffmpeg -v error -y -i Animatic.mp4 -i "$d/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart Singsing-Preview.mp4
