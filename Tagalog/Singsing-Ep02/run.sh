set -eu
set -o pipefail
export NODE_PATH="$PWD/../04-Singsing/node_modules"
python build.py
if [ "${1-}" = test ]; then SCALE=.32 node episode.cjs test;exit;fi
SCALE=1 node episode.cjs | ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 720x1280 -framerate 24 -i - -i Gabriel-Mix.mp3 -vf "subtitles=Gabriel.srt:force_style='FontName=Open Sans ExtraBold,FontSize=11,Bold=1,PrimaryColour=&H0000DEFF,OutlineColour=&H0015090C,Outline=1.15,Shadow=0.4,MarginV=48'" -c:v libx264 -threads 3 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ../Masters/Gabriel-Ep02.mp4
