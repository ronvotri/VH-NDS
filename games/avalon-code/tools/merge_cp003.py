#!/usr/bin/env python3
"""Combine CP001 + expanded CP002 + explicit CP003 patch against the exact original template.
No binary/ROM changes. Usage: python merge_cp003.py SOURCE CP001_compact.jsonl CP002_compact.jsonl CP003_patch.jsonl.xz.b64 OUT
The final argument may instead be the plain CP003_patch.jsonl. Use --only-changed for an overlay.
"""
import argparse, base64, collections, hashlib, json, lzma, pathlib, re, unicodedata
SOURCE_SHA='7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b'
PATCH_SHA='c970c17223cb5b660a8662974b52c9ec2d010498d84618f084d8f2465ab25b20'
TOKEN=re.compile(r'\^[^\^\n]+\^|%[A-Za-z0-9]+%|\r|\n|\u3000|【[^】]*】|[●■・★☆×♪～]|\d+\+?')
KEY=('resource','record_index','message_id','segment_index')

def check(ok, message):
    if not ok: raise ValueError(message)

def digest(data):return hashlib.sha256(data).hexdigest()
def read(data):return [json.loads(line) for line in data.splitlines() if line.strip()]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('source','cp001','cp002','patch','output'):p.add_argument(n,type=pathlib.Path)
    p.add_argument('--only-changed',action='store_true');a=p.parse_args()
    check(a.output.resolve() not in [x.resolve() for x in (a.source,a.cp001,a.cp002,a.patch)],'Refusing to overwrite inputs')
    raw=a.source.read_bytes();check(digest(raw)==SOURCE_SHA,'Source hash mismatch');rows=read(raw)
    check(len(rows)==31208 and len({tuple(r[k] for k in KEY) for r in rows})==len(rows),'Source identity mismatch')
    groups=collections.defaultdict(list)
    for i,r in enumerate(rows):groups[r['resource'].split('::')[-1].split('/')[-1]].append(i)
    check(all(len({rows[i]['resource'] for i in ix})==1 for ix in groups.values()),'Ambiguous basename')
    changed=set()
    def locate(rec):
        name,o,record,mid,seg,v=rec[:6]
        check(name in groups and type(o)==int and 0<=o<len(groups[name]),'Invalid source ordinal')
        i=groups[name][o];r=rows[i]
        check([r[k] for k in KEY[1:]]==[record,mid,seg],'Source identity mismatch '+str(rec[:5]))
        check(isinstance(v,str) and v and v!=r['source'] and unicodedata.is_normalized('NFC',v),'Invalid translation '+str(rec[:5]))
        check(TOKEN.findall(r['source'])==TOKEN.findall(v),'Token mismatch '+str(rec[:5]))
        return i,r,v
    for path,num in ((a.cp001,205),(a.cp002,2565)):
        records=read(path.read_bytes());check(len(records)==num,'Unexpected prior count')
        for rec in records:
            check(len(rec)==6,'Invalid prior record');i,r,v=locate(rec);check(i not in changed,'Duplicate prior key')
            r.update(translation_vi=v,status='translated_unverified_runtime');changed.add(i)
    payload=a.patch.read_bytes()
    if a.patch.suffix=='.b64':payload=lzma.decompress(base64.b64decode(payload,validate=False))
    check(digest(payload)==PATCH_SHA,'CP003 patch hash mismatch')
    applied=set();count=collections.Counter()
    for rec in read(payload):
        check(len(rec)==8,'Invalid CP003 record');i,r,v=locate(rec);action,review=rec[6:]
        check(i not in applied,'Duplicate CP003 key');applied.add(i)
        check((action=='new' and i not in changed) or (action=='revised' and i in changed and r['translation_vi']!=v),'Unexpected CP003 action')
        check(r['source'].startswith('(')==v.startswith('(') and r['source'].endswith(')')==v.endswith(')') and r['source'].endswith(' ')==v.endswith(' '),'Structure mismatch')
        r.update(translation_vi=v,status='translated_unverified_runtime');changed.add(i);count[action]+=1
    check(dict(count)=={'new':661,'revised':34} and len(changed)==3431,'Count mismatch')
    out=[r for i,r in enumerate(rows) if not a.only_changed or i in changed];a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_bytes(''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in out).encode())
    print('CP003:',dict(count),'total translated:',len(changed),'output:',len(out),'SHA256:',digest(a.output.read_bytes()))
if __name__=='__main__':main()
