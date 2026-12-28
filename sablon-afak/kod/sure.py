# Âfâkta Âyetler — her sûre için genel manzaralı dinleme videosu (ayarlar AFAK_DIR/ayar.json içinde)
# Kullanım: python3 sure.py ses | arka | kare t.. | video bas son ad
import sys, os, json, math, subprocess
_arg = sys.argv[1:]; sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
from ortak import ease, lerp, seg, hexc, gor, yuv, LOGO
W, H, FPS = 1920, 1080, 30
D = os.environ.get('AFAK_DIR', '/home/claude/rahman')            # çalışma klasörü (ses, json, çıktılar)
_S1 = os.environ.get('AFAK_STOK1', '/home/claude/stok_rahman/cikti/')   # Pixabay klipleri (stok/istek.json ile indirilir)
_S2 = os.environ.get('AFAK_STOK2', '/home/claude/stok_ates/cikti/')
OFF = 2.5                      # baştaki başlık süresi
AYAR = json.load(open(D + '/ayar.json'))   # sûre adı, meal, sahneler, okuma sonu (örnek: ornek-veri/ayar_nebe.json)
SURE_AD, KARI = AYAR['sure_ad'], AYAR['kari']
SES_SON = AYAR['ses_son']      # kayıttan alınacak son an
BAS = [b + OFF for b in AYAR['ayet_bas']]; N = len(BAS)
BESMELE = [x + OFF for x in AYAR['besmele']] if AYAR.get('besmele') else None
OKUMA_SON = AYAR['okuma_son'] + OFF
TEF = AYAR.get('tefekkur')     # isteğe bağlı: okuma bitince "Âfâkta bir tefekkür" kartı (bilgi satırları + âyet)
TF = TEF['sure'] if TEF else 0
SON = SES_SON + OFF            # bitiş kartı başlangıcı
TOPLAM = SON + 5.5 + TF
NAKARAT = set(AYAR.get('nakarat', []))
NAK_SIRA = {v: i + 1 for i, v in enumerate(sorted(NAKARAT))}
MEAL = {int(k): v for k, v in AYAR['meal'].items()}

def ayet_araligi(v):
    a = BAS[v - 1]; b = BAS[v] if v < N else OKUMA_SON
    return a, b

# sahne: [ilk âyet | "T123.4" (kayıttaki saniye), klip, klip başlangıcı sn, yavaşlatma]
GRUP = [tuple(x) for x in AYAR['sahneler']]
def _sbas(v):
    if v == 0: return 0
    return float(v[1:]) + OFF if isinstance(v, str) else BAS[v - 1] - 0.3
XF = 1.2
def sahneler():
    out = []
    for i, (v, klip, kb, yav) in enumerate(GRUP):
        b = _sbas(GRUP[i + 1][0]) if i + 1 < len(GRUP) else TOPLAM
        out.append((_sbas(v), b, klip, kb, yav))
    return out
SAHNE = sahneler()

def sure(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def ses():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + '/salimi.mp3', '-af',
                    f'atrim=0:{SES_SON},asetpts=PTS-STARTPTS,afade=t=out:st={SES_SON - 1.6}:d=1.6,adelay={int(OFF * 1000)}|{int(OFF * 1000)},'
                    f'aresample=48000,apad', '-t', f'{TOPLAM:.3f}', '-ac', '2', '-ar', '48000', D + '/ses_ham.wav'], check=True)
    import ses_standart; print('ses', ses_standart.normalize(D + '/ses_ham.wav', D + '/ses.wav'))   # kanal standardı: -20 LUFS, tepe -3 dB

def yanki():
    """AYAR['yanki'] (0-1): okuyuşa hafif cami yankısı; kelimeler net kalsın diye asıl ses öne alınır"""
    k = AYAR.get('yanki', 0)
    if not k: return
    import numpy as np
    from scipy.signal import fftconvolve, butter, sosfilt
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', D + '/ses.wav', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64); SR = 48000; r = np.random.default_rng(7)
    x = np.arange(int(2.4 * SR)) / SR; ir = r.standard_normal((len(x), 2)) * (np.exp(-x * 3.1) * np.minimum(1, x / 0.03))[:, None]
    ir = sosfilt(butter(2, [220, 3600], 'band', fs=SR, output='sos'), ir, axis=0); ir = np.vstack([np.zeros((int(0.035 * SR), 2)), ir])
    ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(y[:, i], ir[:, i])[:len(y)] for i in (0, 1)], 1)
    o = y + k * w; o *= 10 ** (-0.6 / 20) * min(1, 0.84 / abs(o).max()) if abs(o).max() > 0.84 else 1
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', '48000', '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', D + '/ses_y.wav'], input=o.tobytes(), check=True)
    import ses_standart; print('yankılı ses', ses_standart.normalize(D + '/ses_y.wav', D + '/ses.wav'))   # yankı sesi yükseltir, yeniden -20 LUFS

