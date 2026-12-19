set -e
ffmpeg -v error -y -framerate 30 -start_number 1 -i full/%03d.jpg -i voice.mp3 -i Farm.wav -filter_complex "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.96:latency=1[a]" -map 0:v -map '[a]' -vf "ass=Gold.ass" -pix_fmt yuv420p -c:v libx264 -threads 4 -preset veryfast -crf 16 -c:a aac -b:a 192k -movflags faststart ../Saging-Full.mp4
ffmpeg -v error -y -i ../Saging-Full.mp4 -vf scale=540:960 -crf 21 -preset veryfast -c:a copy -movflags faststart ../Saging-Preview.mp4
