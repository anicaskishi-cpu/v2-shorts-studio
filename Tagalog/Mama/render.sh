set -e
ffmpeg -v error -y -i /dev/shm/mama.mp4 -i Mama.mp3 -vf 'scale=1280:720:flags=lanczos,ass=film.ass,fade=in:d=0.45,fade=out:st=598:d=1.95' -c:v libx264 -threads 4 -preset veryfast -crf 18 -maxrate 3600k -bufsize 7200k -pix_fmt yuv420p -t 600 -c:a aac -b:a 192k -movflags +faststart Mama-Review.mp4