def arka_parca(i):
    a, b, klip, kb, yav = SAHNE[i]
    bas = max(0, a - XF / 2); son = min(TOPLAM, b + XF / 2) if i < len(SAHNE) - 1 else TOPLAM
    dur = son - bas
    out = f'{D}/arka/a{i:02d}.mp4'; tmp = out[:-4] + '.tmp.mp4'
    if os.path.exists(out) and abs(sure(out) - dur) < 0.1: return out, sure(out)
    vf = (f'setpts={yav}*(PTS-STARTPTS),fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H},setsar=1,'
          f'eq=brightness=-0.06:saturation=1.05:contrast=1.03,format=yuv420p')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-ss', str(kb), '-i', klip, '-an', '-vf', vf, '-t', f'{dur:.3f}',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '30', tmp], check=True)
    os.replace(tmp, out); return out, dur
def arka():
    os.makedirs(D + '/arka', exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(arka_parca, range(len(SAHNE))))
    def xf(parca, cikti):
        """parçaları geçişle birleştirir; uzun sûrelerde bellek dolmasın diye en fazla 12'şerli gruplar halinde"""
        if len(parca) > 12:
            ara = []
            for g in range(0, len(parca), 12):
                o = f'{D}/arka/grup{g // 12:02d}.mp4'; ara.append((o, xf(parca[g:g + 12], o)))
            return xf(ara, cikti)
        if len(parca) == 1:
            subprocess.run(['cp', parca[0][0], cikti], check=True); return parca[0][1]
        args = []; [args.extend(['-i', o]) for o, _ in parca]
        fg = []; prev = '[0:v]'; acc = parca[0][1]
        for i in range(1, len(parca)):
            fg.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={acc - XF:.3f}[x{i}]'); prev = f'[x{i}]'; acc += parca[i][1] - XF
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', ';'.join(fg), '-map', prev,
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-g', '30', cikti], check=True)
        return acc
    xf(res, D + '/arka.tmp.mp4')
    os.replace(D + '/arka.tmp.mp4', D + '/arka.mp4')
    print('arka', sure(D + '/arka.mp4'), 'toplam', TOPLAM)

# ---------------------------------------------------------------- üst katman
def font(c, b, kalin=True, serif=True, italik=False):
    c.select_font_face('Lora' if serif else 'Poppins', cairo.FONT_SLANT_ITALIC if italik else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if kalin else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(b)
def satirla(c, s, b, gen):
    """satır sayısını artırmadan satırları dengeler (son satırda tek kelime kalmasın)"""
    ilk = _satirla(c, s, b, gen); en = ilk
    if len(ilk) > 1:
        for g in range(int(gen) - 40, int(gen * 0.5), -40):
            d = _satirla(c, s, b, g)
            if len(d) > len(ilk): break
            en = d
    return en
def _satirla(c, s, b, gen):
    font(c, b); sat, cur = [], []
    for w in s.split():
        dene = ' '.join(cur + [w])
        if c.text_extents(dene)[4] > gen and cur: sat.append(cur); cur = [w]
        else: cur.append(w)
    if cur: sat.append(cur)
    return sat
def golgeli(c, s, x, y, b, renk, al, serif=True, kalin=True, hiza='orta', italik=False):
    font(c, b, kalin, serif, italik); e = c.text_extents(s)
    x0 = {'orta': x - e[4] / 2, 'sol': x, 'sag': x - e[4]}[hiza]
    for dx, dy, a in ((0, 3, 0.55), (0, 0, 0.0)):
        if a:
            c.move_to(x0 + dx, y + dy); c.text_path(s); c.set_source_rgba(0, 0, 0, a * al); c.set_line_width(b * 0.12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(x0, y); c.set_source_rgba(renk[0], renk[1], renk[2], renk[3] * al); c.show_text(s)
    return e[4]
ALTIN = (1.0, 0.84, 0.45, 1); BEYAZ = (1, 1, 1, 1); KIRMIZI = (0.93, 0.07, 0.07, 1)
MEAL_Y = 860
PARCA = {int(k): [(m, t + OFF) for m, t in v] for k, v in AYAR.get('parcalar', {}).items()}   # büyük harf / ortada / parça parça tarzı
BUYUK = bool(PARCA)
def bharf(s): return s.replace('i', 'İ').replace('ı', 'I').upper()
def _vinyet():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.30, W / 2, H / 2, W * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.18); g.add_color_stop_rgba(1, 0, 0, 0, 0.62)
    c.set_source(g); c.paint()
    g = cairo.LinearGradient(0, H * 0.55, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0.42); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    if not BUYUK: c.set_source(g); c.rectangle(0, H * 0.55, W, H * 0.45); c.fill()
    else:       # yazı ortada: ortaya yumuşak, geniş bir koyuluk
        c.save(); c.translate(W / 2, H / 2); c.scale(1, 0.36)
        g = cairo.RadialGradient(0, 0, 60, 0, 0, W * 0.52)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.42); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.28); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(g); c.arc(0, 0, W * 0.52, 0, 2 * math.pi); c.fill(); c.restore()
    return s
