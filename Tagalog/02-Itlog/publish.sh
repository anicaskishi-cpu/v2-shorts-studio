set -e
ffmpeg -v error -y -framerate 30 -start_number 1 -i itlog/%04d.jpg -i Itlog.wav -map 0:v -map 1:a -vf ass=Pugad.ass -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart ../Pekeng-Itlog.mp4
ffmpeg -v error -y -i ../Pekeng-Itlog.mp4 -vf scale=540:960 -c:a copy -c:v libx264 -preset veryfast -b:v 2400k -maxrate 3400k -bufsize 4800k -movflags +faststart ../Itlog-Mobile.mp4
