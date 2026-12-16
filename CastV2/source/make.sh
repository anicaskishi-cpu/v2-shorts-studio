#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
for actor in {0..13}; do
 "${PYTHON:-python}" source/build.py "$actor"
done
node source/pack.cjs
"${PYTHON:-python}" source/catalog.py
