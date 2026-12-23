set -e
ffmpeg -y -v error -i voice.mp3 -i ../Singsing-Ep03/instrumental.m4a -filter_complex '[1:a]asplit[b][c];[b][c]acrossfade=d=4:c1=qsin:c2=qsin,volume=-13dB,afade=t=out:st=545:d=5.48[m];[0:a]aresample=48000,volume=4dB,pan=stereo|c0=c0|c1=c0[v];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=0:latency=1' -b:a 192k Mix.m4a
