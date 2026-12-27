# Âfâkta Âyetler tanıtım short'u (1080x1920). Kullanım: AFAK_DIR=... python3 kisa.py kare t.. | video cikti.mp4   (ayarlar: AFAK_DIR/kisa.json)
import sys, os, json, math, subprocess
_a = sys.argv[1:]; sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, cairocffi as cairo
from ortak import LOGO, ease
W, H, FPS, SR = 1080, 1920, 30, 48000
D = os.environ['AFAK_DIR']; K = json.load(open(D + '/kisa.json'))
ALTIN, BEYAZ, KIR = (1, .84, .45), (1, 1, 1), (.93, .07, .07)
# zaman çizelgesi: parçalar = kayıt bölümleri ve kartlar sırayla
SAHNE, SES, YAZI = [], [], []; t = 0.0
for p in K['parcalar']:
    if p['tur'] == 'okuma':
        a, b = p['kayit']; SES.append((t, a, b))
        for i, s in enumerate(p['ayetler']):
            s0 = t + (s['bas'] - a if i else 0); s1 = t + (p['ayetler'][i + 1]['bas'] - a if i + 1 < len(p['ayetler']) else b - a)
            SAHNE.append((s0, s1, s)); YAZI.append((s0, s1, s))
        t += b - a
    else:
        SAHNE.append((t, t + p['sure'], p)); YAZI.append((t, t + p['sure'], p)); SES.append((t, None, p['sure'])); t += p['sure']
KAPAK = 0.5; ANA = t; TOPLAM = t + KAPAK
XF = 0.45
BUYUK = K.get('tarz') == 'buyuk'      # büyük harf (Bebas Neue), ortada, okuyuşla parça parça
ANA_YAZI = 'Bebas Neue' if BUYUK else 'Lora'
def bharf(m): return m.replace('i', 'İ').replace('ı', 'I').upper()
def yol(c, s, b, aile='Lora', kalin=True):
    c.select_font_face(aile, 0, cairo.FONT_WEIGHT_BOLD if kalin and aile != 'Bebas Neue' else 0); c.set_font_size(b); return c.text_extents(s)[4]
def satirlar(c, m, b, gen, aile):
    def bol(g):
        o, cur = [], []
        for w in m.split():
            if cur and yol(c, ' '.join(cur + [w]).replace('*', ''), b, aile) > g: o.append(cur); cur = [w]
            else: cur.append(w)
        return o + [cur]
    ilk = bol(gen); en = ilk
    for g in range(gen - 30, gen // 2, -30):
        d = bol(g)
        if len(d) > len(ilk): break
        en = d
    return en
def metin(c, m, y, b, renk=BEYAZ, aile=ANA_YAZI, gen=880):
    """m içinde *yıldızlı* kelimeler altın; y: bloğun ortası"""
    if aile == 'Bebas Neue': m = bharf(m)
    L = satirlar(c, m, b, gen, aile); ara = b * (1.03 if aile == 'Bebas Neue' else 1.24); y0 = y - (len(L) - 1) * ara / 2 + b * .33
    for gecis in range(3):
        for i, l in enumerate(L):
            x = W / 2 - yol(c, ' '.join(l).replace('*', ''), b, aile) / 2; yy = y0 + i * ara
            for w in l:
                ww = w.replace('*', ''); alt = '*' in w or renk == ALTIN
                c.new_path()
                if gecis == 0: c.move_to(x, yy + 4); c.text_path(ww); c.set_source_rgba(0, 0, 0, .30); c.set_line_width(b * .42); c.set_line_join(1); c.stroke()
                elif gecis == 1: c.move_to(x, yy + 4); c.text_path(ww); c.set_source_rgba(0, 0, 0, .75); c.set_line_width(b * .13); c.set_line_join(1); c.stroke()
                else:
                    c.move_to(x, yy); c.text_path(ww)
                    if ww.replace('İ', 'i').replace('I', 'ı').lower().startswith(('allah', 'rab', 'rahmân')): c.set_source_rgb(*KIR)
                    elif alt:
                        g = cairo.LinearGradient(0, yy - b * .8, 0, yy + b * .15)
                        for k, r in ((0, (1, .97, .82)), (.5, (1, .83, .42)), (1, (.9, .64, .24))): g.add_color_stop_rgb(k, *r)
                        c.set_source(g)
                    else: c.set_source_rgb(*BEYAZ)
                    c.fill()
                x += c.text_extents(ww + ' x')[4] - c.text_extents('x')[4]
def katman(ciz):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ciz(cairo.Context(s)); s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).copy(); ys = np.where(a[..., 3].any(1))[0]
    return (0, a[:1]) if not len(ys) else (int(ys[0]), a[ys[0]:ys[-1] + 1])
