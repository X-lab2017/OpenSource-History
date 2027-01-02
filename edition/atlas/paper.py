"""Light colourways for paired comparisons, lists, tables and timelines."""
import re,fitz,colorsys
lightfig={31,33,39,43,51,55,59,65,67,71,81,85,89,95,99,103,111,117,121,125,129,135,139,151,155,159,163,167,171,175,179,187,193,197,201,205,209,213,217,221,225,233,237,241,245,249,253,257,261,265,269,279,283,287,291,295,299,307}
def color(m):
 a,b,c=map(float,m.group(1,2,3))
 hue,l,s=colorsys.rgb_to_hls(a,b,c);lum=.25*a+.62*b+.13*c
 if lum<.27:
  out=(.948,.963,.964) if lum>.118 else (1,1,1)
 elif lum<.55:
  out=colorsys.hls_to_rgb(hue,.73 if lum<.4 else .54,min(.39,s))
 elif max(a,b,c)-min(a,b,c)<.155:
  out=(.07,.14,.21)
 else:
  if 0.08<hue<.18:hue=.064
  out=colorsys.hls_to_rgb(hue,.285 if .12<hue<.56 else .34,.75)
 return ('%.4f %.4f %.4f '%out).encode()+m.group(4)
def apply(d):
 for n in sorted(lightfig):
  p=d[n-1]
  for x in p.get_contents()+[obj[0]for obj in p.get_xobjects()]:
   st=d.xref_stream(x)
   result=re.sub(rb'(?<![\d.-])([.\d]+) +([.\d]+) +([.\d]+) +(rg|RG)\b',color,st)
   if result!=st:d.update_stream(x,result)
if __name__=='__main__':
 d=fitz.open('build/layer.pdf');apply(d);d.save('build/paper.pdf',deflate=True)