VINYET = _vinyet()

def meal_ciz(c, t, metin, a, b, nakarat):
    """meal birden belirir; âyet boyunca yavaşça izleyiciye doğru yaklaşır, belirdikten sonra üstünden bir ışık geçer"""
    al = min(1.0, (t - (a - 0.25)) / 0.5, (b - 0.05 - t) / 0.55)
    if al <= 0: return
    al = ease(al)
    boy = 62 if len(metin) < 90 else 52
    sat = satirla(c, metin, boy, 1500)
    ara = boy * 1.30
    y0 = MEAL_Y - (len(sat) - 1) * ara + boy * 0.3       # son satır MEAL_Y'de; meal yukarı doğru büyür
    renk = ALTIN if nakarat else BEYAZ
    c.save()
    font(c, boy)
    yollar = []
    for i, s_ in enumerate(sat):
        l = ' '.join(s_); e = c.text_extents(l); x = W / 2 - e[4] / 2; y = y0 + i * ara
        yollar.append((l, x, y, e[4]))
    for lw, ga in ((26, 0.05), (14, 0.08)):
        for l, x, y, w in yollar:
            c.move_to(x, y); c.text_path(l)
            c.set_source_rgba(1, 0.85 if nakarat else 0.95, 0.55 if nakarat else 0.85, ga * al); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for l, x, y, w in yollar:
        c.move_to(x, y + 3); c.text_path(l); c.set_source_rgba(0, 0, 0, 0.55 * al); c.set_line_width(boy * 0.12); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        # kelime kelime renk: Allah, Rab ve Rahmân kırmızı (Diyanet mushafındaki gibi)
        bos = c.text_extents('a a')[4] - c.text_extents('aa')[4]; xx = x
        for w in l.split(' '):
            ww = w.lower().lstrip('(“"')
            kirmizi = ww.startswith('allah') or ww.startswith('rab') or ww.startswith('rahmân') or ww.startswith('rahîm')
            r_ = KIRMIZI if kirmizi else renk
            if kirmizi:
                c.move_to(xx, y); c.text_path(w); c.set_source_rgba(1, 0.15, 0.1, 0.18 * al); c.set_line_width(10); c.stroke()
            c.move_to(xx, y); c.set_source_rgba(r_[0], r_[1], r_[2], al); c.show_text(w)
            xx += c.text_extents(w)[4] + bos
    # ışık geçişi (yansıma)
    k = (t - (a + 0.35)) / 1.6
    if 0 < k < 1:
        genis = max(w for _, _, _, w in yollar)
        x0 = W / 2 - genis / 2 - 200 + (genis + 400) * ease(k)
        g = cairo.LinearGradient(x0 - 160, 0, x0 + 160, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 0.97, 0.85, 0.85 * al * math.sin(math.pi * k)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        for l, x, y, w in yollar:
            c.move_to(x, y); c.text_path(l)
        c.set_source(g); c.fill()
    c.restore()
    return y0 + (len(sat) - 1) * ara
_BK = {}
def _bol(c, m, b, gen):
    c.set_font_size(b); w = m.split()
    if c.text_extents(m)[4] <= gen: return [m]
    en = None
    for i in range(1, len(w)):
        x = ' '.join(w[:i]), ' '.join(w[i:]); g = max(c.text_extents(q)[4] for q in x)
        if g <= gen and (en is None or g < en[0]): en = (g, list(x))
    return en and en[1]
def buyuk_katman(m, renk=BEYAZ):
    if (m, renk) in _BK: return _BK[m, renk]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); M = bharf(m)
    c.select_font_face('Bebas Neue', 0, 0)
    for b, gen in ((168, 1250), (150, 1400), (128, 1500), (108, 1600)):
        sat = _bol(c, M, b, gen)
        if sat: break
    else:   # uzun parça: 3 satıra küçülerek dengeli böl
        for b in (100, 90, 80, 70):
            c.set_font_size(b); w = M.split(); en = None
            for i in range(1, len(w) - 1):
                for j in range(i + 1, len(w)):
                    x = ' '.join(w[:i]), ' '.join(w[i:j]), ' '.join(w[j:]); g = max(c.text_extents(q)[4] for q in x)
                    if g <= 1650 and (en is None or g < en[0]): en = (g, list(x))
            if en: sat = en[1]; break
    ara = b * 1.02; y0 = H / 2 - (len(sat) - 1) * ara / 2 + b * 0.35; bos = c.text_extents('A A')[4] - c.text_extents('AA')[4]
    for gecis in range(3):
        for i, l in enumerate(sat):
            x = W / 2 - c.text_extents(l)[4] / 2; y = y0 + i * ara
            if gecis < 2:
                c.move_to(x, y + (7 if gecis else 3)); c.text_path(l); c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.set_source_rgba(0, 0, 0, 0.45 if gecis else 0.16); c.set_line_width(b * (0.06 if gecis else 0.22)); c.stroke(); continue
            for w in l.split(' '):
                q = w.lstrip('(“"'); kir = q.startswith(('ALLAH', 'RAB', 'RAHMÂN', 'RAHÎM'))
                c.move_to(x, y); c.set_source_rgba(*(KIRMIZI if kir else renk)); c.show_text(w); x += c.text_extents(w)[4] + bos
    if len(_BK) > 6: _BK.clear()
    _BK[m, renk] = s; return s
