#!/usr/bin/env python3
"""Merge explicit CP029 new entries and corrections with the exact CP028 overlay."""
import argparse,base64,collections,hashlib,json,lzma,pathlib,re,unicodedata
SOURCE_SHA='7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b'
PRIOR_SHA='b8f7106de92132b4520bdeeee1da41a3ff5dd7888d7eb2082c1230d74a21ea18'
PATCH_SHA='2b52f8447f6d3397956e6ad917e716ba9bd4fdaca6190704c4c96720f688c23b'
OUTPUT_SHA='cb3667e16fba076883e4711118be32e2819150a873c677642800fe50dc4b8540'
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
    check(len(rows)==len(index)==31208 and len(old)==len(changed)==16982,'Source/prior count mismatch')
    groups=collections.defaultdict(list)
    for r in rows:groups[r['resource'].split('::')[-1].split('/')[-1]].append(r)
    check(all(len({r['resource'] for r in g})==1 for g in groups.values()),'Ambiguous basename')
    entries=read(patch);check(len(entries)==4,'Unexpected patch count')
    seen=set();fresh=revised=0
    for n,o,rec,mid,seg,before,v in entries:
        check(n in groups and type(o)==int and 0<=o<len(groups[n]),'Invalid ordinal')
        r=groups[n][o];k=key(r);s=r['source']
        check([r[x] for x in KEY[1:]]==[rec,mid,seg] and k not in seen,'Identity mismatch or duplicate')
        seen.add(k)
        if before is None:
            check(k not in changed and n=='fm00_01_00.msd' and (rec,mid,seg)==(76,410026,3),'Unexpected new key')
            fresh+=1
        else:
            check(k in changed and changed[k]['translation_vi']==before and v!=before,'Prior translation mismatch')
            check(n in ('mg04_spirit_fire_hint_N.msd','mg04_spirit_forest_hint_N.msd','mg04_spirit_thunder_hint_N.msd') and (rec,mid,seg)==(73,3401638,0),'Unexpected correction resource')
            revised+=1
        check(isinstance(v,str) and v and v!=s and unicodedata.is_normalized('NFC',v),'Invalid translation')
        check(NEW_TOKEN.findall(s)==NEW_TOKEN.findall(v),'Token mismatch '+str(k))
        check(s.count('！')==v.count('！'),'Fullwidth exclamation mismatch '+str(k))
        check(s.count('「')==v.count('「') and s.count('」')==v.count('」'),'Japanese quotation mismatch '+str(k))
        check(s.startswith('(')==v.startswith('(') and s.endswith(')')==v.endswith(')') and s.endswith(' ')==v.endswith(' '),'Structure mismatch '+str(k))
        check([len(x)-len(x.rstrip(' ')) for x in s.split('\n')]==[len(x)-len(x.rstrip(' ')) for x in v.split('\n')],'Trailing space mismatch '+str(k))
        check(CODE.findall(s)==CODE.findall(v),'Code sequence mismatch '+str(k))
        changed[k]=dict(r,translation_vi=v,status='translated_unverified_runtime')
    check(fresh==1 and revised==3 and len(changed)==16983,'Unexpected combined count')
    for k,r in changed.items():check(r['source']==index[k]['source'] and TOKEN.findall(r['source'])==TOKEN.findall(r['translation_vi']),'Source/token mismatch '+str(k))
    out=[changed[key(r)] for r in rows if key(r) in changed]
    def encode(a):return ''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in a).encode('utf-8')
    combined=encode(out);check(sha(combined)==OUTPUT_SHA,'Combined overlay hash mismatch')
    if a.full:out=[changed.get(key(r),r) for r in rows]
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(encode(out))
    print('CP029:',fresh,'new;',revised,'revised; total',len(changed),'output',len(out),'SHA256',sha(a.output.read_bytes()))
if __name__=='__main__':main()
