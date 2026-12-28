import json
def ch(p,ek):
    o=[]
    for i,(t,n) in enumerate(json.load(open(f'c/{p}.json'))):
        t=0 if i==0 else int(t); n=n.replace('. bölüm','. bölüm') if not n.startswith('Bir') else n.replace('. bölüm','')
        o.append('%d:%02d %s'%(t//60,t%60,n)+(f': {ek}' if i==0 else ''))
    return '\n'.join(o)
def ac(p,giris,tk,ek,nl,tag,tekrar=0):
    return f"""{giris}

Nasıl çalışır?
• Dinle ve takip et: her bölüm {tk} defa okunur, okunan kelime sarı yanar.
• Şimdi sen oku: ses durur, yalnız ilk kelime görünür, sen ezberden okursun.
• Kontrol et: bir daha dinle, kendini düzelt.
• Birleştir: bölümler arka arkaya eklenir, sonunda baştan sona okursun.
{'''• Soluk görünen kelimeler: kârînin mânayı bağlamak için tekrar okuduğu yer.
''' if tekrar else ''}
BÖLÜMLER
{ch(p,ek)}

Kârî: Ali el-Huzeyfî
Metin: Diyanet mushafı yazımı

NEDERLANDS
{nl} stap voor stap uit het hoofd: luister, volg de woorden, reciteer zelf en controleer jezelf. Met Nederlandse vertaling.

Diğer ezber videoları: https://www.youtube.com/playlist?list=PLbJK88xEkSvA

Hikmetin Dönüşü – De Terugkeer van de Wijsheid

{tag}"""
ORT=['ezber videosu','kuran ezberleme','kolay ezber','tekrarlı ezber','hafızlık','ali el huzeyfi','koran uit het hoofd leren','Hikmetin Dönüşü']
S=' EZBER | Tekrarlı, Kolay Ezberle | Arapça ve Türkçe Meal'
L=[
('hasr','2026-12-31','Hüvallâhüllezî (Haşr 22-24)',ac('hasr','Haşr Sûresi’nin son üç âyetini, Hüvallâhüllezî’yi (Haşr 22–24) bu videoyla parça parça ezberle.',4,'Hüvallâhüllezî lâ ilâhe illâ hû','Leer de laatste drie verzen van Soera Al-Hasjr (22 tot 24)','#hasrsuresi #ezber #kuran'),['hüvallahüllezi ezber','haşr suresi son 3 ayet','huvallahullezi','haşr 22 23 24','haşr suresi ezber']),
('tevbe','2027-01-01','Lekad Câeküm (Tevbe 128-129)',ac('tevbe','Tevbe Sûresi’nin son iki âyetini, Lekad câeküm’ü (Tevbe 128–129) bu videoyla parça parça ezberle.',5,'Lekad câeküm rasûlün','Leer de laatste twee verzen van Soera At-Tauba (128 en 129)','#lekadcaekum #ezber #kuran',1),['lekad caeküm ezber','lekad caeküm','tevbe suresi son 2 ayet','tevbe 128 129','hasbiyallahü la ilahe illa hu','tevbe suresi ezber']),
('amener','2027-01-02','Âmenerrasûlü (Bakara 285-286)',ac('amener','Âmenerrasûlü’yü (Bakara 285–286) bu videoyla parça parça ezberle. İki âyet, kârînin nefes aldığı yerlerden 9 kısa bölüme ayrıldı.',3,'Âmenerrasûlü','Leer de laatste twee verzen van Soera Al-Baqara (285 en 286)','#amenerrasulu #ezber #kuran'),['amenerrasulu ezber','amenerrasulu','amenerrasulu ezberle','bakara suresi son 2 ayet','bakara 285 286','amenerrasulu türkçe meali']),
('bakara','2027-01-03','Elif Lâm Mîm (Bakara 1-5)',ac('bakara','Bakara Sûresi’nin ilk beş âyetini, Elif Lâm Mîm’i (Bakara 1–5) bu videoyla âyet âyet ezberle.',3,'Besmele, Elif Lâm Mîm','Leer de eerste vijf verzen van Soera Al-Baqara','#bakarasuresi #ezber #kuran'),['elif lam mim ezber','bakara suresi ilk 5 ayet','bakara 1 5','elif lam mim zalikel kitabü','bakara suresi ezber','bakara suresi']),
('imran','2027-01-04','Kulillâhümme (Âl-i İmrân 26-27)',ac('imran','Kulillâhümme mâlikel mülk’ü (Âl-i İmrân 26–27) bu videoyla parça parça ezberle.',4,'Kulillâhümme mâlikel mülk','Leer Soera Ali Imraan, vers 26 en 27,','#aliimran #ezber #kuran',1),['kulillahümme ezber','kulillahümme malikel mülk','ali imran 26 27','ali imran suresi ezber','kulillahumme malikel mulk']),
('nur','2027-01-05','Allâhü Nûru’s-Semâvât (Nûr 35)',ac('nur','Nûr âyetini, Allâhü nûru’s-semâvâti ve’l-ard’ı (Nûr 35) bu videoyla parça parça ezberle. Âyet, kârînin nefes aldığı yerlerden 8 kısa bölüme ayrıldı.',3,'Allâhü nûru’s-semâvâti ve’l-ard','Leer het Lichtvers (Soera An-Noer 35)','#nursuresi #ezber #kuran',1),['nur suresi 35 ezber','nur ayeti','allahu nurus semavati','nur suresi 35. ayet','nur suresi ezber'])]
J=[dict(ad=a,yayin=f'{t}T12:00:00+01:00',baslik=(b+S).replace('’',"'"),aciklama=c,etiket=e+ORT) for a,t,b,c,e in L]
for x in J: assert len(x['baslik'])<=100,(x['baslik'],len(x['baslik'])); print(x['ad'],len(x['baslik']),x['baslik'],len(','.join(x['etiket'])))
json.dump(J,open('/home/claude/youtube-kapaklar/ezber/yukleme.json','w'),ensure_ascii=False,indent=1)