def ust(c):
    k = 96 / LOGO.get_width(); g = yol(c, 'Âfâkta Âyetler', 36, 'Poppins'); x = W / 2 - (96 + 18 + g) / 2
    c.save(); c.translate(x, 172); c.scale(k, k); c.set_source_surface(LOGO); c.paint(); c.restore()
    for r, dy in (((0, 0, 0), 3), (ALTIN, 0)):
        c.move_to(x + 114, 232 + dy); c.text_path('Âfâkta Âyetler'); c.set_source_rgb(*r)
        if dy: c.set_line_width(6); c.stroke()
        else: c.fill()
def ok_isareti(c, x, y):
    c.set_line_cap(1); c.set_line_join(1)
    for r, lw in (((0, 0, 0), 22), (ALTIN, 12)):
        c.set_source_rgb(*r); c.set_line_width(lw)
        c.move_to(x, y - 50); c.line_to(x, y + 45); c.move_to(x - 34, y + 12); c.line_to(x, y + 47); c.line_to(x + 34, y + 12); c.stroke()
UST = katman(ust); OK = katman(lambda c: ok_isareti(c, W / 2, 1385))
KAT = []       # (başlangıç, bitiş, katman)
for a, b, s in YAZI:
    if 'ust' in s: KAT.append((a, b, katman(lambda c: metin(c, s['ust'], s.get('uy', 960), 46, ALTIN, 'Poppins'))))
    if 'meal' in s: KAT.append((a, b, katman(lambda c: metin(c, s['meal'], 1190, 88))))
    P_ = s.get('parca', [])
    for j, (m, pt) in enumerate(P_):
        KAT.append((a + pt, a + P_[j + 1][1] if j + 1 < len(P_) else b, katman(lambda c: metin(c, m, 960, K.get('boy', 176)))))
    for z in s.get('yazilar', []):
        KAT.append((a + z['t0'], a + z.get('t1', b - a), katman(lambda c: metin(c, z['m'], z['y'], z['b'], ALTIN if z.get('altin') else BEYAZ, z.get('aile', ANA_YAZI)))))
KPK = katman(lambda c: [metin(c, z['m'], z['y'], z['b'], ALTIN if z.get('altin') else BEYAZ, z.get('aile', ANA_YAZI)) for z in K['kapak']['yazilar']])
def bindir(im, kat, al, dy=0):
    y0, a = kat; y0 += dy
    if al <= 0.004: return
    r = im[y0:y0 + len(a)]; ters = cv2.merge([255 - cv2.convertScaleAbs(a[..., 3], alpha=al)] * 3)
    cv2.add(cv2.multiply(r, ters, scale=1 / 255), cv2.convertScaleAbs(a[..., :3], alpha=al), dst=r)
