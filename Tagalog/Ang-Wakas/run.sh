set -eo pipefail
export NODE_PATH="$PWD/../04-Singsing/node_modules"
mkdir -p /dev/shm/wide/test
python make.py
if [ "${1-}" = test ];then SCALE=.25 node wide.cjs test;exit;fi
SCALE=1.5 node wide.cjs | ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -framerate 24 -i - -i /dev/shm/wide/Mix.m4a -vf "subtitles=Ang-Wakas.srt:force_style='FontName=Open Sans ExtraBold,FontSize=15,Bold=1,PrimaryColour=&H0000DEFF,OutlineColour=&H0015090C,Outline=1.15,Shadow=0.4,MarginV=14'" -c:v libx264 -threads 3 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a copy -movflags +faststart /dev/shm/wide/Ang-Wakas.mp4
