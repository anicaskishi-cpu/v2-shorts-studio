set -eu
python captions.py
python sound.py
ffmpeg -v error -y -framerate 30 -start_number 0 -i frames/%04d.jpg -i voice.mp3 -i bed.wav -filter_complex "[1:a]aresample=48000[v];[v][2:a]amix=inputs=2:normalize=0:duration=first,volume=3dB,alimiter=limit=0.85:level=0:latency=1[a]" -map 0:v -map '[a]' -vf "ass=Mangga.ass" -c:v libx264 -preset veryfast -crf 16 -threads 4 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ../Masters/Mangga-Full.mp4
ffmpeg -v error -y -i ../Masters/Mangga-Full.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -preset veryfast -crf 23 -threads 4 -c:a copy -movflags +faststart Preview.mp4
