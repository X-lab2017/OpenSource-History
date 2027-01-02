from pathlib import Path
from base64 import b64encode
import zlib
from xml.etree.ElementTree import fromstring
for file in Path('art').glob('*.svgz64'):
 rows=[]
 for line in file.read_text().splitlines():
  n,_=line.split(' ',1)
  src=Path('build/svg')/(n+'.svg')
  if src.exists():
   data=src.read_bytes()
   assert fromstring(data).tag.endswith('svg')
   line=n+' '+b64encode(zlib.compress(data,9)).decode()
  rows.append(line)
 file.write_text('\n'.join(rows)+'\n')
