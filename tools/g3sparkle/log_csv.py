#!/usr/bin/env python3
"""Rewrite clip-log.csv from clip-log.json (same columns and layout as tools/cliplog.py writes). Run from the repo root."""
import io, json, csv
L = json.load(io.open('clip-log.json', encoding='utf-8'))
cols = ['repo', 'voice', 'text', 'chars', 'file', 'kind', 'script_source', 'md5']
with io.open('clip-log.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(cols)
    for r in L: w.writerow([r.get(c, '') for c in cols])
print(len(L), 'rows')
