# Seri kapağı (1280x720): python3 kapak.py <klip.mp4> <saniye> "Nebe Sûresi" "Kâri adı" cikti.jpg
import sys, subprocess
_a = sys.argv[1:]; sys.argv = ['x']
import cairocffi as cairo
from ortak import LOGO, yuv
klip, sn, ad, kari, cik = _a; W, H = 1280, 720
subprocess.run(['ffmpeg','-v','error','-y','-ss',sn,'-i',klip,'-frames:v','1','-vf','scale=1280:720:force_original_aspect_ratio=increase:flags=lanczos,crop=1280:720,eq=saturation=1.2:contrast=1.08:brightness=0.02','/tmp/kp.png'],check=True)
s = cairo.ImageSurface.create_from_png('/tmp/kp.png'); o = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(o)
c.set_source_surface(s); c.paint()
g = cairo.LinearGradient(0, 0, 0, H)
for k, a in ((0, .25), (.4, .15), (.62, .55), (1, .92)): g.add_color_stop_rgba(k, 0.01, 0.03, 0.08, a)
c.set_source(g); c.paint()
def f(b, aile='Bebas Neue', kalin=True): c.select_font_face(aile, 0, cairo.FONT_WEIGHT_BOLD if kalin and aile != 'Bebas Neue' else 0); c.set_font_size(b)
def yaz(t, y, b, aile='Bebas Neue', altin=False, kalin=True):
    if aile == 'Bebas Neue': t = t.replace('i', 'İ').replace('ı', 'I').upper()
    f(b, aile, kalin)
    while c.text_extents(t)[4] > W - 120: b -= 4; f(b, aile, kalin)
    x = W/2 - c.text_extents(t)[4]/2
    c.move_to(x, y + 5); c.text_path(t); c.set_source_rgba(0, 0, 0, .7); c.set_line_width(b*.13); c.set_line_join(1); c.stroke()
    c.move_to(x, y); c.text_path(t)
    if altin:
        g = cairo.LinearGradient(0, y-b*.8, 0, y+b*.1)
        for k, r in ((0,(1,.97,.82)),(.5,(1,.83,.42)),(1,(.86,.6,.2))): g.add_color_stop_rgba(k, *r, 1)
        c.set_source(g)
    else: c.set_source_rgba(1, 1, 1, 1)
    c.fill()
yaz(ad, 550, 250, altin=True); yaz(kari, 632, 50, 'Poppins')
c.save(); k = 110/LOGO.get_width(); c.translate(44, 36); c.scale(k, k); c.set_source_surface(LOGO); c.paint(); c.restore()
f(32, 'Poppins'); t = 'Âfâkta Âyetler'; w = c.text_extents(t)[4]
yuv(c, W-w-104, 56, w+60, 62, 31); c.set_source_rgba(0.02,0.05,0.12,.72); c.fill_preserve(); c.set_source_rgba(1,.83,.42,1); c.set_line_width(2.5); c.stroke()
c.move_to(W-w-74, 98); c.set_source_rgba(1,.88,.55,1); c.show_text(t)
o.write_to_png('/tmp/kp2.png'); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/kp2.png','-q:v','2',cik],check=True)
