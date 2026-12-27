# "Âfâkta Âyetler" serisi: kanal açılışı (ident) ve kapanışı + son birleştirme
# Kullanım: python3 marka.py acilis | kapanis | birlestir <ana_video.mp4> <ana_ses.wav> <kesim_sn> <cikti.mp4>
import sys, os, math, random, subprocess
import numpy as np
import cairocffi as cairo
_arg = sys.argv[1:]; sys.argv = ['x']
D = os.environ.get('AFAK_MARKA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'))
os.makedirs(D, exist_ok=True)
W, H, FPS, SR = 1920, 1080, 30, 48000
SERI = 'Âfâkta Âyetler'
KANAL = 'Hikmetin Dönüşü'
AYET = '“Onlara âfâkta ve kendi nefislerinde âyetlerimizi göstereceğiz.”'
AYET_REF = 'Fussilet Sûresi, 53'
WHOOSH = os.environ.get('AFAK_WHOOSH', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sesler', 'whoosh.mp3'))
LOGO_YOL = os.environ.get('AFAK_LOGO', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logo', 'logo.png'))
LOGO = cairo.ImageSurface.create_from_png(LOGO_YOL)
ACILIS_SN, KAPANIS_SN = 6.0, 9.0
ALTIN = (1.0, 0.84, 0.45)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ease((t - a) / (b - a))
def font(c, b, kalin=True, serif=True, italik=False):
    c.select_font_face('Lora' if serif else 'Poppins', cairo.FONT_SLANT_ITALIC if italik else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if kalin else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(b)
def yazi(c, s, x, y, b, renk, al, serif=True, kalin=True, italik=False, isilti=0.0):
    if al <= 0.01: return
    font(c, b, kalin, serif, italik); e = c.text_extents(s); x0 = x - e[4] / 2
    if isilti:
        for lw, ga in ((24, 0.06), (12, 0.10)):
            c.move_to(x0, y); c.text_path(s); c.set_source_rgba(renk[0], renk[1], renk[2], ga * al * isilti); c.set_line_width(lw)
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(x0, y); c.set_source_rgba(renk[0], renk[1], renk[2], al); c.show_text(s)

def arka_plan(c, parlak=1.0):
    g = cairo.RadialGradient(W / 2, H / 2 - 40, 50, W / 2, H / 2, W * 0.7)
    g.add_color_stop_rgb(0, 0.06 * parlak, 0.10 * parlak, 0.15 * parlak); g.add_color_stop_rgb(1, 0.005, 0.01, 0.02)
    c.set_source(g); c.paint()

random.seed(11)
PAR = [dict(x=random.uniform(-200, W + 200), y=random.uniform(-150, H + 150), a=random.uniform(0, 2 * math.pi),
            r=random.uniform(1.2, 3.4), hiz=random.uniform(0.6, 1.4), faz=random.uniform(0, 6.28),
            hedef=random.uniform(0, 2 * math.pi), hr=random.uniform(170, 200)) for _ in range(260)]
LX, LY, LR = W / 2, 410, 150          # logo merkezi ve yarıçapı

def parcaciklar(c, t, topla, dagil, al):
    """topla: 0→1 zerreler logonun çevresinde halkaya toplanır; dagil: 0→1 halkadan dışarı süzülür"""
    for p in PAR:
        sx = p['x'] + 25 * math.sin(t * 0.4 * p['hiz'] + p['faz']); sy = p['y'] - 18 * t * p['hiz']
        hx = LX + p['hr'] * math.cos(p['hedef'] + t * 0.25); hy = LY + p['hr'] * math.sin(p['hedef'] + t * 0.25)
        k = ease(topla)
        x = sx + (hx - sx) * k; y = sy + (hy - sy) * k
        if dagil > 0:
            d = ease(dagil) * (220 + 160 * p['hiz'])
            x += math.cos(p['hedef']) * d; y += math.sin(p['hedef']) * d - 60 * dagil
        tw = 0.55 + 0.45 * math.sin(t * 3 * p['hiz'] + p['faz'])
        a = al * tw * (1 - 0.7 * ease(dagil))
        if a <= 0.01: continue
        c.set_source_rgba(1, 0.8, 0.4, 0.12 * a); c.arc(x, y, p['r'] * 4, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 0.9, 0.6, 0.9 * a); c.arc(x, y, p['r'], 0, 2 * math.pi); c.fill()

def logo_ciz(c, t, al, isik_k=None, boyut=LR * 2):
    if al <= 0.01: return
    # hale
    g = cairo.RadialGradient(LX, LY, boyut * 0.3, LX, LY, boyut * 1.1)
    g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.28 * al); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    c.set_source(g); c.arc(LX, LY, boyut * 1.1, 0, 2 * math.pi); c.fill()
    sc = boyut / LOGO.get_width()
    c.save(); c.translate(LX - boyut / 2, LY - boyut / 2); c.scale(sc, sc); c.set_source_surface(LOGO, 0, 0); c.paint_with_alpha(al); c.restore()
    if isik_k is not None and 0 < isik_k < 1:        # logonun üstünden geçen ışık
        c.save(); c.arc(LX, LY, boyut / 2 - 2, 0, 2 * math.pi); c.clip()
        x0 = LX - boyut + 2 * boyut * ease(isik_k)
        g = cairo.LinearGradient(x0 - 70, LY - boyut, x0 + 70, LY + boyut)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 0.97, 0.85, 0.55 * al * math.sin(math.pi * isik_k)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.paint(); c.restore()

def acilis_kare(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    arka_plan(c, 0.6 + 0.4 * seg(t, 0, 2.5))
    son = 1 - seg(t, 5.3, 6.0)
    parcaciklar(c, t, seg(t, 0.4, 2.4), seg(t, 2.6, 5.5), seg(t, 0.0, 0.6) * son)
    logo_ciz(c, t, seg(t, 2.1, 2.9) * son, isik_k=(t - 3.0) / 0.9)
    yazi(c, SERI, W / 2, 690, 84, ALTIN, seg(t, 3.1, 3.8) * son, isilti=1.0)
    yazi(c, KANAL, W / 2, 750, 30, (1, 1, 1), 0.85 * seg(t, 3.5, 4.1) * son, serif=False, kalin=False)
    yazi(c, AYET, W / 2, 880, 30, (1, 1, 1), 0.8 * seg(t, 3.9, 4.5) * son, kalin=False, italik=True)
    yazi(c, AYET_REF, W / 2, 922, 22, ALTIN, 0.8 * seg(t, 4.1, 4.7) * son, serif=False, kalin=False)
    return s

def kapanis_kare(t, dis_al=1.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    arka_plan(c, 1.0)
    son = 1 - seg(t, KAPANIS_SN - 1.2, KAPANIS_SN)
    parcaciklar(c, t + 3.0, 1.0 - seg(t, 0, 1.5) * 0.0, 0.15 + 0.25 * seg(t, 0, KAPANIS_SN), seg(t, 0.2, 1.2) * son)
    yazi(c, 'Sadakallâhü’l-azîm', W / 2, 700, 76, (1, 1, 1), seg(t, 0.5, 1.4) * son, isilti=0.6)
    logo_ciz(c, t, seg(t, 1.2, 2.0) * son, isik_k=(t - 2.0) / 0.9, boyut=240)
    yazi(c, SERI + '  ·  ' + KANAL, W / 2, 790, 28, ALTIN, 0.9 * seg(t, 2.0, 2.7) * son, serif=False, kalin=False)
    return s

def kaydet_video(fonk, sure, ad):
    tmp = ad[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '30', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(sure * FPS))):
        s = fonk(i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait(); os.replace(tmp, ad)

# ---------------------------------------------------------------- sesler (sentez)
def can(f, uz=2.5, g=1.0):
    n = int(uz * SR); x = np.arange(n) / SR
    return g * np.minimum(1, x / 0.006) * sum(a * np.sin(2 * np.pi * f * k * x) * np.exp(-x / d) for k, a, d in [(1, 1, 0.9), (2.0, 0.35, 0.5), (2.76, 0.22, 0.35), (5.4, 0.06, 0.15)])
def ped(uz, notalar, g=1.0, atak=1.5, birak=2.0):
    n = int(uz * SR); x = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * x + 0.3 * np.sin(2 * np.pi * 0.2 * x)) + 0.25 * np.sin(4 * np.pi * f * x) for f in notalar)
    zarf = np.minimum(1, x / atak) * np.minimum(1, np.maximum(0, (uz - x) / birak))
    return g * y * zarf / len(notalar)
def oku(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def yaz_ses(y, ad):
    y = np.clip(np.stack([y, y], 1) if y.ndim == 1 else y, -1, 1).astype(np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', ad], input=y.tobytes(), check=True)
def acilis_ses():
    n = int(ACILIS_SN * SR); y = np.zeros(n)
    y += ped(ACILIS_SN, [73.42, 110.0, 146.83], 0.10, atak=2.0, birak=1.2)
    wh = oku(WHOOSH); wh /= np.abs(wh).max(); tepe = int(np.argmax(np.abs(wh)))
    i = max(0, int(2.3 * SR) - tepe); j = min(n, i + len(wh)); y[i:j] += 0.22 * wh[:j - i]
    for z, f, g in ((2.35, 587.33, 0.10), (2.35, 880.0, 0.05), (3.15, 1174.7, 0.04)):
        c_ = can(f, 3.0, g); i = int(z * SR); y[i:i + len(c_)] += c_[:n - i]
    return y
def kapanis_ses():
    # geçici: yumuşak ped + çan (30 Aralık'ta ElevenLabs veda müziğiyle değişecek)
    n = int(KAPANIS_SN * SR); y = np.zeros(n)
    y += ped(KAPANIS_SN, [73.42, 110.0, 164.81, 220.0], 0.09, atak=1.5, birak=2.5)
    for z, f, g in ((1.3, 659.26, 0.07), (2.1, 880.0, 0.05)):
        c_ = can(f, 3.5, g); i = int(z * SR); y[i:i + len(c_)] += c_[:n - i]
    return y

def birlestir(ana_v, ana_s, kesim, cikti, muzik=None):
    """açılış + ana video (kesim sn'ye kadar) + kapanış; geçişler xfade ile"""
    X1, X2 = 0.6, 1.0
    t2 = ACILIS_SN - X1; t3 = t2 + kesim - X2; top = t3 + KAPANIS_SN
    # "Abone ol" rozeti: ABONE="15,280,530" (ana videodaki saniyeler), ekranın ortasına
    abone = [float(x) for x in os.environ.get('ABONE', '').split(',') if x.strip()]
    ek_g = []; ozet = f'[1:v]trim=0:{kesim:.3f},setpts=PTS-STARTPTS,fps={FPS},settb=AVTB,format=yuv420p'
    if abone:
        import abone as _ab
        ozet += '[an0];'
        for i, ts in enumerate(abone):
            ek_g += ['-itsoffset', f'{ts:.3f}', '-i', D + '/abone.mov']
            ozet += f'[an{i}][{4 + i}:v]overlay={_ab.X}:{_ab.Y}:eof_action=pass[an{i + 1}];'
        ozet += f'[an{len(abone)}]format=yuv420p'
    fc = (f'[0:v]fps={FPS},settb=AVTB,format=yuv420p[ac];'
          f'{ozet}[ana];'
          f'[2:v]fps={FPS},settb=AVTB,format=yuv420p[kp];'
          f'[ac][ana]xfade=transition=fade:duration={X1}:offset={t2:.3f}[a1];'
          f'[a1][kp]xfade=transition=fade:duration={X2}:offset={t3:.3f},format=yuv420p[v]')
    # ses
    n = int(round(top * SR)) + SR; y = np.zeros((n, 2), np.float32)
    def koy(z, s):
        i = int(round(z * SR)); j = min(n, i + len(s)); y[i:j] += s[:j - i]
    def st(f):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    import ses_standart                         # efektler okuyuşun en az 6 dB altında (≈ -26 LUFS)
    koy(0, st(D + '/acilis.wav') * ses_standart.efekt_kazanc(D + '/acilis.wav'))
    a = st(ana_s)[:int(kesim * SR)]; r = int(0.7 * SR); a[-r:] *= np.linspace(1, 0, r)[:, None]
    koy(t2, a)
    if abone:                                   # el basınca tık sesi (âyet arasındaki sessiz boşluğa denk gelir)
        for ts in abone: koy(t2 + ts + _ab.TIK - 0.02, _ab.tik_sesi(SR))
    kf = muzik or (D + '/kapanis.wav'); koy(t3, st(kf) * ses_standart.efekt_kazanc(kf))
    y = y[:int(top * SR)]
    yaz_ses(y, D + '/son_ses.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + '/acilis.mp4', '-i', ana_v, '-i', D + '/kapanis.mp4', '-i', D + '/son_ses.wav', *ek_g,
                    '-filter_complex', fc, '-map', '[v]', '-map', '3:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', cikti + '.tmp.mp4'], check=True)
    os.replace(cikti + '.tmp.mp4', cikti)
    print('ana videodaki 0. sn, son videoda', t2, 'sn; toplam', top)
    ses_standart.kontrol(cikti, t2 + 0.5, t3)   # okuyuş bölümü -20 ± 1 LUFS, tepe ≤ -3 dB değilse hata

# ======================================================================= v2: daha sinematik açılış/kapanış
import numpy as _np
ACILIS_SN = 6.5
def _gren_yap(n=4):
    out = []
    for k in range(n):
        g = (_np.random.default_rng(k).normal(128, 40, (H // 2, W // 2))).clip(0, 255).astype(_np.uint8)
        a = _np.zeros((H // 2, W // 2, 4), _np.uint8); a[..., 0] = a[..., 1] = a[..., 2] = g; a[..., 3] = 255
        buf = bytearray(a.tobytes()); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W // 2, H // 2); out.append((s, buf))
    return out
_GREN = _gren_yap()
def gren(c, t, al=0.05):
    s, _ = _GREN[int(t * FPS) % len(_GREN)]
    c.save(); c.scale(2, 2); c.set_source_surface(s, 0, 0); c.paint_with_alpha(al); c.restore()
def isinlar(c, t, al):
    """üstten süzülen yumuşak ışık huzmeleri"""
    if al <= 0.01: return
    ox, oy = W / 2, -160
    for i in range(9):
        a0 = math.pi / 2 + (i - 4) * 0.16 + 0.04 * math.sin(t * 0.5 + i)
        gen = 0.035 + 0.02 * math.sin(i * 1.7)
        c.move_to(ox, oy)
        c.line_to(ox + 2200 * math.cos(a0 - gen), oy + 2200 * math.sin(a0 - gen))
        c.line_to(ox + 2200 * math.cos(a0 + gen), oy + 2200 * math.sin(a0 + gen)); c.close_path()
        g = cairo.RadialGradient(ox, oy, 0, ox, oy, 1300)
        g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.10 * al * (0.6 + 0.4 * math.sin(t * 0.8 + i * 2))); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
        c.set_source(g); c.fill()
def yildiz_desen(c, cx, cy, r, k, don, al):
    """8 köşeli yıldız (iki iç içe kare) + dış halka; k: 0→1 çizim ilerlemesi"""
    if al <= 0.01 or k <= 0: return
    c.save(); c.translate(cx, cy); c.rotate(don)
    yollar = []
    for kare_aci in (0, math.pi / 4):
        p = [(r * math.cos(kare_aci + math.pi / 4 + j * math.pi / 2), r * math.sin(kare_aci + math.pi / 4 + j * math.pi / 2)) for j in range(5)]
        yollar.append(p)
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgba(0, 1, 0.92, 0.65, 0.85 * al); g.add_color_stop_rgba(0.5, 0.85, 0.62, 0.25, 0.85 * al); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0.85 * al)
    yollar = []   # yıldız çizgileri kaldırıldı; sadece halkalar çizilir
    for p in yollar:
        top = 4; kk = k * top; c.move_to(*p[0]); son = p[0]
        for j in range(4):
            f = max(0.0, min(1.0, kk - j))
            if f <= 0: break
            x = p[j][0] + (p[j + 1][0] - p[j][0]) * f; y = p[j][1] + (p[j + 1][1] - p[j][1]) * f
            c.line_to(x, y); son = (x, y)
        c.set_source(g); c.set_line_width(2.2); c.stroke()
        if k < 1:   # parlayan uç
            gg = cairo.RadialGradient(son[0], son[1], 0, son[0], son[1], 18)
            gg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.9 * al); gg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
            c.set_source(gg); c.arc(son[0], son[1], 18, 0, 2 * math.pi); c.fill()
    # dış ince halkalar
    c.set_source(g); c.set_line_width(1.6)
    c.arc(0, 0, r * 1.0, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.stroke()
    c.set_source(g); c.set_line_width(1.0)
    c.arc(0, 0, r * 1.09, math.pi / 2, math.pi / 2 + 2 * math.pi * k); c.stroke()
    if k < 1:
        for a_, rr in ((-math.pi / 2 + 2 * math.pi * k, r * 1.0), (math.pi / 2 + 2 * math.pi * k, r * 1.09)):
            px, py = rr * math.cos(a_), rr * math.sin(a_)
            gg = cairo.RadialGradient(px, py, 0, px, py, 16); gg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.9 * al); gg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
            c.set_source(gg); c.arc(px, py, 16, 0, 2 * math.pi); c.fill()
    c.restore()
random.seed(5)
BOKEH = [dict(x=random.uniform(0, W), y=random.uniform(0, H), r=random.uniform(18, 70), h=random.uniform(-0.6, 0.6),
              v=random.uniform(4, 14), faz=random.uniform(0, 6.28), on=random.random() < 0.35) for _ in range(26)]
def bokeh(c, t, al, on_plan):
    for b in BOKEH:
        if b['on'] != on_plan: continue
        x = b['x'] + b['h'] * 30 * t; y = b['y'] - b['v'] * t
        r = b['r'] * (1.6 if on_plan else 1.0); a = al * (0.07 if on_plan else 0.11) * (0.7 + 0.3 * math.sin(t + b['faz']))
        g = cairo.RadialGradient(x, y, r * 0.2, x, y, r)
        g.add_color_stop_rgba(0, 1, 0.82, 0.5, a); g.add_color_stop_rgba(0.75, 1, 0.82, 0.5, a * 0.8); g.add_color_stop_rgba(1, 1, 0.82, 0.5, 0)
        c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
def metal_yazi(c, s, x, y, b, al, aralik=0.0, serif=True, kalin=True):
    """altın metal dolgulu, harf aralığı canlandırılabilen yazı"""
    if al <= 0.01: return
    font(c, b, kalin, serif)
    harfler = list(s); gen = [c.text_extents(h)[4] for h in harfler]
    top = sum(gen) + aralik * (len(harfler) - 1); x0 = x - top / 2
    c.new_path(); xx = x0
    for h, g_ in zip(harfler, gen):
        c.move_to(xx, y); c.text_path(h); xx += g_ + aralik
    yol = c.copy_path()
    c.set_source_rgba(1, 0.8, 0.4, 0.10 * al); c.set_line_width(18); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.append_path(yol); c.set_source_rgba(0, 0, 0, 0.5 * al); c.set_line_width(5); c.stroke()
    c.append_path(yol)
    g = cairo.LinearGradient(0, y - b * 0.8, 0, y + b * 0.15)
    g.add_color_stop_rgba(0, 1, 0.96, 0.8, al); g.add_color_stop_rgba(0.45, 0.98, 0.8, 0.42, al); g.add_color_stop_rgba(0.55, 0.78, 0.55, 0.2, al); g.add_color_stop_rgba(1, 0.98, 0.84, 0.5, al)
    c.set_source(g); c.fill()
def ince_baslik(c, s, x, y, b, al):
    if al <= 0.01: return
    font(c, b, False, False); e = c.text_extents(s)
    c.set_source_rgba(1, 1, 1, 0.85 * al); c.move_to(x - e[4] / 2, y); c.show_text(s)
    c.set_source_rgba(1, 0.82, 0.45, 0.8 * al); c.set_line_width(1.2)
    for yon in (-1, 1):
        xa = x + yon * (e[4] / 2 + 24); c.move_to(xa, y - b * 0.35); c.line_to(xa + yon * 90, y - b * 0.35); c.stroke()
        c.arc(xa + yon * 96, y - b * 0.35, 2.5, 0, 2 * math.pi); c.fill()

def acilis_kare(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    son = 1 - seg(t, 5.7, 6.5)
    arka_plan(c, 0.5 + 0.6 * seg(t, 0, 2.6))
    z = 1.06 - 0.06 * ease(t / ACILIS_SN)                  # yavaş kamera geri çekilmesi
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    isinlar(c, t, seg(t, 0.3, 2.5) * son)
    bokeh(c, t, seg(t, 0.0, 1.0) * son, False)
    yildiz_desen(c, LX, LY, 205, seg(t, 0.4, 2.4), 0.05 * t, seg(t, 0.3, 0.8) * son)
    parcaciklar(c, t, seg(t, 0.6, 2.4), seg(t, 2.6, 5.6), seg(t, 0.2, 0.8) * son * 0.8)
    pat = math.exp(-max(0, t - 2.45) * 3.0) * (t > 2.45)  # logo belirirken parlama
    if pat > 0.01:
        g = cairo.RadialGradient(LX, LY, 10, LX, LY, 520); g.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.55 * pat); g.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
        c.set_source(g); c.paint()
    lz = 0.86 + 0.14 * ease((t - 2.4) / 0.8)
    c.save(); c.translate(LX, LY); c.scale(lz, lz); c.translate(-LX, -LY)
    logo_ciz(c, t, seg(t, 2.4, 2.9) * son, isik_k=(t - 3.0) / 0.9)
    c.restore()
    metal_yazi(c, SERI, W / 2, 700, 88, seg(t, 3.0, 3.7) * son, aralik=6 + 26 * (1 - ease((t - 3.0) / 1.6)))
    ince_baslik(c, KANAL, W / 2, 760, 28, seg(t, 3.5, 4.1) * son)
    c.restore()
    yazi(c, AYET, W / 2, 900, 28, (1, 1, 1), 0.75 * seg(t, 4.0, 4.6) * son, kalin=False, italik=True)
    yazi(c, AYET_REF, W / 2, 940, 21, ALTIN, 0.75 * seg(t, 4.2, 4.8) * son, serif=False, kalin=False)
    gren(c, t)
    return s

def kapanis_kare(t, dis_al=1.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    son = 1 - seg(t, KAPANIS_SN - 1.4, KAPANIS_SN)
    arka_plan(c, 1.0)
    z = 1.0 + 0.04 * ease(t / KAPANIS_SN)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    isinlar(c, t + 4, seg(t, 0.3, 1.8) * son)
    bokeh(c, t + 4, seg(t, 0.2, 1.2) * son, False)
    yildiz_desen(c, LX, LY + 20, 175, seg(t, 0.8, 2.6), 0.05 * t, seg(t, 0.8, 1.2) * son)
    parcaciklar(c, t + 3.0, 1.0, 0.15 + 0.25 * seg(t, 0, KAPANIS_SN), seg(t, 0.2, 1.2) * son * 0.7)
    c.save(); c.translate(0, 20)
    logo_ciz(c, t, seg(t, 1.4, 2.1) * son, isik_k=(t - 2.2) / 0.9, boyut=230)
    c.restore()
    metal_yazi(c, 'Sadakallâhü’l-azîm', W / 2, 720, 78, seg(t, 0.5, 1.3) * son, aralik=2 + 14 * (1 - ease((t - 0.5) / 1.8)))
    ince_baslik(c, SERI + '  ·  ' + KANAL, W / 2, 785, 26, seg(t, 2.1, 2.8) * son)
    c.restore()
    gren(c, t)
    return s

def acilis_ses():
    n = int(ACILIS_SN * SR); x = _np.arange(n) / SR; y = _np.zeros(n)
    y += ped(ACILIS_SN, [55.0, 82.41, 110.0, 164.81], 0.11, atak=2.2, birak=1.4)
    # yükselen ton (riser): 0.4→2.4 sn, tonal, hışırtısız
    r = (x > 0.4) & (x < 2.45); fr = 220 + 660 * _np.clip((x - 0.4) / 2.05, 0, 1) ** 2
    y += r * 0.05 * _np.sin(2 * _np.pi * _np.cumsum(fr) / SR) * _np.clip((x - 0.4) / 2.05, 0, 1) ** 1.5
    # vuruş (alçak "boom") logo belirirken
    i0 = int(2.45 * SR); m = n - i0; xx = _np.arange(m) / SR
    boom = _np.sin(2 * _np.pi * _np.cumsum(70 * _np.exp(-xx * 3) + 38) / SR) * _np.exp(-xx * 2.2) * 0.32
    y[i0:] += boom
    wh = oku(WHOOSH); wh /= _np.abs(wh).max(); tepe = int(_np.argmax(_np.abs(wh)))
    i = max(0, int(2.4 * SR) - tepe); j = min(n, i + len(wh)); y[i:j] += 0.16 * wh[:j - i]
    for z_, f, g in ((2.45, 587.33, 0.08), (2.45, 880.0, 0.045), (2.47, 1318.5, 0.025), (3.05, 1174.7, 0.03), (3.6, 1760.0, 0.018)):
        c_ = can(f, 3.0, g); i = int(z_ * SR); y[i:i + len(c_)] += c_[:n - i]
    return y
def kapanis_ses():
    n = int(KAPANIS_SN * SR); y = _np.zeros(n)
    y += ped(KAPANIS_SN, [55.0, 82.41, 110.0, 138.59, 164.81], 0.10, atak=1.6, birak=2.8)
    for z_, f, g in ((0.6, 659.26, 0.05), (1.5, 880.0, 0.05), (1.52, 1318.5, 0.02), (2.3, 987.77, 0.03)):
        c_ = can(f, 4.0, g); i = int(z_ * SR); y[i:i + len(c_)] += c_[:n - i]
    return y

if __name__ == '__main__':
    k = _arg[0]
    if k == 'acilis':
        kaydet_video(acilis_kare, ACILIS_SN, D + '/acilis.mp4'); yaz_ses(acilis_ses(), D + '/acilis.wav')
    elif k == 'kapanis':
        kaydet_video(kapanis_kare, KAPANIS_SN, D + '/kapanis.mp4'); yaz_ses(kapanis_ses(), D + '/kapanis.wav')
    elif k == 'kare':
        for a in _arg[1:]:
            t = float(a); (acilis_kare(t) if t < 100 else kapanis_kare(t - 100)).write_to_png(f'{D}/k_{a}.png')
    elif k == 'birlestir':
        birlestir(_arg[1], _arg[2], float(_arg[3]), _arg[4])

