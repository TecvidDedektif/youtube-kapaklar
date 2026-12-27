# Hikmetin Dönüşü — ses standardı (Mecit seçti, 27 Aralık 2026: "3 olsun")
#   Kâri / konuşma sesi : -20 LUFS (integrated)
#   En yüksek anlık ses : -3 dBTP'yi geçmez
#   Efektler (açılış, whoosh, vuruş, tık, müzik): okuyuşun en az 6 dB altında (≈ -26 LUFS)
# Her video gönderilmeden önce `python3 ses_standart.py kontrol video.mp4 [bas son]` ile ölçülür;
# sınırların dışındaysa video gönderilmez, ses düzeltilir.
import json, subprocess, sys, re

HEDEF = -20.0      # LUFS
TEPE = -3.0        # dBTP
EFEKT = -26.0      # LUFS, efektlerin üst sınırı
TOLERANS = 1.0     # ± LU


def olc(dosya, bas=None, son=None):
    """(integrated LUFS, true peak dBTP) — istenirse yalnızca bas..son saniye aralığı"""
    arg = ['ffmpeg', '-hide_banner', '-nostats']
    if bas is not None: arg += ['-ss', str(bas)]
    if son is not None: arg += ['-t', str(float(son) - float(bas or 0))]
    out = subprocess.run(arg + ['-i', dosya, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1]); p = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', out)[-1])
    return i, p


def normalize_af(dosya, hedef=HEDEF, tepe=TEPE):
    """iki geçişli, doğrusal (sesi bozmadan) loudnorm filtresi; ffmpeg -af içine konur"""
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', dosya, '-af',
                          f'loudnorm=I={hedef}:TP={tepe}:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex('{'):out.rindex('}') + 1])
    return (f"loudnorm=I={hedef}:TP={tepe}:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:"
            f"measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")


def normalize(giris, cikis, hedef=HEDEF, tepe=TEPE, ek=''):
    """giris → cikis (wav, 48 kHz stereo), hedef LUFS ve tepe sınırıyla"""
    af = normalize_af(giris, hedef, tepe) + ',aresample=48000' + (',' + ek if ek else '')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', giris, '-af', af, '-ac', '2', '-ar', '48000', cikis], check=True)
    return olc(cikis)


def efekt_kazanc(dosya, sinir=EFEKT):
    """efekt dosyasını sınırın altına indirecek çarpan (1'den büyük olmaz)"""
    i, _ = olc(dosya)
    return min(1.0, 10 ** ((sinir - i) / 20))


def kontrol(video, bas=None, son=None):
    """okuyuş bölümü -20 ± 1 LUFS ve tepe ≤ -3 dBTP mi? değilse hata verir"""
    i, p = olc(video, bas, son)
    tamam = abs(i - HEDEF) <= TOLERANS and p <= TEPE + 0.2
    print(f'SES {"TAMAM" if tamam else "UYGUN DEĞİL"}: {i:.1f} LUFS, tepe {p:.1f} dB  (hedef {HEDEF} ± {TOLERANS}, tepe ≤ {TEPE})')
    if not tamam: raise SystemExit(1)
    return i, p


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'kontrol':
        kontrol(sys.argv[2], *(float(x) for x in sys.argv[3:5]))
    elif len(sys.argv) == 4 and sys.argv[1] == 'normalize':
        print(normalize(sys.argv[2], sys.argv[3]))
    else:
        print(__doc__ or 'kullanım: ses_standart.py kontrol video.mp4 [bas son] | normalize giris cikis')
