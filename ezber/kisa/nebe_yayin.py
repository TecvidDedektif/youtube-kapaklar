import json,subprocess,cv2,numpy as np
src=open('kapak.py').read().split('from veri import P')[0]; exec(src)
import os
R='/home/claude/youtube-kapaklar/'; K=[('nebe1',1,16,[('78_1',0),('78_1',1)],[('78_2',0)],['“Birbirlerine','neyi soruyorlar?”'],'“Waarover vragen zij elkaar?”','2027-01-29'),
('nebe2',17,30,[('78_17',0),('78_17',1),('78_17',2)],[('78_17',3)],['“Şüphesiz hüküm günü,','belirlenmiş bir vakittir.”'],'“De Dag van de Beslissing is vastgesteld.”','2027-01-30'),
('nebe3',31,40,[('78_31',0),('78_31',1),('78_31',2)],[('78_32',0)],['“Şüphesiz takvâ sahipleri','için kurtuluş vardır.”'],'“Voor de godvrezenden is er een overwinning.”','2027-01-31')]
def ch(ad):
    s=[]
    for i,(t,n) in enumerate(json.load(open(f'c/{ad}.json'))):
        t=0 if i==0 else int(t); n=n.replace('. âyet','') if n.startswith('Bir') else n
        if s and t-s[-1][0]<10: continue
        s.append((t,n))
    s[0]=(0,'Besmele ve '+s[0][1]); return '\n'.join('%d:%02d %s'%(t//60,t%60,n) for t,n in s)
J=[]
KON={'nebe1':'Büyük haber, yeryüzü, gökler ve yağmur âyetleri.','nebe2':'Hüküm günü ve cehennem âyetleri.','nebe3':'Takvâ sahiplerinin mükâfatı ve kıyamet günü âyetleri.'}
for no,(ad,a,b,s1,s2,tr,nl,g) in enumerate(K,1):
    yap(ad,['NEBE','SÛRESİ'],f'{a}–{b}. âyetler',None,s1,s2,tr,nl,'KÂRÎ: ALİ EL-HUZEYFÎ'); tek=4 if ad=='nebe3' else 3
    J.append(dict(ad=ad,yayin=g+'T12:00:00+01:00',baslik=f'Nebe (Amme) Sûresi {a}-{b} EZBER | {no}. Bölüm | Tekrarlı, Kolay Ezberle | Türkçe Meal',aciklama=f"""Nebe (Amme) Sûresi’ni üç bölümde, âyet âyet ezberle. Bu bölüm: {a}–{b}. âyetler. {KON[ad]}

Nasıl çalışır?
• Dinle ve takip et: her âyet {tek} defa okunur, okunan kelime sarı yanar.
• Şimdi sen oku: ses durur, yalnız ilk kelime görünür, sen ezberden okursun.
• Kontrol et: bir daha dinle, kendini düzelt.
• Birleştir: âyetler arka arkaya eklenir, sonunda bu bölümü baştan sona okursun.

BÖLÜMLER
{ch(ad)}

Üç bölüm: 1–16 · 17–30 · 31–40

Kârî: Ali el-Huzeyfî
Metin: Diyanet mushafı

NEDERLANDS
Leer Soera An-Naba (vers {a}–{b}) stap voor stap uit het hoofd: luister, volg de woorden, reciteer zelf en controleer jezelf. Met Nederlandse vertaling.

Diğer ezber videoları: https://www.youtube.com/playlist?list=PLbJK88xEkSvA

Hikmetin Dönüşü – De Terugkeer van de Wijsheid

#ezber #kuran #nebesuresi""",etiket=['nebe suresi ezber','amme suresi ezber','nebe suresi','amme suresi','nebe suresi ezberle','nebe suresi tekrarlı','amme cüzü ezber','nebe suresi türkçe meali','ezber videosu','kuran ezberleme','kolay ezber','hafızlık','soera an-naba','Hikmetin Dönüşü'],liste='PLbJK88xEkSvA',kapak=f'ezber/kisa/{ad}.jpg'))
p=R+'ezber/kisa/yukleme.json'; E=[x for x in json.load(open(p)) if not x['ad'].startswith('nebe')]+J; json.dump(E,open(p,'w'),ensure_ascii=False,indent=1); print(len(E),[(x['baslik'],len(x['baslik']),len(','.join(x['etiket']))) for x in J]); print(J[0]['aciklama'][400:1300])
cv2.imwrite('/tmp/x.jpg',np.hstack([cv2.resize(cv2.imread(R+f'ezber/kisa/{a}.jpg'),(853,480),interpolation=3) for a in('nebe1','nebe2','nebe3')]))
