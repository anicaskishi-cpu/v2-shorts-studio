#!/bin/bash
set -euo pipefail
SCALE=1.5 node film.cjs | ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s 1080x1920 -framerate 24 -i - -i Singsing-Preview.mp4 -map 0:v -map 1:a -vf "subtitles=Singsing.srt:force_style='FontName=Open Sans ExtraBold,FontSize=11,Bold=1,PrimaryColour=&H0000DEFF,OutlineColour=&H0015090C,Outline=1.15,Shadow=0.4,MarginV=48'" -c:v libx264 -preset veryfast -crf 17 -threads 3 -pix_fmt yuv420p -c:a copy -movflags +faststart Singsing-Full.mp4
