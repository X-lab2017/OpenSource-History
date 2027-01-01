from pathlib import Path
import hashlib,unicodedata,re,csv,sys,urllib.request,itertools
root=Path(__file__).resolve().parent
commit='1ace75d7f19a8e45d2cecf51edfc50bb33c331df'
files=dict(row.split() for row in """18 32d962863a83a47ef7c1030aecfe2052e86a6b4d
19 3a5061c82d7a8a4c555d7e728a91511cebe66f18
20 ac2de194fe70240ba28048010f02652ecaf64f2e
21 e325a7c362dc62edd095e8a01e215318472748ed
22 b4e0ac8f9075935ea77d4e1f2968184091b01e74
23 b9bf77f0810aa452eed34ee675c114611087e427
24 b38ee3c2849172bfe2798e9e5a6a16dfad4b8f3e
25 733f97eb01bd93ca2b28bd3ef6052290ed09b1ca
26 3eea24a3a56aab81c7348a3977308b3c2d51687a
""".strip().splitlines())
def norm(n):
    return ' '.join(unicodedata.normalize('NFC', n).casefold().split())
def read(year,cache):
    path='misc/release_notes/release_notes_'+year+'_05_00.md'
    f=cache/(year+'.md')
    if not f.exists():
        cache.mkdir(parents=True,exist_ok=True)
        f.write_bytes(urllib.request.urlopen('https://raw.githubusercontent.com/Koha-Community/Koha/'+commit+'/'+path,timeout=40).read())
    blob=f.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()==files[year]
    doc=blob.decode()
    def group(q):
        m=re.search('^We .*?'+q+'.*?\n(?:[^-\n].*?\n|\n)*((?:- [^\n]+\n)+)',doc,re.M)
        assert m,(year,q)
        raw=[x[2:].strip() for x in m[1].splitlines()]
        return raw
    def persons(q):
        r=group(q)
        a=[re.fullmatch(r'(.+?)\s+\((\d+)\)',s) for s in r]
        assert all(a),[s for i,s in enumerate(r) if not a[i]]
        return {norm(m[1]) for m in a}
    p=persons('individuals who contributed patches')
    t=persons('individuals who tested patches')
    return p,t,len(group('known to have sponsored')),path
def collect(cache):
    sets={y:read(y,cache) for y in files}
    for y,(p,t,s,path) in sets.items():
        f=sets.get(str(int(y)+1))
        a,b=(f[:2] if f else (set(),set()))
        short={n for n in p|t if ' ' not in n}
        yield dict(version=y+'.05.00',patch=len(p),test=len(t),both=len(p&t),patch_only=len(p-t),test_only=len(t-p),union=len(p|t),sponsor_rows=s,
            next_list=len((t-p)&(a|b)) if f else None,next_patch=len((t-p)&a) if f else None,
            multi_test_only=len(t-p-short),multi_union=len((p|t)-short),
            url='https://github.com/Koha-Community/Koha/blob/'+commit+'/'+path,blob=files[y])
if __name__=='__main__':
    rows=list(collect(Path(sys.argv[1]) if len(sys.argv)>1 else root/'build'/'cache'))
    with (root/'koha.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
