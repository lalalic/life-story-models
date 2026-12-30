#!/usr/bin/env python3
"""Fetches every file as a phone would, without signing in, and holds it against manifest.json. Nothing is kept."""
import hashlib, json, sys, urllib.request

MANIFEST = 'https://raw.githubusercontent.com/lalalic/life-story-models/main/manifest.json'
bad = 0
for pack in json.load(urllib.request.urlopen(MANIFEST))['packs']:
    for f in pack['files']:
        whole, size = hashlib.sha256(), 0
        for p in f['parts']:
            one, n = hashlib.sha256(), 0
            with urllib.request.urlopen(p['url'], timeout=60) as r:
                while b := r.read(1 << 20): one.update(b); whole.update(b); n += len(b)
            if n != p['bytes'] or one.hexdigest() != p['sha256']: bad += 1; print('WRONG', p['url'])
            size += n
        good = size == f['bytes'] and whole.hexdigest() == f['sha256']
        bad += not good
        print('ok   ' if good else 'WRONG', pack['id'], f['path'], size, flush=True)
print('ALLGOOD' if not bad else f'{bad} WRONG', flush=True)
sys.exit(bool(bad))
