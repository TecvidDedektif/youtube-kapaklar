# Logonun altında ara ara beliren "Abone ol" rozeti (sessiz, saydam katman)
import math, subprocess, sys
import cairocffi as cairo

W, H, FPS, SURE = 560, 180, 30, 6.0   # katman boyutu; ekranın tam ortasına oturur
S, DY = 1.8, 0                          # büyütme, ortadan dikey kayma (px)
KIRMIZI = (0.86, 0.11, 0.11)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

def zil(c, x, y, s, aci):
    c.save(); c.translate(x, y - s * 0.45); c.rotate(aci); c.translate(0, s * 0.45)
    c.set_source_rgb(1, 1, 1)
    c.move_to(-s * 0.42, s * 0.30)
    c.curve_to(-s * 0.32, s * 0.20, -s * 0.36, -s * 0.05, -s * 0.30, -s * 0.22)
    c.curve_to(-s * 0.22, -s * 0.44, s * 0.22, -s * 0.44, s * 0.30, -s * 0.22)
    c.curve_to(s * 0.36, -s * 0.05, s * 0.32, s * 0.20, s * 0.42, s * 0.30)
    c.close_path(); c.fill()
    c.arc(0, s * 0.40, s * 0.11, 0, 2 * math.pi); c.fill()
    c.arc(0, -s * 0.44, s * 0.06, 0, 2 * math.pi); c.fill()
    c.restore()

def kare(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    gir = ease(t / 0.55); cik = 1 - ease((t - (SURE - 0.7)) / 0.7); al = gir * cik
    if al <= 0: return s
    ph = 46
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(19)
    yazi = 'Abone ol'; tw = c.text_extents(yazi)[4]
    pw = 52 + tw + 22; px, py = -pw / 2, -ph / 2
    # ortada hafif büyüyerek belirir, çıkarken hafif küçülür
    u = min(max(t / 0.55, 0), 1); geri = 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2   # hafif sıçramalı
    olc = S * (0.78 + 0.22 * geri) * (1 - 0.06 * (1 - cik))
    c.save(); c.translate(W / 2, H / 2); c.scale(olc, olc)
    r = ph / 2
    def hap(x, y, w, h):
        c.new_path(); c.arc(x + r, y + r, r, math.pi / 2, 3 * math.pi / 2); c.arc(x + w - r, y + r, r, -math.pi / 2, math.pi / 2); c.close_path()
    # gölge
    for i, a in ((6, 0.10), (3, 0.14)):
        c.save(); c.translate(0, 3); hap(px - i / 2, py - i / 2 + 2, pw + i, ph + i); c.set_source_rgba(0, 0, 0, a * al); c.fill(); c.restore()
    # gövde
    g = cairo.LinearGradient(0, py, 0, py + ph)
    g.add_color_stop_rgba(0, 0.95, 0.20, 0.18, al); g.add_color_stop_rgba(1, *KIRMIZI, al)
    hap(px, py, pw, ph); c.set_source(g); c.fill_preserve()
    c.set_source_rgba(1, 0.86, 0.55, 0.55 * al); c.set_line_width(1.2); c.stroke()
    # parıltı geçişi
    k = (t - 1.1) / 0.9
    if 0 < k < 1:
        hap(px, py, pw, ph); c.save(); c.clip()
        sx = px - 60 + (pw + 120) * k
        lg = cairo.LinearGradient(sx - 40, 0, sx + 40, 0)
        lg.add_color_stop_rgba(0, 1, 1, 1, 0); lg.add_color_stop_rgba(0.5, 1, 1, 1, 0.38 * al); lg.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(lg); c.paint(); c.restore()
    # zil: iki kez sallanır
    aci = 0
    for t0 in (1.5, 3.2):
        u = t - t0
        if 0 < u < 0.9: aci = 0.45 * math.sin(u * 2 * math.pi * 3.2) * (1 - u / 0.9)
    c.push_group(); zil(c, px + 28, py + ph / 2 + 1, 22, aci); c.pop_group_to_source(); c.paint_with_alpha(al)
    # yazı
    c.set_source_rgba(1, 1, 1, al); c.move_to(px + 50, py + ph / 2 + 7); c.show_text(yazi)
    c.restore()
    return s

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'kare':
        for a in sys.argv[2:]:
            kare(float(a)).write_to_png(f'/tmp/abone_{a}.png')
        sys.exit()
    out = sys.argv[1] if len(sys.argv) > 1 else 'marka/abone.mov'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'unpremultiply=inplace=1', '-c:v', 'qtrle', '-pix_fmt', 'argb', out], stdin=subprocess.PIPE)
    for i in range(int(SURE * FPS)):
        p.stdin.write(bytes(kare(i / FPS).get_data()))
    p.stdin.close(); p.wait(); print('ok', out)
