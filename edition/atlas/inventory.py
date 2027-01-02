from pathlib import Path
import csv,json,hashlib
Q={r['id']:r for f in ['plates.csv','extra.csv']for r in csv.DictReader(open(f))}
data=json.load(open('fashion.json'))
rows=[]
ls,pics,toc=json.load(open('build/master.json'))
for i,word,t,pg,_ in list(csv.reader(open('../topics.csv')))[1:]:
 n=int(pg)-8
 items=[(k,r)for j,k,r in pics if j==n]
 if i=='088':
  Q['fashion']=dict(subject='Fashion-MNIST 测试集前八张',credit='Zalando SE',license=data['rights'],record=data['source'],file=data['source'],path='fashion.json',sha256=hashlib.sha256(Path('fashion.json').read_bytes()).hexdigest(),kind='原始数据样本')
  items=[('fashion','28×28 原始像素')]
 assert items,i
 for k,r in items:
  v=Q[k];rows.append([i,word,n,k,v.get('kind','原版图版'),v['subject'],v['credit'],v['license'],v['record'],v['file'],v['path'],v['sha256'],r])
assert len(set(a[0]for a in rows))==120
with open('register.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['词号','标题','书页','图号','类型','图注','署名','来源许可或待办','出处','原件','路径','SHA256','整幅PPI或说明']);w.writerows(rows)
print(len(rows))
