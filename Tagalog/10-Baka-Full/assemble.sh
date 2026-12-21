set -e
for i in 0 900 2850;do echo "file '/dev/shm/part$i.mp4'";done > /tmp/parts-baka
vf="ass=labels.ass,subtitles=Full.srt:force_style='FontName=Open Sans ExtraBold,FontSize=10.4,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H000C0812,Outline=0.92,MarginV=45,MarginL=1,MarginR=1,Shadow=0.23'"
ffmpeg -v error -y -f concat -safe 0 -i /tmp/parts-baka -i Take.wav -vf "$vf" -af "volume=0.3dB,apad=whole_dur=85.5" -c:v libx264 -crf 17 -preset veryfast -threads 4 -pix_fmt yuv420p -c:a aac -b:a 224k -movflags faststart ../Masters/Sungay-BeanFull.mp4
