set -e
vf="subtitles=Take.srt:force_style='FontName=Open Sans ExtraBold,FontSize=10.4,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H000C0812,Outline=0.92,MarginV=45,MarginL=1,MarginR=1,Shadow=0.23'"
if [ "$1" = check ];then
ffmpeg -v error -y -loop 1 -i Frame87.jpg -ss 1 -vf "$vf,scale=360:640" -frames:v 1 /tmp/stest.jpg
else
ffmpeg -v error -y -i /dev/shm/rawtake.mp4 -i Take.wav -vf "$vf" -c:v libx264 -crf 16 -preset veryfast -threads 4 -pix_fmt yuv420p -af volume=0.1dB -c:a aac -b:a 224k -movflags faststart Sungay-Take01.mp4
fi
