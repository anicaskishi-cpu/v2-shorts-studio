set -eu
clip=${1:-92}
duration=90.366667
file=../Masters/Niyog-V3.mp4
if [ "$clip" = 10 ];then duration=10;file=Opening.mp4;fi
for i in $(seq 0 300 $((clip*30-1)));do printf "file '1080-%04d.mp4'\n" "$i"; if [ "$i" -lt 2700 ]; then echo "duration 10.000"; else echo "duration 0.366667"; fi;done > segments/clips
ffmpeg -v error -y -f concat -safe 0 -i segments/clips -i voice.mp3 -i bed.wav -filter_complex "[1:a]aresample=48000,apad=whole_dur=90.366667[v];[v][2:a]amix=inputs=2:normalize=0:duration=first,volume=3dB,alimiter=limit=0.85:level=0:latency=1[a]" -map 0:v -map '[a]' -t "$duration" -c:v copy -bsf:v setts=pts=PTS:dts=DTS:duration=512 -c:a aac -b:a 192k -movflags +faststart "$file"
if [ "$clip" = 92 ];then
ffmpeg -v error -y -threads 3 -i "$file" -vf scale=540:960:flags=lanczos -c:v libx264 -preset veryfast -crf 26 -maxrate 1600k -bufsize 3200k -threads 4 -c:a copy -movflags +faststart Preview.mp4
python verify.py
fi
