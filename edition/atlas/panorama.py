import fitz
d=fitz.open('build/compact.pdf')
out=fitz.open();p=out.new_page(width=1000,height=700)
for n in range(2):
 p.show_pdf_page(fitz.Rect(n*500,0,n*500+500,700),d,n+13)
out.set_metadata(dict(title='全球开源科技简史 · 全书时间线 1949—2026',author='王伟'))
out.save('build/panorama.pdf',deflate=True,garbage=4)
