#!/bin/sh
# Rebuild every list after a change in samples.py, items.py or tags.py. Arguments go to thumbs.py.
set -e
cd "$(dirname "$0")"
python3 thumbs.py "$@"
python3 build.py
python3 motion3d.py | head -1
python3 og.py
