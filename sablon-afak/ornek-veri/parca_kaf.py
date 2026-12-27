import json
A=json.load(open('ayar.json')); B=A['ayet_bas']
P={1:'Kâf.|8.7 Şerefli Kur’an’a andolsun.',2:'Aralarından bir uyarıcının|18.5 gelmesine şaştılar da,|23.8 kâfirler şöyle dediler:|26.4 “Bu şaşılacak bir şeydir.”',
3:'Biz öldüğümüz ve toprak olduğumuz zaman mı (dirileceğiz)?|33.86 Bu, akla uzak bir dönüştür.',4:'Biz, toprağın onlardan neleri eksilttiğini|42.2 kesinlikle bilmekteyiz.|44.04 Yanımızda o bilgileri|46.6 koruyan bir kitap vardır.',
5:'Bilakis onlar, hak kendilerine gelince|53.1 yalanladılar.|55.9 Şimdi onlar|57.4 şaşırmış bir haldedirler.',6:'Üstlerindeki göğe bakmazlar mı ki,|68.9 onu nasıl bina etmiş|70.84 ve nasıl donatmışız!|73.3 Onda hiçbir çatlak da yok.',
7:'Yeryüzünü de döşedik|80.24 ve ona sabit dağlar koyduk.|86.2 Orada gönül açan|88.5 her türden (bitkiler) yetiştirdik.',8:'Allah’a yönelen her kula|96.4 gönül gözünü açmak ve ibret vermek için|99.3 (bütün bunları yaptık).',
9:'Gökten|104.6 bereketli bir su indirdik,|110.8 onunla bahçeler|116.8 ve biçilecek daneler bitirdik.',10:'Birbirine girmiş, küme küme|122.6 tomurcukları olan uzun boylu|125.1 hurma ağaçları yetiştirdik,',
11:'kullara rızık olması için.|130.5 Ve o su ile|132.2 ölü toprağa can verdik.|135.9 İşte hayata yeniden çıkış da böyledir.',12:'Onlardan önce Nuh kavmi,|143.6 Res halkı|145.3 ve Semud da yalanlamıştı.',13:'Ad ve Firavun|150.2 ile Lut’un kardeşleri de (yalanladılar).',
14:'Eyke halkı|155.2 ve Tübba’ kavmi de.|156.84 Bütün bunlar peygamberleri yalanladılar da|160.5 tehdidim gerçekleşti.',15:'İlk yaratmada acizlik mi gösterdik?|166.7 Hayır, onlar|168.4 yeni bir yaratma hususunda|171.6 şüphe içindedirler.',
16:'Andolsun, insanı biz yarattık|178.9 ve nefsinin kendisine fısıldadıklarını biliriz|182.9 ve biz ona|184.2 şah damarından daha yakınız.',17:'İki melek|191.8 (insanın) sağında ve solunda oturarak|194.4 yaptıklarını yazmaktadırlar.',
18:'İnsan hiçbir söz söylemez ki,|200.6 yanında gözetleyen yazmaya hazır|203.0 bir melek bulunmasın.',19:'Ölüm sarhoşluğu|209.8 gerçekten gelir de:|211.6 İşte (ey insan) bu,|213.3 senin öteden beri kaçtığın şeydir, denir.',
20:'Sur’a üfürülür;|219.85 işte bu, geleceği vadedilen gündür.',21:'Herkes,|228.9 yanında bir sürücü|231.5 ve bir de şahitle beraber gelir.',22:'Andolsun sen bundan gaflette idin;|239.7 derhal biz senin perdeni kaldırdık.|245.7 Bugün artık gözün keskindir (denir).',
23:'Yanındaki arkadaşı:|252.3 “İşte yanımdaki hazır” dedi.',24:'(İki meleğe şu emir verilir:)|258.7 “Haydi ikiniz her inatçı kâfiri|261.4 cehenneme atın,',25:'hayra bütün gücüyle engel olanı,|266.7 azgın şüpheciyi!',
26:'O ki Allah ile beraber|273.1 başka ilah edindi,|274.8 bundan dolayı onu|276.3 şiddetli azaba birlikte atın!”',27:'Müşrikin arkadaşı (şeytan) der ki:|281.4 Rabbimiz!|282.6 Ben onu azdırmadım.|285.7 Fakat kendisi|287.7 derin bir sapıklık içindeydi.',
28:'O esnada (Allah) buyurur:|293.75 Huzurumda çekişmeyin!|295.4 Ben size daha önce|297.7 uyarı göndermiştim.',29:'Benim huzurumda|302.5 söz değiştirilmez|304.0 ve ben kullara|307.1 asla zulmedici değilim.',
30:'O gün cehenneme|313.3 “Doldun mu?” deriz.|315.5 O da “Daha var mı?” der.',31:'Cennet de takva sahiplerine yaklaştırılır;|326.0 (onlardan) uzakta olmayacaktır.',32:'İşte size vadedilen cennet!|331.9 Ki o, daima Allah’a yönelen,|333.9 (O’nun buyruklarını) koruyan.',
33:'Görmeden Rahmân’a saygı gösteren|339.7 ve (Allah’a) dönük bir kalp getiren|343.2 herkesin (mükafatı budur).',34:'Oraya selametle girin.|349.4 İşte bu, ebedi yaşamanın|352.2 başladığı gündür.',35:'Orada kendileri için|358.0 diledikleri her şey vardır.|361.5 Katımızda dahası da vardır.',
36:'Biz, onlardan önce|368.2 kendilerinden daha güçlü olan,|372.0 diyar diyar dolaşan|374.4 nice nesilleri helak etmişizdir.|377.0 Kurtuluş var mı?',37:'Şüphesiz ki bunda|384.1 aklı olan|387.7 veya hazır bulunup kulak veren kimseler için|390.6 bir öğüt vardır.',
38:'Andolsun biz, gökleri, yeri|396.2 ve ikisi arasında bulunanları|398.1 altı günde yarattık.|400.1 Bize hiçbir yorgunluk çökmedi.',39:'(Resulüm!) Onların dediklerine sabret.|411.6 Güneşin doğuşundan önce de,|414.3 batışından önce de|416.4 Rabbini hamd ile tesbih et.',
40:'Gecenin bir bölümünde|421.5 ve secdelerin ardından da|423.4 O’nu tesbih et.',41:'Seslenenin yakın bir yerden|429.1 sesleneceği güne kulak ver.',42:'O gün insanlar|435.9 bu sesi gerçekten işiteceklerdir.|438.2 İşte bu, çıkış günüdür.',
43:'Şüphesiz biz|445.1 diriltir ve öldürürüz.|446.8 Dönüş de ancak bizedir.',44:'O gün yer yarılır,|452.2 onların üzerinden süratle yarılıp açılır.|454.5 Bu, bize göre kolay olan bir haşirdir.',
45:'Biz onların dediklerini|461.3 çok iyi biliriz.|463.1 Sen onların üzerinde|467.0 bir zorlayıcı değilsin.|471.7 Tehdidimden korkanlara|477.7 Kur’an’la öğüt ver.'}
son={}
for v,s in P.items():
    q=s.split('|'); son[v]=[[q[0],B[v-1]]]+[[x.split(' ',1)[1],float(x.split(' ',1)[0])] for x in q[1:]]
    assert ' '.join(m for m,_ in son[v])==A['meal'][str(v)],v
assert len(son)==45
L=[(t,m) for v in sorted(son) for m,t in son[v]]+[(484.3,'')]; assert L==sorted(L)
for (t,m),(u,_) in zip(L,L[1:]):
    if (u-t)<len(m)/17.5: print('hızlı',round(u-t,2),m)
print(len(L)-1,'parça'); A['parcalar']=son; A['yanki']=0.32; json.dump(A,open('ayar.json','w'),ensure_ascii=False,indent=1)
