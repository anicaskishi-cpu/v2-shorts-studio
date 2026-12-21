set -e
vf="ass=labels.ass,subtitles=Pinya.srt:force_style='FontName=Open Sans ExtraBold,FontSize=10.4,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H000C0812,Outline=0.92,MarginV=45,MarginL=1,MarginR=1,Shadow=0.23'"
ffmpeg -v error -y -i /dev/shm/pinyaraw.mp4 -i Take.wav -vf "$vf" -af "volume=0dB,apad=whole_dur=73.48333" -c:v libx264 -crf 17 -preset veryfast -threads 4 -pix_fmt yuv420p -c:a aac -b:a 224k -movflags faststart ../Masters/Pinya.mp4
