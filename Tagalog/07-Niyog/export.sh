set -eu
python captions.py
python mix.py
ffmpeg -v error -y -threads 3 -i /tmp/ni-clean.mp4 -i voice.mp3 -i bed.wav -filter_complex "[1:a]aresample=48000,apad=whole_dur=92[v];[v][2:a]amix=inputs=2:normalize=0:duration=first,volume=3dB,alimiter=limit=0.85:level=0:latency=1[a]" -map 0:v -map '[a]' -vf "ass=Niyog.ass" -c:v libx264 -preset veryfast -crf 17 -threads 4 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ../Masters/Niyog-Full.mp4
ffmpeg -v error -y -threads 3 -i ../Masters/Niyog-Full.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -preset veryfast -crf 26 -maxrate 1600k -bufsize 3200k -threads 4 -c:a copy -movflags +faststart Preview.mp4
python verify.py
