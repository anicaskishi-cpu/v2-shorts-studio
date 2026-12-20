set -eu
mkdir -p review
W=540 "$1" run.py $(seq 0 35) $(seq 81 120) $(seq 319 405) $(seq 549 591) $(seq 2688 2710)
for frame in $(seq 0 35) $(seq 81 120) $(seq 319 405) $(seq 549 591) $(seq 2688 2710);do printf "file 'tests/%04d.jpg'\n" "$frame";done >fit.list
ffmpeg -v error -y -f concat -safe 0 -r 30 -i fit.list -i voice.mp3 -filter_complex "[1:a]asplit=5[a][b][c][d][e];[a]atrim=end=1.2,asetpts=PTS-STARTPTS[a1];[b]atrim=start=2.7:end=4.033333,asetpts=PTS-STARTPTS[b1];[c]atrim=start=10.633333:end=13.533333,asetpts=PTS-STARTPTS[c1];[d]atrim=start=18.3:end=19.733333,asetpts=PTS-STARTPTS[d1];[e]atrim=start=89.6,asetpts=PTS-STARTPTS[e1];[a1][b1][c1][d1][e1]concat=n=5:v=0:a=1[aud]" -map 0:v -map '[aud]' -c:v libx264 -threads 3 -crf 16 -pix_fmt yuv420p -c:a aac -movflags +faststart review/Ben-Fit.mp4
