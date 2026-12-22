set -e
ffmpeg -v error -y -i voice.mp3 -i ../Singsing-Ep03/instrumental.m4a -filter_complex '[1:a]asplit[b][c];[c]atrim=start=95:end=118,asetpts=PTS-STARTPTS[d];[b][d]acrossfade=d=4,volume=-12dB,afade=t=out:st=292:d=5[m];[0:a]aresample=48000,volume=5dB,pan=stereo|c0=c0|c1=c0[v];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.86:level=0:latency=1' -b:a 224k Mix.m4a
