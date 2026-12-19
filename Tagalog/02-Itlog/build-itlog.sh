set -eu
mkdir -p itlog
python farm.py
python pair.py
python captions.py
python poultry.py
bash publish.sh
python test.py
