#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B verify.py
python3 -B edges.py
python3 -B controls.py
