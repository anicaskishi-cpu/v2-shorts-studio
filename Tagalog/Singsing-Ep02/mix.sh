set -eu
ffmpeg -v error -y -i voice.mp3 -i ../04-Singsing/Singsing-BGM.mp3 -filter_complex '[0:a]aformat=channel_layouts=stereo,volume=10dB[v];[1:a]atrim=end=273.4,afade=t=out:st=269:d=4.35,volume=-10dB[m];[v][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=0:latency=1' -b:a 224k Gabriel-Mix.mp3
