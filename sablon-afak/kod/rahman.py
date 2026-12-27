# Rahmân Sûresi — manzaralı dinleme videosu (Kâri: Mansûr es-Sâlimî)
# Kullanım: python3 rahman.py ses | arka | kare t.. | video bas son ad
import sys, os, json, math, subprocess
_arg = sys.argv[1:]; sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
from ortak import ease, lerp, seg, hexc, gor, yuv, LOGO
W, H, FPS = 1920, 1080, 30
D = os.environ.get('AFAK_DIR', '/home/claude/rahman')            # çalışma klasörü (ses, json, çıktılar)
S1 = os.environ.get('AFAK_STOK1', '/home/claude/stok_rahman/cikti/')   # Pixabay klipleri (stok/istek.json ile indirilir)
S2 = os.environ.get('AFAK_STOK2', '/home/claude/stok_ates/cikti/')
OFF = 2.5                      # baştaki başlık süresi
SES_SON = 555.6                # okuyuşun bittiği yer (kayıtta)
BAS = [b + OFF for b in json.load(open(D + '/ayet_bas.json'))]
OKUMA_SON = 553.9 + OFF
SON = SES_SON + OFF            # bitiş kartı başlangıcı
TOPLAM = SON + 5.5
NAKARAT = {13, 16, 18, 21, 23, 25, 28, 30, 32, 34, 36, 38, 40, 42, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77}
NAK_SIRA = {v: i + 1 for i, v in enumerate(sorted(NAKARAT))}
NAK_METIN = 'O hâlde Rabbinizin hangi nimetlerini yalanlayabilirsiniz?'
_m = json.load(open(D + '/tur-diyanetvakfi.json'))['chapter']
MEAL = {x['verse']: x['text'].strip() for x in _m}
DUZ = {1: 'Rahmân (çok merhametli olan Allah),', 2: 'Kur’an’ı öğretti.', 3: 'İnsanı yarattı.', 4: 'Ona açıklamayı öğretti.',
       5: 'Güneş ve ay bir hesaba göre hareket etmektedir.', 7: 'Göğü O yükseltti ve mizanı (dengeyi) O koydu.',
       15: 'Cinleri de öz ateşten yarattı.', 17: 'O, iki doğunun ve iki batının Rabbidir.', 24: 'Denizde yüce dağlar gibi yükselen gemiler de O’nundur.',
       26: 'Yeryüzünde bulunan her canlı yok olacak.', 27: 'Ancak azamet ve ikram sahibi Rabbinin zâtı bâkî kalacak.',
       60: 'İyiliğin karşılığı iyilikten başka bir şey midir?', 78: 'Büyüklük ve ikram sahibi Rabbinin adı yücelerden yücedir.'}
for v in range(1, 79):
    if v in NAKARAT: MEAL[v] = NAK_METIN
    elif v in DUZ: MEAL[v] = DUZ[v]
    else:
        t = MEAL[v].replace("Kur'an", 'Kur’an').replace("O'n", 'O’n')
        if t[-1] not in '.?!': t += '.'
        MEAL[v] = t

def ayet_araligi(v):
    a = BAS[v - 1]; b = BAS[v] if v < 78 else OKUMA_SON
    return a, b

# (ilk âyet, klip, başlangıç sn, yavaşlatma)
GRUP = [(0, S1 + 'r-gokyuzu/190332.mp4', 0, 1.3), (3, S1 + 'r2-kizil-gok/15779.mp4', 0, 2.0), (5, S1 + 'r-gunes-ay/370344.mp4', 8, 1.0),
        (6, S1 + 'r-agac/3258.mp4', 0, 1.0), (7, S1 + 'r-gokyuzu/9825.mp4', 0, 1.0), (8, S1 + 'r-agac/212437.mp4', 0, 1.0),
        (10, S1 + 'r-dunya/204738.mp4', 0, 1.6), (11, S1 + 'r-hurma/136384.mp4', 0, 1.0), (12, S1 + 'r-bugday/121876.mp4', 0, 1.0),
        (14, S1 + 'r-kil/45455.mp4', 0, 1.0), (15, S1 + 'r-alev/12205.mp4', 0, 1.0), (17, S2 + 'gunes-dogus/204006.mp4', 0, 1.0),
        (19, S1 + 'r2-nehir-deniz/85209.mp4', 0, 1.6), (22, S1 + 'r-mercan/207042.mp4', 0, 1.0), (24, S1 + 'r2-gemi-gunbatimi/237249.mp4', 0, 1.0),
        (26, S1 + 'r-galaksi/204736.mp4', 0, 1.8), (27, S1 + 'r2-samanyolu/14955.mp4', 0, 1.0), (29, S1 + 'r-galaksi/10339.mp4', 0, 1.0),
        (31, S1 + 'r2-samanyolu/6961.mp4', 0, 1.8), (33, S1 + 'r-yildiz/218646.mp4', 0, 2.0), (35, S1 + 'r-alev/202222.mp4', 0, 1.0),
        (37, S1 + 'r2-kizil-gok/231493.mp4', 0, 1.0), (39, S2 + 'gunes-dogus/7127.mp4', 0, 1.0), (41, S2 + 'odun-yanma/8647.mp4', 0, 1.0),
        (43, S2 + 'kamp-atesi/236711.mp4', 0, 1.0), (46, S1 + 'r2-orman-havadan/335040.mp4', 0, 1.0), (48, S2 + 'yaprak-gunes/169991.mp4', 0, 1.0),
        (50, S1 + 'r2-selale/246856.mp4', 0, 1.0), (52, S1 + 'r2-meyve-bahce/27461.mp4', 0, 1.0), (54, S1 + 'r-cicek/173640.mp4', 0, 1.3),
        (56, S1 + 'r-cicek/3863.mp4', 0, 1.3), (58, S1 + 'r-mercan/35427.mp4', 0, 1.6), (60, S1 + 'r2-deniz-havadan/338904.mp4', 0, 1.0),
        (62, S2 + 'yaprak-gunes/274936.mp4', 0, 1.0), (64, S2 + 'orman-isik/189813.mp4', 0, 1.0), (66, S1 + 'r-pinar/2969.mp4', 0, 1.0),
        (68, S1 + 'r-nar/137605.mp4', 0, 1.0), (70, S1 + 'r2-meyve-bahce/92377.mp4', 0, 1.0), (72, S2 + 'col/284566.mp4', 0, 1.0),
        (74, S2 + 'yaprak-gunes/172813.mp4', 0, 1.3), (76, S2 + 'agac-yesil/2004.mp4', 0, 1.0), (78, S1 + 'r-gunes-ay/22555.mp4', 0, 1.0)]
