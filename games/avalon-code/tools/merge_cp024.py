#!/usr/bin/env python3
"""Merge explicit CP024 entries with the exact CP023 overlay; no translation inference."""
import argparse,base64,collections,hashlib,json,lzma,pathlib,re,unicodedata
SOURCE_SHA='7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b'
PRIOR_SHA='f66ff24d3408878cbf95f33382748ff93791a7ed651883b20d5d3f8c8b1ce445'
PATCH_SHA='f4e9e7c82c108c02cb9e298cc6b90a367a63782ad6245f6d8f0dda3302efd9c7'
OUTPUT_SHA='b8aa39becd272e28320c2d3dcfe455c820241ca8a194aa6342df047af06139d8'
KEY=('resource','record_index','message_id','segment_index')
TOKEN=re.compile(r'\u25cf\u4e3b\u4eba\u516c\u25cf|\^[^\^\n]+\^|%[A-Za-z0-9]+%|\r|\n|\u3000|【[^】]*】|[●■・★☆×♪～↑↓←→（）]|\d[\d,]*\+?')
NEW_TOKEN=re.compile(r'●(?:主人公|Hero)●|\^[^\^\n]+\^|%[A-Za-z0-9]+%|\r|\n|\u3000|【[^】]*】|\[[^\]\n]+\]|[●■・★☆×♪～↑↓←→（）%]|\d[\d,]*\+?')
CODE=re.compile(r'\b(?:FIRE|FRST|ICE|LTNG|LGHT|SHDW|STON|IRON|COPR|SLVR|GOLD|JUST|FAME|FATE|FRDM|WSDM|HOPE|ILL|WLTH|BIRD|DOG|CAT|FISH|SNKE|BUG|INVC|WUND|PRDE|BIND|SELF|SOLO|WEAK|REPL|BTRY|ATNM|VOID|IMBL|FIR)\b')
def check(ok,message):
    if not ok:raise ValueError(message)
def sha(b):return hashlib.sha256(b).hexdigest()
def key(r):return tuple(r[k] for k in KEY)
def read(b):return [json.loads(l) for l in b.splitlines() if l.strip()]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('source','prior','patch','output'):p.add_argument(n,type=pathlib.Path)
    p.add_argument('--full',action='store_true',help='Write full template, default only translated rows');a=p.parse_args()
    check(a.output.resolve() not in [x.resolve() for x in (a.source,a.prior,a.patch)],'Refusing to overwrite inputs')
    source=a.source.read_bytes();prior=a.prior.read_bytes();patch=a.patch.read_bytes()
    check(sha(source)==SOURCE_SHA and sha(prior)==PRIOR_SHA,'Source/prior hash mismatch')
    if a.patch.suffix=='.b64':patch=lzma.decompress(base64.b64decode(patch))
    check(sha(patch)==PATCH_SHA,'Patch hash mismatch')
    rows=read(source);index={key(r):r for r in rows}; old=read(prior);changed={key(r):r for r in old}
    check(len(rows)==len(index)==31208 and len(old)==len(changed)==15039,'Source/prior count mismatch')
    groups=collections.defaultdict(list)
    for r in rows:groups[r['resource'].split('::')[-1].split('/')[-1]].append(r)
    check(all(len({r['resource'] for r in g})==1 for g in groups.values()),'Ambiguous basename')
    entries=read(patch);check(len(entries)==957,'Unexpected patch count')
    for n,o,rec,mid,seg,v in entries:
        check(n in groups and type(o)==int and 0<=o<len(groups[n]),'Invalid ordinal')
        r=groups[n][o];k=key(r);s=r['source']
        check([r[x] for x in KEY[1:]]==[rec,mid,seg] and k not in changed,'Identity mismatch or overlap')
        check(isinstance(v,str) and v and v!=s and unicodedata.is_normalized('NFC',v),'Invalid translation')
        check(NEW_TOKEN.findall(s)==NEW_TOKEN.findall(v),'Token mismatch '+str(k))
        check(s.count('！')==v.count('！'),'Fullwidth exclamation mismatch '+str(k))
        check(s.count('「')==v.count('「') and s.count('」')==v.count('」'),'Japanese quotation mismatch '+str(k))
        check(s.startswith('(')==v.startswith('(') and s.endswith(')')==v.endswith(')') and s.endswith(' ')==v.endswith(' '),'Structure mismatch '+str(k))
        check([len(x)-len(x.rstrip(' ')) for x in s.split('\n')]==[len(x)-len(x.rstrip(' ')) for x in v.split('\n')],'Trailing space mismatch '+str(k))
        check(CODE.findall(s)==CODE.findall(v),'Code sequence mismatch '+str(k))
        check(n in ('mg04_spirit_fire_N.msd','mg04_spirit_forest_N.msd','mg04_spirit_ice_N.msd','mg04_spirit_ice2_N.msd','mg04_spirit_thunder_N.msd'),'Unexpected CP024 resource '+str(k))
        if mid==3400802:
            check('【You currently have ^SCC01^ MP】' in v,'Current MP markup mismatch')
        changed[k]=dict(r,translation_vi=v,status='translated_unverified_runtime')
    check(len(changed)==15996,'Unexpected combined count')
    for k,r in changed.items():check(r['source']==index[k]['source'] and TOKEN.findall(r['source'])==TOKEN.findall(r['translation_vi']),'Source/token mismatch '+str(k))
    out=[changed[key(r)] for r in rows if key(r) in changed]
    def encode(a):return ''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in a).encode('utf-8')
    combined=encode(out);check(sha(combined)==OUTPUT_SHA,'Combined overlay hash mismatch')
    if a.full:out=[changed.get(key(r),r) for r in rows]
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(encode(out))
    print('CP024:',len(entries),'new; total',len(changed),'output',len(out),'SHA256',sha(a.output.read_bytes()))
if __name__=='__main__':main()
