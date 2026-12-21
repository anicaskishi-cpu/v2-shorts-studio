set -eo pipefail
export NODE_PATH="$PWD/../04-Singsing/node_modules"
SCALE=1.5 node dialogue.cjs | ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1080x1920 -framerate 24 -i - -i Mix.m4a -vf "subtitles=Final.srt:force_style='FontName=Open Sans ExtraBold,FontSize=12,Bold=1,PrimaryColour=&H0000DEFF,OutlineColour=&H0015090C,Outline=1.15,Shadow=0.4,MarginV=49'" -c:v libx264 -threads 3 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a copy -movflags +faststart ../Masters/Gabriel-Ep03.mp4
