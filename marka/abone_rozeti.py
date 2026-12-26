# Logonun altında ara ara beliren küçük "Abone ol" rozeti:
# aşağı kayarak çıkar, el işareti gelip basar (tık), "Abone olundu"ya döner, zil sallanır, logonun altına geri çekilir.
import math, subprocess, sys
import numpy as np
import cairocffi as cairo

W, H, FPS, SURE = 340, 150, 30, 5.4
X, Y = 0, 128                 # katmanın videodaki yeri (logo: x 48–140, y 40–132)
CX, PY = 94, 20               # rozet logonun ortasına hizalı; üst kenarı katmanda 20 px (videoda 148)
S = 0.78                      # küçük boy
TIK = 1.90                    # basma anı (sn) — ses bu ana konur
KIR1, KIR2 = (0.95, 0.20, 0.18), (0.84, 0.10, 0.10)
GRI1, GRI2 = (0.36, 0.36, 0.38), (0.24, 0.24, 0.26)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def renk(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))

def zil(c, x, y, s, aci, al):
    c.save(); c.translate(x, y - s * 0.45); c.rotate(aci); c.translate(0, s * 0.45)
    c.set_source_rgba(1, 1, 1, al)
    c.move_to(-s * 0.42, s * 0.30)
    c.curve_to(-s * 0.32, s * 0.20, -s * 0.36, -s * 0.05, -s * 0.30, -s * 0.22)
    c.curve_to(-s * 0.22, -s * 0.44, s * 0.22, -s * 0.44, s * 0.30, -s * 0.22)
    c.curve_to(s * 0.36, -s * 0.05, s * 0.32, s * 0.20, s * 0.42, s * 0.30)
    c.close_path(); c.fill()
    c.arc(0, s * 0.40, s * 0.11, 0, 2 * math.pi); c.fill()
    c.arc(0, -s * 0.44, s * 0.06, 0, 2 * math.pi); c.fill()
    c.restore()

