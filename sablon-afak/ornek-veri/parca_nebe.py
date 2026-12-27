import json
A=json.load(open('ayar.json')); B=A['ayet_bas']
P={3:[('(İnanıp inanmamakta)',0),('ayrılığa düşmektedirler.',18.4)],4:[('Hayır!',21.5),('Anlayacaklar.',22.48)],5:[('Yine hayır!',0),('Onlar anlayacaklar.',25.9)],
6:[('Biz yeryüzünü',0),('bir döşek,',30.9)],7:[('dağları da',0),('birer kazık yapmadık mı?',33.94)],9:[('Uykunuzu',0),('bir dinlenme kıldık.',41.7)],10:[('Geceyi',0),('bir örtü yaptık.',45.4)],
11:[('Gündüzü de',0),('çalışıp kazanma zamanı kıldık.',49.4)],12:[('Üstünüzde',0),('yedi kat sağlam göğü bina ettik.',53.75)],13:[('(Orada) alev alev yanan',0),('bir kandil yarattık.',59.88)],
14:[('Sıkışan bulutlardan',0),('şarıl şarıl akan sular indirdik;',66.3)],15:[('size tohumlar,',0),('bitkiler,',74.8)],16:[('ve ağaçları (birbirine) sarmaş dolaş',0),('bahçeler yetiştirmek için.',79.5)],
17:[('Şüphesiz hüküm günü',0),('vakit olarak belirlenmiştir.',84.5)],18:[('Sur’a üflendiği gün,',0),('bölük bölük Allah’a gelirsiniz.',90.1)],19:[('Gökyüzü açılır',0),('ve orada pek çok kapılar oluşur.',97.0)],
20:[('Dağlar yürütülür,',0),('serap haline gelir.',102.4)],21:[('Şüphesiz, cehennem',0),('pusuda beklemektedir.',107.7)],23:[('(Azgınlar) orada',0),('çağlar boyu kalacaklar.',116.0)],
24:[('Orada bir serinlik',0),('ya da (susuzluk gideren) bir içecek tatmazlar.',123.4)],25:[('Kaynar su',0),('ve irin (tadarlar).',128.4)],26:[('Ancak (dünyada yaptıklarına)',0),('uygun karşılık olarak.',135.6)],
27:[('Çünkü onlar',0),('hesap gününü (geleceğini) ummazlardı.',140.0)],28:[('Bizim âyetlerimizi',0),('yalanladıkça yalanlamışlardı.',145.9)],29:[('Biz ise her şeyi',0),('bir kitapta sayıp yazmışızdır.',149.7)],
30:[('Tadın!',0),('Bundan sonra yalnızca',154.46),('azabınızı arttıracağız.',157.0)],31:[('Şüphesiz takva sahipleri için de',0),('başarı ödülü vardır:',162.4)],32:[('Bahçeler,',0),('bağlar,',168.4)],
35:[('Onlar orada',0),('ne boş bir lakırdı',179.0),('ne de yalan işitirler.',180.7)],36:[('Bunlar Rabbinin',0),('yeterli bir bağışı, mükafatıdır.',188.8)],
37:[('O, göklerin, yerin',0),('ve ikisi arasında bulunanların Rabbidir.',195.9),('O, Rahmân’dır.',198.5),('O gün insanlar',201.4),('O’na karşı konuşmaya yetkili değillerdir.',202.9)],
38:[('Ruh (Cebrail) ve melekler',0),('saf saf olup durduğu gün,',210.6),('Rahmân’ın izin verdiklerinden başkaları konuşmazlar;',212.2),('konuşan da doğruyu söyler.',221.2)],
39:[('İşte o, kesin olarak gelecek gündür.',0),('O halde dileyen',227.0),('Rabbine varan bir yol tutsun.',231.1)],
40:[('Biz, yakın bir azap ile sizi uyardık.',0),('O gün kişi',244.96),('önceden yaptıklarına bakacak',248.4),('O gün kişi',252.6),('önceden yaptıklarına bakacak',255.65),('ve inkârcı kişi:',257.95),('“Keşke toprak olsaydım!” diyecektir.',260.1)]}
son={}
for v in range(1,len(B)+1):
    q=P.get(v,[(A['meal'][str(v)],0)]); son[v]=[[m,t or B[v-1]] for m,t in q]
    if v!=40: assert ' '.join(m for m,_ in q)==A['meal'][str(v)],v
L=[(t,m) for v in son for m,t in son[v]]; assert L==sorted(L)
for (t,m),(u,_) in zip(L,L[1:]):
    if (u-t)<len(m)/19: print('hızlı',round(u-t,2),m)
A['parcalar']=son; A['yanki']=0.32; json.dump(A,open('ayar.json','w'),ensure_ascii=False,indent=1)
