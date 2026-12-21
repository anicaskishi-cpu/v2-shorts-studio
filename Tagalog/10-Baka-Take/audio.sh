set -e
python sound.py
ffmpeg -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json -f null - 2> /tmp/firstmeasure
python - <<'PY'
import json,subprocess
a=json.loads("{"+open("/tmp/firstmeasure").read().rsplit("{",1)[1].split("}")[0]+"}")
s='loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true'.format(**a)
subprocess.check_call(['ffmpeg','-v','error','-y','-i','mix.wav','-af',s+',volume=-0.4dB','-ar','48000','Take.wav'])
PY
