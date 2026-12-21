#!/bin/sh
# Rebuild the refresh layer from a clean g3-sparkle.* (git HEAD) in order. Run from the repo root.
set -e
git checkout -- g3-sparkle.js g3-sparkle.css tools/g3sparkle/g3mod.js tools/g3sparkle/g3.css
for s in layer_wk01 layer_wk01b layer_wk01c layer_wk01d layer_wk01e layer_wk01f layer_wk02 layer_wk04 layer_wk05 layer_wk06; do python3 tools/g3sparkle/$s.py; done
node -e "new Function(require('fs').readFileSync('g3-sparkle.js','utf8'))" && echo "layer parses"
