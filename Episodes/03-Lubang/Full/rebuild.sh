#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export W=1080 OUT="${OUT:-frames}"
python water.py
python layout.py
python score.py
python draw.py Harbour
python draw.py Island
python finish.py
python verify.py