# karartma maskesi
yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None]
m = 0.86 - .30 * np.exp(-((yy - (.5 if BUYUK else .62)) / .13) ** 2) - .35 * np.clip((yy - .74) / .26, 0, 1) - .30 * np.clip((.16 - yy) / .16, 0, 1); m = m * (1 - .22 * xx ** 2 * (0.4 + yy * .6))
MASKE = cv2.merge([(np.clip(m, 0, 1) * 255).astype(np.uint8)] * 3)
GREN = [cv2.merge([cv2.resize(np.random.default_rng(i).integers(0, 11, (H // 2, W // 2), np.uint8), (W, H))] * 3) for i in range(4)]
class Klip:
    def __init__(s, sh, a, b):
        s.sh, s.a, s.b = sh, a, b; s.c = cv2.VideoCapture(sh['klip']); s.f = s.c.get(5); s.i = None; s.im = None; s.n = int(s.c.get(7))
    def al(s, t):
        hedef = min(s.n - 2, int((s.sh.get('kb', 0) + (t - s.a + XF) * s.sh.get('hiz', 1)) * s.f))
        if s.i is None: s.c.set(1, hedef); s.i = hedef - 1
        while s.i < hedef:
            ok = s.c.grab(); s.i += 1
            if ok and s.i == hedef: s.im = s.c.retrieve()[1]
        k = min(1, max(0, (t - s.a) / (s.b - s.a))); h, w = s.im.shape[:2]
        z = s.sh.get('z0', 1.0) + (s.sh.get('z1', 1.12) - s.sh.get('z0', 1.0)) * k; olc = H / h * z
        cx = s.sh['cx'][0] + (s.sh['cx'][1] - s.sh['cx'][0]) * k; gx = W / olc / 2
        px = min(max(cx * w, gx), w - gx); py = min(max(.5 * h, H / olc / 2), h - H / olc / 2)
        M = np.float32([[olc, 0, W / 2 - px * olc], [0, olc, H / 2 - py * olc]])
        return cv2.warpAffine(s.im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
KL = [Klip(s, a, b) for a, b, s in SAHNE]
def kare(t):
    if t >= ANA:
        c = cv2.VideoCapture(K['kapak']['klip']); c.set(0, K['kapak']['kb'] * 1000); q = Klip.__new__(Klip); q.sh = dict(cx=[K['kapak']['cx']] * 2, z0=1, z1=1); q.a, q.b, q.i, q.im = 0, 1, 10 ** 9, c.read()[1]; q.n, q.f = 10 ** 9, 0
        im = q.al(0); im = cv2.multiply(im, MASKE, scale=1 / 255); bindir(im, UST, 1); bindir(im, KPK, 1); return im
    i = max(j for j, x in enumerate(SAHNE) if x[0] <= t + 1e-6); im = KL[i].al(t)
    if i and t < SAHNE[i][0] + XF / 2: k = .5 + (t - SAHNE[i][0]) / XF; im = cv2.addWeighted(im, k, KL[i - 1].al(t), 1 - k, 0)
    elif i + 1 < len(SAHNE) and t > SAHNE[i][1] - XF / 2: k = .5 + (SAHNE[i][1] - t) / XF; im = cv2.addWeighted(im, k, KL[i + 1].al(t), 1 - k, 0)
    im = cv2.multiply(im, MASKE, scale=1 / 255); im = cv2.add(im, GREN[int(t * FPS) % 4])
    bindir(im, UST, 1)
    for a, b, kat in KAT:
        if a - .01 <= t < b:
            g = 1 if a < .01 else ease((t - a) / .3); bindir(im, kat, min(g, 1 if b >= ANA - .01 else ease((b - t) / .22)), int(26 * (1 - g)))
    if t > ANA - K['ok_son']: bindir(im, OK, ease((t - ANA + K['ok_son']) / .4), int(14 * math.sin((t - ANA) * 5)))
    return im
def ses():
    n = int(TOPLAM * SR); y = np.zeros((n, 2), np.float32)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', D + '/ses.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    q = np.frombuffer(raw, np.float32).reshape(-1, 2)
    wh = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.dirname(os.path.abspath(__file__)) + '/../sesler/whoosh.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); wh = wh / abs(wh).max()
    for z, a, b in SES:
        i = int(z * SR)
        if a is not None:
            s = q[int((a + 2.5) * SR):int((b + 2.5) * SR)].copy(); f = int(.05 * SR); g = int(.22 * SR); s[:f] *= np.linspace(0, 1, f)[:, None]; s[-g:] *= np.linspace(1, 0, g)[:, None]; y[i:i + len(s)] += s
        else:       # kart: alçak vuruş + yumuşak tını (okuyuşla üst üste gelmez)
            m = min(n - i, int(b * SR)); x = np.arange(m) / SR; f = min(m, int(.35 * SR)); zarf = np.ones(m); zarf[-f:] = np.linspace(1, 0, f)
            v = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-x * 3) + 38) / SR) * np.exp(-x * 2) * .42
            for fr, gg in ((110, .05), (164.81, .04), (220, .03)): v = v + gg * np.sin(2 * np.pi * fr * x) * np.minimum(1, x / .5)
            for fr, gg in ((587.33, .07), (880, .04)): v = v + gg * np.sin(2 * np.pi * fr * x) * np.exp(-x * 1.6)
            k = min(m, len(wh)); v[:k] += .13 * wh[:k]; y[i:i + m] += (0.5 * v * zarf)[:, None].astype(np.float32)   # kart sesi okuyuşun altında (ses standardı)
    y = np.clip(y, -.7, .7); open(D + '/kisa.f32', 'wb').write(y.tobytes())   # tepe ≤ -3 dB
def video(cik):
    ses(); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', D + '/kisa.f32',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', cik], stdin=subprocess.PIPE)
    kp = None
    for i in range(int(TOPLAM * FPS)):
        t = i / FPS
        if t >= ANA: kp = kare(t) if kp is None else kp; p.stdin.write(kp.tobytes())
        else: p.stdin.write(kare(t).tobytes())
    p.stdin.close(); p.wait(); print('sure', TOPLAM)
if __name__ == '__main__':
    print('toplam', round(TOPLAM, 2), [round(x[0], 2) for x in SAHNE])
    if _a[0] == 'kare':
        for v in _a[1:]: cv2.imwrite(f'{D}/kare/s_{float(v):05.2f}.jpg', kare(float(v)))
    else: video(_a[1])
