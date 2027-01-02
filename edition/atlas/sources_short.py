import json,re,csv,collections
t,_,links,_=json.load(open("build/text.json"))
sources=collections.defaultdict(list)
for n in range(326,372):
 a=t[str(n)]
 ids=[(y,int(v[:3]))for x,y,k,m,v in a if x<41 and y>95 and re.match(r'^\d{3}[　 ]',v)]
 for num,x,y,X,Y,u in links:
  if num!=n or type(u)!=str:continue
  i=max(k for h,k in ids if h<=y+10)
  name=''.join(v for r,b,k,m,v in a if x-3<=r<X-2 and y<b<Y+2)
  sources[i].append([name,u])
if __name__=='__main__':
 print(len(sources),collections.Counter(len(v)for v in sources.values()))
 for i,v in sources.items():
  if i in [1,14,40,43,74,111] or any(len(s)>38 or len(s)<2 for s,u in v):print(i,[s[:45]for s,u in v])
