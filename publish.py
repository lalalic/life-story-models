#!/usr/bin/env python3
"""Cuts, names and lists the models, and puts them into a release.  publish.py v1 [folder with the models]
What is in the release already, with the same size, is not sent again."""
import hashlib, json, os, subprocess, sys
from pathlib import Path

REPO = 'lalalic/life-story-models'
PART = 1_900_000_000  # GitHub takes less than 2 GiB for one file
tag = sys.argv[1]
home = Path(sys.argv[2] if len(sys.argv) > 2 else Path.home() / '.life-story/models')
here = Path(__file__).resolve().parent
out = here / 'out'
out.mkdir(exist_ok=True)
PACKS = {
    'hear': ['hear-chuan/model.int8.onnx', 'hear-chuan/tokens.txt', 'hear-all/model.int8.onnx', 'hear-all/tokens.txt'],
    'write': ['words.gguf'],
    'speak': [f'speak/{f}' for f in ['cosyvoice3-llm-q8_0.gguf', 'cosyvoice3-flow-f16.gguf', 'cosyvoice3-hift-f16.gguf', 'cosyvoice3-s3tok-q8_0.gguf', 'cosyvoice3-campplus-f32.gguf', 'voice.gguf', 'vocab.json', 'merges.txt']],
}


def pieces(path, name):
    """The file as it goes up: itself, or its parts. Returns [(file, name, bytes, sha256)] and the sha256 of the whole."""
    whole, made, size = hashlib.sha256(), [], path.stat().st_size
    many = size > PART
    with open(path, 'rb') as f:
        n = 0
        while f.tell() < size:
            n += 1
            to = out / (f'{name}.part{n}' if many else name)
            to.unlink(missing_ok=True)
            one, left = hashlib.sha256(), PART
            w = open(to, 'wb') if many else None
            while left and (b := f.read(min(1 << 24, left))):
                whole.update(b); one.update(b); left -= len(b)
                if w: w.write(b)
            if w: w.close()
            else: os.symlink(path, to)
            made.append((to, to.name, to.stat().st_size, one.hexdigest()))
    return made, whole.hexdigest()


base = f'https://github.com/{REPO}/releases/download/{tag}'
packs, files = [], []
for pack, names in PACKS.items():
    listed = []
    for name in names:
        path = home / name
        made, sha = pieces(path, name.replace('/', '.'))
        files += made
        listed.append({'path': name, 'bytes': path.stat().st_size, 'sha256': sha, 'parts': [{'url': f'{base}/{n}', 'bytes': b, 'sha256': s} for _, n, b, s in made]})
        print(pack, name, len(made), flush=True)
    packs.append({'id': pack, 'bytes': sum(f['bytes'] for f in listed), 'files': listed})
manifest = here / 'manifest.json'
manifest.write_text(json.dumps({'version': tag, 'packs': packs}, indent=1, ensure_ascii=False) + '\n')

if '--list' in sys.argv: sys.exit()
if subprocess.run(['gh', 'release', 'view', tag, '-R', REPO], capture_output=True).returncode:
    subprocess.run(['gh', 'release', 'create', tag, '-R', REPO, '--title', tag, '--notes', 'Models for 我的家. What each one is, who made it and its licence: README.md.'], check=True)
for file, name, size, _ in files:
    for attempt in range(4):
        got = json.loads(subprocess.run(['gh', 'release', 'view', tag, '-R', REPO, '--json', 'assets'], capture_output=True, text=True, check=True).stdout)['assets']
        if any(a['name'] == name and a['size'] == size and a['state'] == 'uploaded' for a in got): print('there', name, flush=True); break
        print('sending', name, size, flush=True)
        subprocess.run(['gh', 'release', 'upload', tag, str(file), '-R', REPO, '--clobber'])
    else: sys.exit(f'could not send {name}')
print('ALLSENT', flush=True)
