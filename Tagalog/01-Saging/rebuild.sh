set -eu
mkdir -p full frames
python shade.py
cp frames/*.jpg full/
python marketFilm.py
bash encodeFull.sh
python verifyFull.py
