# Ortak çizim yardımcıları (Bir Âyet, Bir Tefekkür / Âfâkta Âyetler)
import math, os
import cairocffi as cairo

KLASOR = os.path.dirname(os.path.abspath(__file__))
LOGO_YOL = os.environ.get('AFAK_LOGO', os.path.join(KLASOR, '..', 'logo', 'logo.png'))

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def gor(t, a, b, g=0.35, c_=0.35):
    if t < a or t > b: return 0.0
    return min(ease((t - a) / g), ease((b - t) / c_))
def yuv(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
LOGO = cairo.ImageSurface.create_from_png(LOGO_YOL) if os.path.exists(LOGO_YOL) else None
