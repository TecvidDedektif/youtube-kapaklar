import json,subprocess,numpy as np
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','salimi.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
BAS=[]
for x in json.load(open('timing.json')):
    t=x['start_time']/1000
    if x['ayah']==1: BAS.append(5.1); continue
    BAS.append(round(float(min((np.mean(raw[int(u*16000):int((u+.12)*16000)]**2),u) for u in np.arange(t-.35,t+.7,.04))[1])+.06,2))
M={x['verse']:x['text'].strip().replace("'",'’') for x in json.load(open('tur-diyanetvakfi.json'))['chapter']}
D={1:'Birbirlerine neyi soruyorlar?',2:'O büyük haberi mi?',6:'Biz yeryüzünü bir döşek,',7:'dağları da birer kazık yapmadık mı?',
4:'Hayır! Anlayacaklar.',5:'Yine hayır! Onlar anlayacaklar.',14:'Sıkışan bulutlardan şarıl şarıl akan sular indirdik;',15:'size tohumlar, bitkiler,',16:'ve ağaçları (birbirine) sarmaş dolaş bahçeler yetiştirmek için.',
22:'Azgınların barınacağı yerdir.',28:'Bizim âyetlerimizi yalanladıkça yalanlamışlardı.',31:'Şüphesiz takva sahipleri için de başarı ödülü vardır:',32:'Bahçeler, bağlar,',33:'yaşıtlar',34:'ve dolu kadehler.',
37:'O, göklerin, yerin ve ikisi arasında bulunanların Rabbidir. O, Rahmân’dır. O gün insanlar O’na karşı konuşmaya yetkili değillerdir.',
38:'Ruh (Cebrail) ve melekler saf saf olup durduğu gün, Rahmân’ın izin verdiklerinden başkaları konuşmazlar; konuşan da doğruyu söyler.',
40:'Biz, yakın bir azap ile sizi uyardık. O gün kişi önceden yaptıklarına bakacak ve inkârcı kişi: “Keşke toprak olsaydım!” diyecektir.'}
M.update(D); M={v:(t if t[-1] in '.?!;:,' or v==33 else t+'.') for v,t in M.items()}
a,b,c=['/home/claude/stok%d/cikti/n-'%i for i in (14,15,16)]
S=[(0,b+'sis-dag/93914.mp4',0,1),(1,c+'dunya/55990.mp4',0,1),(3,b+'simsek/16160.mp4',18,1),(6,a+'yeryuzu/232562.mp4',3,1),(7,a+'daglar/22512.mp4',2,1),
(8,a+'kuslar/44017.mp4',9,1),(9,c+'gol/188595.mp4',3,1),(10,a+'gece-sehir/218016.mp4',1,1),(11,a+'gunduz/66810.mp4',4,1),(12,a+'gokyuzu/209898.mp4',0,1),
(13,a+'gunes/22441.mp4',0,1),(14,a+'yagmur/28381.mp4',0,1),(15,c+'filiz2/260395.mp4',5,0.17),(16,c+'yol/287510.mp4',0,1),(17,b+'sis-dag/30850.mp4',14,1),
(18,b+'simsek/226276.mp4',14,1),(19,b+'isinlar/4753.mp4',0,1),(20,b+'col/128663.mp4',0,1.1),(21,b+'lav/152085.mp4',0,1),(23,b+'lav/262905.mp4',0,1.45),
(25,b+'lav/152174.mp4',0,1),(27,b+'kor/236711.mp4',0,1),(29,c+'samanyolu/14955.mp4',0,1),(30,b+'kor/257593.mp4',0,1),(31,c+'selale/83375.mp4',4,1),
(32,b+'uzum/180365.mp4',0,1),(33,b+'beyaz-cicek/23551.mp4',8,1),(34,c+'dere/232694.mp4',0,1),(35,a+'yeryuzu/33893.mp4',10,1),(36,c+'selale/175000.mp4',0,1),
(37,c+'dunya/24072.mp4',0,1.45),(38,a+'gokyuzu/9825.mp4',0,1.2),(39,c+'yol/49981.mp4',0,1),(40,b+'sis-dag/93914.mp4',15,1),('T257.6',c+'toprak/89769.mp4',0,1.3)]
json.dump(dict(sure_ad='Nebe Sûresi',kari='Mansûr es-Sâlimî',ses_son=268.2,okuma_son=266.6,ayet_bas=BAS,besmele=[1.2,4.5],meal=M,sahneler=S),open('ayar.json','w'),ensure_ascii=False,indent=1)
print(BAS); [print(v,t) for v,t in M.items()]
