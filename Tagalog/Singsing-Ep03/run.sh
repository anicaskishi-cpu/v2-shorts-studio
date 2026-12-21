set -eo pipefail
export NODE_PATH="$PWD/../04-Singsing/node_modules"
python build.py
if [ "${1-}" = test ];then SCALE=.34 node episode.cjs test;exit;fi
len=$(cat length)
fade=$(python -c "print($len-4)")
SCALE=1.5 node episode.cjs | ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1080x1920 -framerate 24 -i - -i ../04-Singsing/Singsing-BGM.mp3 -af "afade=t=out:st=$fade:d=4,volume=-1dB" -t "$len" -vf "subtitles=Gabriel.srt:force_style='FontName=Open Sans ExtraBold,FontSize=12,Bold=1,PrimaryColour=&H0000DEFF,OutlineColour=&H0015090C,Outline=1.15,Shadow=0.4,MarginV=49'" -c:v libx264 -threads 3 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart /dev/shm/Episode3.mp4
