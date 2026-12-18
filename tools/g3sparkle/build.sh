#!/bin/sh
# Build one refreshed lesson from its scripts: sh tools/g3sparkle/build.sh 1 2 lesson-1-2-launch-preview.html "Ch. 1"
set -e
W=$1; Dd=$2; F=$3; CH=$4
git checkout -- "$F"
cp ~/g3w01/pristine/"$F" .
python3 tools/inject.py "$F" --book stanley --week $W --day $Dd --title "Flat Stanley" --chapters "$CH" --apply >/dev/null
python3 tools/g3sparkle/lean.py "$F" >/dev/null
echo "built $F"
