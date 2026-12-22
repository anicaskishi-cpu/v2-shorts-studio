set -eu
ffmpeg -loglevel error -y -i /dev/shm/turn8.mp4 -c copy -movflags +faststart Pinya-V8-Orbit.mp4
ffmpeg -loglevel error -y -i Pinya-V8-Orbit.mp4 -vf "select='not(mod(n,180))',scale=405:720,tile=4x1" -frames:v 1 -q:v 2 Pinya-V8-Views.jpg
ffprobe -v error -show_entries stream=width,height,duration,nb_frames,r_frame_rate Pinya-V8-Orbit.mp4
