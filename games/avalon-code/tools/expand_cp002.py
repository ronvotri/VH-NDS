#!/usr/bin/env python3
"""Expand scoped CP002 translations against the exact USA template; no ROM rebuild."""
import argparse,collections,hashlib,json,re,unicodedata,pathlib,base64,gzip
SOURCE_SHA='7921aec2a8c4b2851a81ce1defb0826c4870cd181441550c0f38621392b5826b'
KEY=('resource','record_index','message_id','segment_index')
TOKEN=re.compile(r'\^[^\^\n]+\^|%[A-Za-z0-9]+%|\r|\n|\u3000|【[^】]*】|[●■・★☆×♪～]|\d+\+?')
def dump(path, rows):
    path.write_text(''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in rows),encoding='utf-8')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=pathlib.Path);p.add_argument('rules',type=pathlib.Path);p.add_argument('previous',type=pathlib.Path,help='CP001 compact JSONL');p.add_argument('outdir',type=pathlib.Path);a=p.parse_args()
    raw=a.source.read_bytes();assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA,'source hash mismatch'
    rows=[json.loads(l) for l in raw.splitlines()]; assert len(rows)==31208 and len({tuple(r[k] for k in KEY) for r in rows})==len(rows)
    text=a.rules.read_text(encoding='utf-8'); text=gzip.decompress(base64.b64decode(text)).decode('utf-8') if a.rules.suffix=='.b64' else text
    rules={}; counts=collections.Counter()
    for line in text.splitlines():
        if not line or line.startswith('#'):continue
        kind,k,v=line.split('|',2);k=int(k) if kind in ('M','G','S') else k.replace('\\n','\n'); v=v.replace('\\n','\n');assert (kind,k) not in rules;rules[kind,k]=v
    # Only exact strings and observed map IDs in resource family. Also match the common gimmick task text against maps (same condition, different IDs).
    mapsrc=collections.defaultdict(set)
    for r in rows:
        if re.fullmatch(r'MESSAGE/mg04_book_map\d+_N\.msd',r['resource']) and ('M',r['message_id']) in rules:mapsrc[r['message_id']].add(r['source'])
    assert all(len(s)==1 for s in mapsrc.values()),'ambiguous map message_id'
    shared={next(iter(srcs)):('M',i) for i,srcs in mapsrc.items() if 1531<=i<=1591}
    assert len(shared)==61
    names=collections.defaultdict(set); ords=collections.Counter(); compact=[]; changed=[];categories=collections.Counter(); used=collections.Counter();prev=set()
    for l in a.previous.read_text(encoding='utf-8').splitlines():
        n,o,r,m,s,v=json.loads(l);prev.add((n,r,m,s))
    assert len(prev)==205
    for r in rows:
        n=r['resource'].split('::')[-1].split('/')[-1];names[n].add(r['resource']);o=ords[n];ords[n]+=1;src=r['source'];mid=r['message_id'];rule=None;cat=None
        if re.fullmatch(r'mg04_book_map\d+_N\.msd',n):rule=('M',mid) if ('M',mid) in rules else ('MG',src);cat='map'
        elif n=='mg04_gimmick_N.msd':rule=('G',mid) if ('G',mid) in rules else shared.get(src,('MG',src));cat='gimmick'
        elif re.fullmatch(r'mg04_spirit_[a-z0-9]+_hint_N\.msd',n):rule=('H',src);cat='spirit_hint'
        elif n=='fm00_01_00.msd':rule=('S',o);cat='story'
        if rule not in rules:continue
        v=rules[rule];assert (n,r['record_index'],mid,r['segment_index']) not in prev,'CP001 overlap'
        assert src and v and src!=v and unicodedata.is_normalized('NFC',v),(n,o,src,v)
        assert TOKEN.findall(src)==TOKEN.findall(v),(n,o,src,v,TOKEN.findall(src),TOKEN.findall(v))
        assert src.startswith('(')==v.startswith('(') and src.endswith(')')==v.endswith(')'),(n,o,src,v)
        assert src.endswith(' ')==v.endswith(' '),(n,o,src,v)
        compact.append([n,o,r['record_index'],mid,r['segment_index'],v]); rr=dict(r,translation_vi=v,status='translated_unverified_runtime'); changed.append(rr); categories[cat]+=1;used[rule]+=1
    assert all(len(s)==1 for s in names.values()); assert len({tuple(x[k] for k in KEY) for x in changed})==len(changed)
    a.outdir.mkdir(parents=True,exist_ok=True);dump(a.outdir/'CP002_compact.jsonl',compact);dump(a.outdir/'CP002_translations.jsonl',changed)
    report={'source_sha256':SOURCE_SHA,'translated':len(changed),'distinct_source':len({r['source'] for r in changed}),'rule_count':len(rules),'rules_used':len(used),'unused_rules':[[k,v] for k,v in rules if (k,v) not in used],'by_category':dict(categories),'previous_translated':len(prev),'cumulative_translated':len(prev)+len(changed),'total_segments':len(rows),'runtime_tested':False,'checked':'source hash, key uniqueness, CP001 overlap, NFC, token sequence, numeric tokens, parentheses, trailing spaces','compact_sha256':hashlib.sha256((a.outdir/'CP002_compact.jsonl').read_bytes()).hexdigest(),'rules_sha256':hashlib.sha256(text.encode('utf-8')).hexdigest()}
    (a.outdir/'CP002_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
