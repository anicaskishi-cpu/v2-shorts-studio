set -e
mv /dev/shm/baboy.mp4 /dev/shm/pigB.mp4
printf 'file /dev/shm/pigA.mp4\nfile /dev/shm/pigB.mp4\n' >/dev/shm/pigs.txt
ffmpeg -y -v error -f concat -safe 0 -i /dev/shm/pigs.txt -c copy /dev/shm/baboy.mp4
bash finish.sh
python verify.py