def parca_ciz(c, t, m, a, b, renk=BEYAZ):
    al = min(1.0, (t - (a - 0.12)) / 0.22, (b - 0.12 - t) / 0.16)
    if al > 0: c.set_source_surface(buyuk_katman(m, renk), 0, 0); c.paint_with_alpha(ease(al))
def tefekkur_ciz(c, t, t0):
    """başlık, bilgi satırları sırayla belirir, en sonda âyet altın renkte; kart TF saniye sürer"""
    t1 = t0 + TF - 0.4
    if not (t0 - 0.1 < t < t1 + 0.6): return
    cik = 1 - seg(t, t1 - 0.5, t1)
    c.save(); c.set_source_rgba(0, 0, 0, 0.55 * seg(t, t0, t0 + 0.6) * cik); c.paint(); c.restore()
    golgeli(c, TEF.get('baslik', 'ÂFÂKTA BİR TEFEKKÜR'), W / 2, 300, 48, ALTIN, seg(t, t0, t0 + 0.6) * cik, serif=False, kalin=True)
    satirlar = TEF['satirlar']; y = 450
    for i, (m, ts) in enumerate(satirlar):
        al = seg(t, t0 + ts, t0 + ts + 0.7) * cik
        boy = 66 if i < len(satirlar) - 1 else 58
        renk = ALTIN if i == len(satirlar) - 1 else BEYAZ
        for l in satirla(c, m, boy, 1450):
            if al > 0: c.save(); c.translate(0, (1 - ease(min(1, al))) * 18); golgeli(c, ' '.join(l), W / 2, y, boy, renk, al, italik=(i == len(satirlar) - 1)); c.restore()
            y += boy * 1.32
        y += 46
