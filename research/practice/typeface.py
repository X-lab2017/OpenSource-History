from fontTools.ttLib import TTFont,TTCollection
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as TTF
from pathlib import Path
import hashlib, os
root=os.getenv('NOTO_PATH','/usr/share/fonts/opentype/noto').rstrip('/')+'/'
latin=os.getenv('DEJAVU_PATH','/usr/share/fonts/truetype/dejavu').rstrip('/')+'/'
def getfont(f,i=2):return TTFont(root+f+'.ttc',fontNumber=i,lazy=True)
def tottf(src,key,txt):
    t=sorted(set(map(ord,txt+' ')))
    folder=Path(__file__).resolve().parent/'build'
    folder.mkdir(exist_ok=True)
    dest=str(folder/(key+hashlib.sha256(str(t).encode()).hexdigest()[:10]+'.ttf'))
    if not Path(dest).exists():
        ft=getfont(src)
        units=ft['head'].unitsPerEm;g=ft.getGlyphSet();cm=ft.getBestCmap()
        cs={ch:cm[ch] for ch in t if ch in cm}
        nl=['.notdef']+list(dict.fromkeys(cs.values()))
        widths={gl:ft['hmtx'][gl] for gl in nl}
        f=FontBuilder(units,isTTF=True);f.setupGlyphOrder(nl);f.setupCharacterMap(cs)
        glyphs={}
        for name in nl:
            q=TTGlyphPen(None)
            p=Cu2QuPen(q,0.6,reverse_direction=True)
            g[name].draw(p)
            glyphs[name]=q.glyph()
        f.setupGlyf(glyphs);f.setupHorizontalMetrics(widths)
        f.setupHorizontalHeader(ascent=880,descent=-120)
        f.setupNameTable({'familyName':'Specimen '+key,'styleName':'Regular','uniqueFontIdentifier':'Specimen-'+key,'fullName':'Specimen '+key,'psName':'Specimen-'+key,'copyright':ft['name'].getDebugName(0),'licenseDescription':ft['name'].getDebugName(13),'licenseInfoURL':ft['name'].getDebugName(14)})
        f.setupOS2(sTypoAscender=880,sTypoDescender=-120,usWinAscent=1160,usWinDescent=300)
        f.setupPost();f.setupMaxp();f.save(dest)
    pdfmetrics.registerFont(TTF(key,dest))
def register():
    parent=Path(__file__).resolve().parent
    src=['data.json','make.py','../../timeline/timeline.json','../ideas/data.json','catalog.py']
    txt=''.join((parent/path).read_text(encoding='utf-8') for path in src)
    txt+=''.join(chr(i) for i in range(32,127))+'〈〉↗﹝﹞．、（）「」‘’“”——……→×©★·●○'
    for name,f in [('B','NotoSansCJK-Bold'),('N','NotoSansCJK-Regular'),('S','NotoSerifCJK-Regular'),('T','NotoSerifCJK-Bold')]:
        tottf(f,name,txt)
    for name,f in [('C','DejaVuSansCondensed-Bold.ttf'),('D','DejaVuSansMono.ttf'),('G','DejaVuSans-Bold.ttf'),('A','DejaVuSans.ttf')]:
        pdfmetrics.registerFont(TTF(name,latin+f))
