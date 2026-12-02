#!/usr/bin/env python3
"""Apply an Avalon Code compact translation overlay to the original JSONL template.
Usage: python tools/apply_overlay.py SOURCE CP001_compact.jsonl OUT --only-changed
Omit --only-changed to emit all source rows. Does NOT rebuild binary game files.
"""
import argparse
import collections
import hashlib
import json
import pathlib
import re
import unicodedata

SOURCE_SHA = '7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b'
TOKEN = re.compile(r'\^[^\^\n]+\^|%[A-Za-z0-9]+%|\r|\n|\u3000|【[^】]*】|[●■・★☆×♪～]|\d+')
KEY = ('resource', 'record_index', 'message_id', 'segment_index')

def read(path):
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]

def basename(resource):
    return resource.split('::')[-1].split('/')[-1]

def apply(source, patches):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA:
        raise ValueError('Original source template hash mismatch')
    rows = read(source)
    keys = [tuple(r[k] for k in KEY) for r in rows]
    if len(rows) != 31208 or len(set(keys)) != len(rows):
        raise ValueError('Unexpected source rows/identity')
    groups = collections.defaultdict(list)
    names = collections.defaultdict(set)
    for i, r in enumerate(rows):
        name = basename(r['resource'])
        names[name].add(r['resource'])
        groups[name].append(i)
    if any(len(v) != 1 for v in names.values()):
        raise ValueError('Ambiguous resource basename')
    changed = set()
    for p in patches:
        if not isinstance(p, list) or len(p) != 6:
            raise ValueError('Invalid overlay row')
        name, ordinal, record, message, segment, translated = p
        if not isinstance(ordinal, int) or ordinal < 0 or ordinal >= len(groups[name]):
            raise ValueError('Invalid ordinal')
        i = groups[name][ordinal]
        r = rows[i]
        if [r[k] for k in KEY[1:]] != [record, message, segment] or i in changed:
            raise ValueError('Identity mismatch or duplicate translation')
        if not isinstance(translated, str) or not translated or translated == r['source']:
            raise ValueError('Empty or unchanged translation')
        if not unicodedata.is_normalized('NFC', translated) or TOKEN.findall(r['source']) != TOKEN.findall(translated):
            raise ValueError('NFC/token mismatch at ' + str(p[:5]))
        r['translation_vi'] = translated
        r['status'] = 'translated_unverified_runtime'
        changed.add(i)
    return rows, changed

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=pathlib.Path)
    p.add_argument('overlay', type=pathlib.Path)
    p.add_argument('output', type=pathlib.Path)
    p.add_argument('--only-changed', action='store_true')
    a = p.parse_args()
    if a.output.resolve() in (a.source.resolve(), a.overlay.resolve()):
        p.error('Refusing to overwrite source or overlay')
    rows, changed = apply(a.source, read(a.overlay))
    chosen = [r for i, r in enumerate(rows) if not a.only_changed or i in changed]
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_bytes(''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':'))+'\n' for r in chosen).encode('utf-8'))
    print('Changed:', len(changed), 'Output:', len(chosen))

if __name__ == '__main__':
    main()
