#!/bin/bash
set -eu
ffmpeg -v error -y -i voice.mp3 -ac 1 -ar 44100 -f f32le /tmp/gabriel.f32
python score.py "$1"
ffmpeg -v error -y -f f32le -ar 44100 -ac 2 -i "$1" -c:a libmp3lame -b:a 256k Music-Only.mp3
ffmpeg -v error -y -i /tmp/Singsing-score.wav -c:a libmp3lame -b:a 256k Singsing-BGM.mp3
ffmpeg -v error -y -i /tmp/episode.wav -af 'alimiter=limit=0.84:level=0:latency=1' -c:a libmp3lame -b:a 256k Singsing-Mix.mp3
ffmpeg -v error -y -i Animatic.mp4 -i /tmp/episode.wav -map 0:v -map 1:a -c:v copy -af 'alimiter=limit=0.84:level=0:latency=1' -c:a aac -b:a 224k -movflags +faststart Singsing-Preview.mp4
