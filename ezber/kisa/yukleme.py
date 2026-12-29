import json,datetime
from veri import P
SIRA='fatiha nas felak ihlas tebbet nasr kafirun kevser maun kureys fil humeze asr tekasur karia adiyat zilzal beyyine kadir alak tin insirah duha'.split()
NLA=dict(fatiha='Al-Fatiha',nas='An-Naas',felak='Al-Falaq',ihlas='Al-Ichlaas',tebbet='Al-Masad',nasr='An-Nasr',kafirun='Al-Kaafiroen',kevser='Al-Kawthar',maun='Al-Maa’oen',kureys='Qoeraisj',fil='Al-Fiel',humeze='Al-Hoemaza',asr='Al-‘Asr',tekasur='At-Takaathoer',karia='Al-Qaari’a',adiyat='Al-‘Aadiyaat',zilzal='Az-Zalzala',beyyine='Al-Bayyina',kadir='Al-Qadr',alak='Al-‘Alaq',tin='At-Tien',insirah='Asj-Sjarh',duha='Ad-Doeha')
GIR=dict(fatiha='Her namazda okuduğumuz Fâtiha Sûresi’ni',nas='Kur’ân’ın son sûresi Nâs Sûresi’ni')
def ch(ad):
    s=[]; L=json.load(open(f'c/{ad}.json'))
    for i,(t,n) in enumerate(L):
        t=0 if i==0 else int(t); n=n if not n.startswith('Bir') else n.replace('. âyet','').replace('. bölüm','')
        if s and t-s[-1][0]<10: continue   # YouTube: bölüm en az 10 sn
        s.append((t,n))
    if P[ad]['bes']: s[0]=(0,'Besmele ve '+s[0][1])
    return '\n'.join('%d:%02d %s'%(t//60,t%60,n) for t,n in s)
J=[]
for i,ad in enumerate(SIRA):
    p=P[ad]; isim=p['ad'].split()[0]; g=datetime.date(2027,1,6)+datetime.timedelta(i); b='bölüm' if ad=='beyyine' else 'âyet'; n=p['s']
    import os
    if not os.path.exists(f'c/{ad}.json'): continue
    J.append(dict(ad=ad,yayin=f'{g}T12:00:00+01:00',baslik=f'{isim} Sûresi EZBER | Tekrarlı, Kolay Ezberle | Arapça ve Türkçe Meal',aciklama=f"""{GIR.get(ad,isim+' Sûresi’ni')} bu videoyla {b} {b} ezberle.

Nasıl çalışır?
• Dinle ve takip et: her {b} {p['tek']} defa okunur, okunan kelime sarı yanar.
• Şimdi sen oku: ses durur, yalnız ilk kelime görünür, sen ezberden okursun.
• Kontrol et: bir daha dinle, kendini düzelt.
• Birleştir: {b}ler arka arkaya eklenir, sonunda sûreyi baştan sona okursun.
{'• Soluk görünen kelimeler: kârînin mânayı bağlamak için tekrar okuduğu yer.'+chr(10) if ad=='beyyine' else ''}
BÖLÜMLER
{ch(ad)}

Kârî: Ali el-Huzeyfî
Metin: Diyanet mushafı

NEDERLANDS
Leer Soera {NLA[ad]} stap voor stap uit het hoofd: luister, volg de woorden, reciteer zelf en controleer jezelf. Met Nederlandse vertaling.

Diğer ezber videoları: https://www.youtube.com/playlist?list=PLbJK88xEkSvA

Hikmetin Dönüşü – De Terugkeer van de Wijsheid

#ezber #kuran #namazsureleri""".replace('bölümler arka','bölümler arka'),etiket=[f'{isim} suresi ezber',f'{isim} suresi',f'{isim} suresi ezberle',f'{isim} suresi tekrarlı',f'{isim} suresi türkçe meali','namaz sureleri ezber','kısa sureler','ezber videosu','kuran ezberleme','kolay ezber','hafızlık','soera '+NLA[ad].lower(),'Hikmetin Dönüşü'],liste='PLbJK88xEkSvA',kapak=f'ezber/kisa/{ad}.jpg'))
json.dump(J,open('/home/claude/youtube-kapaklar/ezber/kisa/yukleme.json','w'),ensure_ascii=False,indent=1); print(len(J)); print(J[1]['aciklama'][:900]); print([(x['ad'],x['yayin'][:10],len(x['baslik'])) for x in J])
