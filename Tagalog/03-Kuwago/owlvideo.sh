set -e
ffmpeg -v error -y -framerate 30 -start_number 1 -i owlframes/%04d.jpg -i Kuwago.wav -map 0:v -map 1:a -vf ass=Kuwago.ass -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart ../Kuwago-Full.mp4
ffmpeg -v error -y -i ../Kuwago-Full.mp4 -vf scale=540:960 -c:a copy -c:v libx264 -preset veryfast -b:v 2400k -maxrate 3400k -bufsize 4800k -movflags +faststart ../Kuwago-Mobile.mp4