def el(c, x, y, sc, al):
    """işaret eden el imleci; parmak ucu (x, y)"""
    if al <= 0: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    def yol():
        c.new_path(); c.move_to(-3.5, 14); c.line_to(-3.5, 3.5); c.arc(0, 3.5, 3.5, math.pi, 0); c.line_to(3.5, 11.5)
        c.arc(6.25, 12.5, 2.75, math.pi, 0); c.arc(11.5, 13.5, 2.5, math.pi, 0); c.arc(16.0, 15.5, 2.0, math.pi, 0)
        c.line_to(18, 22); c.curve_to(18, 28, 14, 31, 8, 31); c.line_to(3, 31); c.curve_to(-1, 31, -3, 29, -5, 26)
        c.line_to(-10.5, 19); c.curve_to(-12.5, 16.2, -8.6, 14.0, -6.4, 16.4); c.line_to(-3.5, 19.5); c.close_path()
    c.save(); c.translate(1.5, 2.5); yol(); c.set_source_rgba(0, 0, 0, 0.35 * al); c.fill(); c.restore()
    yol(); c.set_source_rgba(1, 1, 1, al); c.fill_preserve()
    c.set_source_rgba(0.08, 0.08, 0.1, al); c.set_line_width(1.5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.set_line_width(1.0)
    for xx, y1 in ((3.5, 14.5), (9.0, 15.5), (14.0, 17.5)):
        c.move_to(xx, y1); c.line_to(xx, y1 + 4); c.stroke()
    c.restore()

def kare(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    ap = ease(t / 0.45); kap = ease((t - 4.65) / 0.55)
    if ap <= 0 or kap >= 1: return s
    fs = 19 * S; ph = 46 * S; r = ph / 2
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(fs)
    t1, t2 = 'Abone ol', 'Abone olundu'
    w1 = (40 + 18) * S + c.text_extents(t1)[4]; w2 = (40 + 18) * S + c.text_extents(t2)[4]
    dur = ease((t - (TIK + 0.02)) / 0.18)            # 0 kırmızı → 1 gri
    pw = lerp(w1, w2, ease((t - (TIK + 0.02)) / 0.35))
    bas = 1 - 0.08 * math.sin(math.pi * (t - (TIK - 0.08)) / 0.33) if TIK - 0.08 < t < TIK + 0.25 else 1
    dy = -(1 - ap) * 16 - kap * 16; al = ap * (1 - kap)
    cy = PY + ph / 2
    c.save(); c.rectangle(0, PY - 5, W, H); c.clip()      # logonun altından çıkar, oraya geri girer
    c.translate(CX, cy + dy); c.scale(bas, bas)
    px, py = -pw / 2, -ph / 2
    def hap(x, y, w, h):
        c.new_path(); c.arc(x + r, y + r, r, math.pi / 2, 3 * math.pi / 2); c.arc(x + w - r, y + r, r, -math.pi / 2, math.pi / 2); c.close_path()
    for i, a in ((5, 0.10), (2.5, 0.16)):
        c.save(); c.translate(0, 2.5); hap(px - i / 2, py - i / 2, pw + i, ph + i); c.set_source_rgba(0, 0, 0, a * al); c.fill(); c.restore()
    g = cairo.LinearGradient(0, py, 0, py + ph)
    g.add_color_stop_rgba(0, *renk(KIR1, GRI1, dur), al); g.add_color_stop_rgba(1, *renk(KIR2, GRI2, dur), al)
    hap(px, py, pw, ph); c.set_source(g); c.fill_preserve()
    c.set_source_rgba(1, 0.86, 0.55, 0.55 * al * (1 - 0.6 * dur)); c.set_line_width(1.0); c.stroke()
    k = (t - 0.55) / 0.8                               # parıltı geçişi
    if 0 < k < 1 and dur == 0:
        hap(px, py, pw, ph); c.save(); c.clip()
        sx = px - 40 + (pw + 80) * k
        lg = cairo.LinearGradient(sx - 26, 0, sx + 26, 0)
        lg.add_color_stop_rgba(0, 1, 1, 1, 0); lg.add_color_stop_rgba(0.5, 1, 1, 1, 0.40 * al); lg.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(lg); c.paint(); c.restore()
    aci = 0
    for t0 in (TIK + 0.25, TIK + 1.35):               # abone olunca zil sallanır
        u = t - t0
        if 0 < u < 0.8: aci = 0.5 * math.sin(u * 2 * math.pi * 3.4) * (1 - u / 0.8)
    zil(c, px + 21 * S, 1 * S, 22 * S, aci, al)
    tx = px + 40 * S; ty = fs * 0.36
    c.set_source_rgba(1, 1, 1, al * (1 - dur)); c.move_to(tx, ty); c.show_text(t1)
    c.set_source_rgba(1, 1, 1, al * dur); c.move_to(tx, ty); c.show_text(t2)
    c.restore()
    # el işareti: sağ alttan gelir, basar, çekilir
    hx, hy = CX + 18, cy + 2
    if 0.55 < t < 3.2:
        u = ease((t - 0.55) / 1.15); v = ease((t - 2.55) / 0.6)
        x0, y0 = W - 30, H + 20
        ex = lerp(lerp(x0, hx, u), W - 10, v); ey = lerp(lerp(y0, hy, u), H + 10, v)
        ea = ease((t - 0.55) / 0.25) * (1 - ease((t - 2.75) / 0.4))
        esc = 1.05 if TIK - 0.08 < t < TIK + 0.07 else 1.2
        if TIK < t < TIK + 0.5:                        # basma halkası
            q = (t - TIK) / 0.5
            c.set_source_rgba(1, 1, 1, 0.55 * (1 - q)); c.set_line_width(2.0)
            c.arc(hx, hy, 6 + 22 * ease(q), 0, 2 * math.pi); c.stroke()
        el(c, ex, ey, esc, ea)
    return s

def tik_sesi(sr=48000):
    """fare tıklaması: bas + bırak; kısa ve yumuşak"""
    n = int(0.16 * sr); y = np.zeros(n, np.float32); rng = np.random.default_rng(7)
    for t0, g, f in ((0.0, 1.0, 3300.0), (0.075, 0.6, 3900.0)):
        i = int(t0 * sr); m = int(0.025 * sr); tt = np.arange(m) / sr
        gur = np.diff(rng.standard_normal(m + 1)).astype(np.float32) * np.exp(-tt / 0.0009)
        cin = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.0028)
        alt = np.sin(2 * np.pi * 900 * tt) * np.exp(-tt / 0.004) * 0.5
        y[i:i + m] += g * (0.35 * gur + 0.55 * cin + alt)
    y *= 0.16 / np.abs(y).max()                      # tepe ≈ -16 dBFS
    return np.stack([y, y * 0.7], 1).astype(np.float32)   # rozet solda: ses biraz soldan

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
