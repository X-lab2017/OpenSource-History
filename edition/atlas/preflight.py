from pathlib import Path
import csv,fitz,re,json,hashlib,subprocess
d=fitz.open('build/factory.pdf');s=fitz.open('build/reader.pdf')
links,pics,toc=json.load(open('build/master.json'))
assert len(d)==320 and len(s)==163 and len(d.get_toc())==len(s.get_toc())-2==len(toc)
clean=lambda t:re.sub(r'\s+','',t)
pages={i+1:clean(p.get_text()) for i,p in enumerate(d)}
for n,p in enumerate(d,1):
 assert abs(p.bleedbox.width-p.trimbox.width-6*72/25.4)<.01 and abs(p.bleedbox.height-p.trimbox.height-6*72/25.4)<.01
 assert not p.get_links() and abs(p.trimbox.width-500)<.01 and abs(p.trimbox.height-700)<.01
 assert '�' not in pages[n] and len(pages[n])>10
 if 3<=n<320:assert pages[n].endswith('%03d'%n),(n,pages[n][-40:])
 for x,y,X,Y,t,*_ in p.get_text('blocks'):assert min(x,y,p.rect.width-X,p.rect.height-Y)>16 or (n in [16,38,68,98,136,174,220,266] and re.fullmatch('0[1-8]',t.strip()) and y>=8.50),(n,x,y,X,Y)
for i,p in enumerate(s):
 if i in (0,162):continue
 i-=1
 assert clean(p.get_text())==''.join(pages[x]for x in ([1]if i==0 else[320]if i==160 else [i*2,i*2+1])),i
 for u in p.get_links():assert u['kind']==1 and 0<=u['page']<=162 or u['kind']==2 and u['uri'].startswith('http')
assert len(links)==sum(len(p.get_links())for p in s)
print('320 inner pages, 163 spreads incl. covers, matching text;',len(toc),'bookmarks;',len(links),'review links.')
topics=list(csv.reader(open('../topics.csv')))[1:]
items=Path('../revision/entries.txt').read_text().replace('311页','303页').splitlines()
out=csv.writer(open('locator.csv','w'),lineterminator='\n');out.writerow(['词号','词条','标题','正文','评审屏','史料','图版编号'])
for j,(i,word,title,num,old)in enumerate(topics):
 n=int(num)-8;ref=306+j//10
 assert clean(word)in pages[n] and clean(title) in pages[n] and i in pages[n] and i in pages[n+1],(i,word)
 assert i in pages[ref] and clean(word)in pages[ref] and '%03d'%n in pages[ref],i
 for k,v in enumerate(items[j].split('|')):assert clean(v)in pages[n+int(k>1)],(n,v)
 for a,b in [(n,ref),(n+1,ref),(ref,n)]:assert any(z[0]==a and z[-1]==b for z in links),(a,b)
 assert any(x[0]in [a-8+b for a in [24,46,76,106,144,182,228,274]for b in [2,3]]and x[-1]==n and '%03d'%n in pages[x[0]] for x in links),n
 out.writerow([i,word,title,n,n//2+2,ref,' '.join(k for a,k,z in pics if a==n) or 'fashion'])
for i,ep,_,_,stamp,url,_ in list(csv.reader(open('../revision/listen.csv')))[1:]:
 for n in (int(topics[int(i)-1][3])-7,306+(int(i)-1)//10):
  assert stamp in pages[n] and any(v[-1]==url and v[0]==n for v in links),(i,n)
assert len(pics)==140 and min(p[-1]for p in pics)>=300
assert not any('第311页' in v or '第320页' in v for v in pages.values())
print('120 spreads checked including chapter listings, titles, captions, reverse links, 20 audio pairs and 140 plate placements.')
for pdf in (d,s):
 fonts=set()
 for p in pdf:
  fonts.update(v[0]for v in p.get_fonts(full=True))
  a=p.get_pixmap(matrix=fitz.Matrix(.34,.34),colorspace=fitz.csGRAY)
  assert min(a.samples)<175 and max(a.samples)>180
 assert all(pdf.extract_font(x)[3]for x in fonts)
 assert not subprocess.run(['pdftotext',pdf.name,'/dev/null'],capture_output=True,check=True).stderr
 print(pdf.name,len(fonts),'embedded fonts, all pages rendered.',hashlib.sha256(Path(pdf.name).read_bytes()).hexdigest())
