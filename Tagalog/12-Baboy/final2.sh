set -eu
vf="scale=1080:1920:flags=lanczos,ass=explain.ass,subtitles=Baboy.srt:force_style='FontName=Open Sans ExtraBold,FontSize=10.4,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H000C0812,Outline=0.95,MarginV=45,MarginL=1,MarginR=1,Shadow=0.23'"
ffmpeg -v error -y -i /dev/shm/revised.mp4 -i voice.mp3 -vf "$vf" -af "aresample=48000,alimiter=limit=0.96:latency=1" -c:v libx264 -crf 18 -maxrate 4000k -bufsize 8000k -preset fast -threads 4 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart /dev/shm/Baboy-V2.mp4
