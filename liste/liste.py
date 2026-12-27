import sys; sys.path.insert(0,'/home/claude/nebe/sablon/kod')
import cairocffi as cairo, subprocess
from ortak import LOGO, yuv
W,H=1280,720
def yeni():
    o=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return o,cairo.Context(o)
def F(c,b,a='Bebas Neue',k=0): c.select_font_face(a,0,k); c.set_font_size(b)
def yaz(c,t,x,y,b,a='Bebas Neue',altin=False,orta=False,k=0,kontur=.12):
    F(c,b,a,k)
    if orta: x=W/2-c.text_extents(t)[4]/2
    c.move_to(x,y+5); c.text_path(t); c.set_source_rgba(0,0,0,.7); c.set_line_width(b*kontur); c.set_line_join(1); c.stroke()
    c.move_to(x,y); c.text_path(t)
    if altin:
        g=cairo.LinearGradient(0,y-b*.8,0,y+b*.1)
        for q,r in ((0,(1,.97,.82)),(.5,(1,.83,.42)),(1,(.86,.6,.2))): g.add_color_stop_rgba(q,*r,1)
        c.set_source(g)
    else: c.set_source_rgba(1,1,1,1)
    c.fill()
def logo(c):
    c.save(); k=110/LOGO.get_width(); c.translate(44,36); c.scale(k,k); c.set_source_surface(LOGO); c.paint(); c.restore()
def kaydet(o,ad):
    o.write_to_png('/tmp/l.png'); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/l.png','-q:v','2',ad],check=True)
# Âfâkta Âyetler
o,c=yeni(); c.set_source_surface(cairo.ImageSurface.create_from_png('afak.png')); c.paint()
g=cairo.LinearGradient(0,0,0,H)
for q,a in ((0,.15),(.35,.1),(.6,.45),(1,.88)): g.add_color_stop_rgba(q,.01,.03,.08,a)
c.set_source(g); c.paint()
yaz(c,'ÂFÂKTA ÂYETLER',0,540,218,altin=True,orta=True)
yaz(c,"Manzaralı Kur'ân · Türkçe Meal",0,622,46,'Poppins',orta=True,k=1)
logo(c); kaydet(o,'afakta-ayetler-liste.jpg')
# Kısa Ama Derin
o,c=yeni(); g=cairo.LinearGradient(0,0,W,0)
g.add_color_stop_rgb(0,.02,.035,.09); g.add_color_stop_rgb(.55,.045,.07,.16); g.add_color_stop_rgb(1,.05,.08,.18); c.set_source(g); c.paint()
k=cairo.ImageSurface.create_from_png('kar.png'); X=W-600+10
c.save(); c.set_source_surface(k,X,0); m=cairo.LinearGradient(X,0,X+150,0); m.add_color_stop_rgba(0,0,0,0,0); m.add_color_stop_rgba(1,0,0,0,1); c.mask(m); c.restore()
yaz(c,'KISA AMA',56,322,200)
yaz(c,'DERİN',56,556,232,altin=True)
yaz(c,'Âyet ve sahih hadisle 1 dakika',60,632,36,'Poppins',k=1)
logo(c); kaydet(o,'kisa-ama-derin-liste.jpg')
