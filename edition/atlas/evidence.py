"""Optional. Recalculate the sound levels from the cited complete local audio files."""
from pathlib import Path
import csv,sys,subprocess,hashlib,json,struct,math
def h(t):return sum(int(k)*m for k,m in zip(t.split(':'),[3600,60,1]))
root=Path(sys.argv[1]);out={};hashes={}
for tid,ep,_,start,b,e,brief,url,digest in list(csv.reader(open('../revision/listening-log.csv')))[1:]:
 p=root/(ep+'.'+url.split('.')[-1])
 if ep not in hashes:hashes[ep]=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
 assert hashes[ep]==digest
 dur=min(12,h(e)-h(start))
 pcm=subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(h(start)),'-i',str(p),'-t',str(dur),'-vn','-ac','1','-ar','8000','-f','s16le','pipe:1'])
 vals=[v[0] for v in struct.iter_unpack('<h',pcm)];assert len(vals)>=dur*7999
 levels=[]
 for j in range(64):
  x=vals[j*len(vals)//64:(j+1)*len(vals)//64]
  levels.append(round(math.sqrt(sum(v*v for v in x)/len(x)),1))
 out[tid]=[ep,start,dur,levels]
print(len(out),len(hashes),set(v[2]for v in out.values()))
Path('levels.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
