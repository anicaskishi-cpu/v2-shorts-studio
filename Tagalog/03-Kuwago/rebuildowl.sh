set -e
mkdir -p owlframes
python wild.py
python subowl.py
python mixowl.py
python fly.py
bash owlvideo.sh
python checkowl.py