XF = 1.2
def sahneler():
    out = []
    for i, (v, klip, kb, yav) in enumerate(GRUP):
        a = 0 if v == 0 else BAS[v - 1] - 0.3
        b = (BAS[GRUP[i + 1][0] - 1] - 0.3) if i + 1 < len(GRUP) else TOPLAM
        out.append((a, b, klip, kb, yav))
    return out
SAHNE = sahneler()

def sure(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def ses():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + '/salimi.mp3', '-af',
                    f'atrim=0:{SES_SON},asetpts=PTS-STARTPTS,afade=t=out:st={SES_SON - 1.6}:d=1.6,adelay={int(OFF * 1000)}|{int(OFF * 1000)},'
                    f'aresample=48000,apad', '-t', f'{TOPLAM:.3f}', '-ac', '2', '-ar', '48000', D + '/ses_ham.wav'], check=True)
    import ses_standart; print('ses', ses_standart.normalize(D + '/ses_ham.wav', D + '/ses.wav'))   # kanal standardı: -20 LUFS, tepe -3 dB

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
    args = []; [args.extend(['-i', o]) for o, _ in res]
    fg = []; prev = '[0:v]'; acc = res[0][1]
    for i in range(1, len(res)):
        fg.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={acc - XF:.3f}[x{i}]'); prev = f'[x{i}]'; acc += res[i][1] - XF
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', ';'.join(fg), '-map', prev,
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-g', '30', D + '/arka.tmp.mp4'], check=True)
    os.replace(D + '/arka.tmp.mp4', D + '/arka.mp4')
    print('arka', sure(D + '/arka.mp4'), 'toplam', TOPLAM)

# ---------------------------------------------------------------- üst katman
def font(c, b, kalin=True, serif=True, italik=False):
    c.select_font_face('Lora' if serif else 'Poppins', cairo.FONT_SLANT_ITALIC if italik else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if kalin else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(b)
def satirla(c, s, b, gen):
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
def _vinyet():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.30, W / 2, H / 2, W * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.18); g.add_color_stop_rgba(1, 0, 0, 0, 0.62)
    c.set_source(g); c.paint()
    g = cairo.LinearGradient(0, H * 0.55, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0.42); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(g); c.rectangle(0, H * 0.55, W, H * 0.45); c.fill()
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
        golgeli(c, 'Rahmân Sûresi', W / 2, H / 2 - 10, 120, BEYAZ, ab)
        golgeli(c, 'Kâri: Mansûr es-Sâlimî', W / 2, H / 2 + 70, 36, ALTIN, ab, serif=False, kalin=False)
    # besmele
    meal_ciz(c, t, 'Rahmân ve Rahîm olan Allah’ın adıyla.', OFF + 1.5, BAS[0] - 0.1, False)
    for v in range(1, 79):
        a, b = ayet_araligi(v)
        if a - 0.3 <= t <= b + 0.3:
            nk = v in NAKARAT
            yson = meal_ciz(c, t, MEAL[v], a, b, nk)
            al = min(1.0, (t - (a - 0.2)) / 0.5, (b + 0.15 - t) / 0.45)
            if nk and al > 0:
                golgeli(c, f'{NAK_SIRA[v]} / 31', W - 70, 82, 30, ALTIN, al, serif=False, kalin=True, hiza='sag')
    # bitiş
    ae = seg(t, OKUMA_SON + 0.8, OKUMA_SON + 2.0)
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
    if k == 'ses': ses()
    elif k == 'arka': arka()
    elif k == 'kare': [kare(float(a)) for a in _arg[1:]]
    elif k == 'video': video(float(_arg[1]), float(_arg[2]), _arg[3])
    elif k == 'bilgi':
        print('toplam', TOPLAM, 'sahne', len(SAHNE))
        for v in range(1, 79): print(v, MEAL[v])
