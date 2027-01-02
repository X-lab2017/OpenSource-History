import gzip,hashlib,json,sys,struct
from pathlib import Path
f=Path(sys.argv[1]).read_bytes();r=gzip.decompress(f)
assert struct.unpack('>4I',r[:16])==(2051,10000,28,28)
Path('fashion.json').write_text(json.dumps(dict(source='https://github.com/zalandoresearch/fashion-mnist/blob/master/data/fashion/t10k-images-idx3-ubyte.gz',sha256=hashlib.sha256(f).hexdigest(),rights='MIT / Zalando SE 2017',samples=[r[16+n*784:16+(n+1)*784].hex()for n in range(8)]),indent=2))