def ciz(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_surface(VINYET, 0, 0); c.paint()
    # logo (sol üst)
    if LOGO and t < SON:
        sc = 92 / LOGO.get_width(); la = 0.85 * seg(t, 1.0, 2.5)
        c.save(); c.translate(48, 40); c.scale(sc, sc); c.set_source_surface(LOGO, 0, 0); c.paint_with_alpha(la); c.restore()
    # başlık
    ab = gor(t, 0.0, OFF + 1.2, 0.8, 0.6)
    if ab:
        if BUYUK: c.set_source_surface(buyuk_katman(SURE_AD), 0, -20); c.paint_with_alpha(ab)
        else: golgeli(c, SURE_AD, W / 2, H / 2 - 10, 120, BEYAZ, ab)
        golgeli(c, 'Kâri: ' + KARI, W / 2, H / 2 + (108 if BUYUK else 70), 36, ALTIN, ab, serif=False, kalin=False)
    # besmele
    if BUYUK and BESMELE: parca_ciz(c, t, 'Rahmân ve Rahîm olan Allah’ın adıyla', *BESMELE)
    elif BESMELE: meal_ciz(c, t, 'Rahmân ve Rahîm olan Allah’ın adıyla.', BESMELE[0], BESMELE[1], False)
    for v in range(1, N + 1):
        a, b = ayet_araligi(v)
        if BUYUK:
            if a - 0.3 <= t <= b + 0.3:
                P = PARCA[v]
                for j, (m, pa) in enumerate(P): parca_ciz(c, t, m, pa, P[j + 1][1] if j + 1 < len(P) else b, ALTIN if v in NAKARAT else BEYAZ)
                al = min(1.0, (t - (a - 0.1)) / 0.3, (b - 0.1 - t) / 0.3)
                if v in NAKARAT and al > 0: golgeli(c, f'{NAK_SIRA[v]} / {len(NAKARAT)}', W - 70, 82, 30, ALTIN, al, serif=False, kalin=True, hiza='sag')
            continue
        if a - 0.3 <= t <= b + 0.3:
            nk = v in NAKARAT
            yson = meal_ciz(c, t, MEAL[v], a, b, nk)
            al = min(1.0, (t - (a - 0.2)) / 0.5, (b + 0.15 - t) / 0.45)
            if nk and al > 0:
                golgeli(c, f'{NAK_SIRA[v]} / {len(NAKARAT)}', W - 70, 82, 30, ALTIN, al, serif=False, kalin=True, hiza='sag')
    # tefekkür kartı
    if TEF: tefekkur_ciz(c, t, OKUMA_SON + 0.6)
    # bitiş
    ae = seg(t, OKUMA_SON + 0.8 + TF, OKUMA_SON + 2.0 + TF)
    if ae:
        golgeli(c, 'Sadakallâhü’l-azîm', W / 2, H / 2 - 40, 84, BEYAZ, ae)
        if LOGO:
            sc = 120 / LOGO.get_width(); c.save(); c.translate(W / 2 - 60, H / 2 + 10); c.scale(sc, sc); c.set_source_surface(LOGO, 0, 0); c.paint_with_alpha(ae); c.restore()
        golgeli(c, 'Hikmetin Dönüşü', W / 2, H / 2 + 180, 34, ALTIN, ae, serif=False)
    return s

def video(bas, son, ad):
    tmp = ad[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{bas:.4f}', '-i', D + '/arka.mp4',
                          '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-filter_complex', '[1:v]unpremultiply=inplace=1[o];[0:v][o]overlay=format=auto:shortest=1,format=yuv420p',
                          '-frames:v', str(int(round(son * FPS)) - int(round(bas * FPS))),
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-g', '60', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(bas * FPS)), int(round(son * FPS))):
        s = ciz(i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, ad)
def kare(t):
    os.makedirs(D + '/kare', exist_ok=True)
    ciz(t).write_to_png('/tmp/ust_r.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', D + '/arka.mp4', '-i', '/tmp/ust_r.png', '-filter_complex',
                    '[0:v][1:v]overlay=format=auto', '-frames:v', '1', f'{D}/kare/k_{t:06.2f}.jpg'], check=True)

if __name__ == '__main__':
    k = _arg[0]
    if k == 'ses': ses(); yanki()
    elif k == 'arka': arka()
    elif k == 'kare': [kare(float(a)) for a in _arg[1:]]
    elif k == 'video': video(float(_arg[1]), float(_arg[2]), _arg[3])
    elif k == 'bilgi':
        print('toplam', TOPLAM, 'sahne', len(SAHNE))
        for v in range(1, N + 1): print(v, MEAL[v])
