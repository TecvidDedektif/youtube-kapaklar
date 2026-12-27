import json,subprocess,numpy as np,glob,re
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','salimi.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
BAS=[]
for x in json.load(open('timing.json')):
    t=x['start_time']/1000
    BAS.append(5.05 if x['ayah']==1 else round(float(min((np.mean(raw[int(u*16000):int((u+.12)*16000)]**2),u) for u in np.arange(t-.35,t+.6,.03))[1])+.06,2))
M={}
for x in json.load(open('tur-diyanetvakfi.json'))['chapter']:
    t=x['text'].strip().replace("'",'’').replace('kafir','kâfir').replace('Rahman’','Rahmân’').replace(')koruyan',') koruyan').replace('ve(Allah','ve (Allah')
    n=[0]
    def q(m): n[0]+=1; return '“' if n[0]%2 else '”'
    t=re.sub('"',q,t); M[x['verse']]=t+('”' if n[0]%2 else '')
D={1:'Kâf. Şerefli Kur’an’a andolsun.',10:'Birbirine girmiş, küme küme tomurcukları olan uzun boylu hurma ağaçları yetiştirdik,',
11:'kullara rızık olması için. Ve o su ile ölü toprağa can verdik. İşte hayata yeniden çıkış da böyledir.',
2:'Aralarından bir uyarıcının gelmesine şaştılar da, kâfirler şöyle dediler: “Bu şaşılacak bir şeydir.”',
24:'(İki meleğe şu emir verilir:) “Haydi ikiniz her inatçı kâfiri cehenneme atın,',25:'hayra bütün gücüyle engel olanı, azgın şüpheciyi!',26:'O ki Allah ile beraber başka ilah edindi, bundan dolayı onu şiddetli azaba birlikte atın!”',
36:'Biz, onlardan önce kendilerinden daha güçlü olan, diyar diyar dolaşan nice nesilleri helak etmişizdir. Kurtuluş var mı?'}
M.update(D); M={v:(t if t[-1] in '.?!,' or t[-2:] in ('.”','!”','?”') else t+'.') for v,t in M.items()}
def k(ad):
    f=glob.glob(f'/home/claude/stok*/cikti/{ad}.mp4'); assert f,ad; return f[0]
S=[(0,'k-yildiz/234080',0,1.1),(2,'k-gok/219864',0,1),(3,'k-kum/69307',2,1),(4,'n-col/128663',0,1.5),(5,'k-firtina/107336',0,1),(6,'k-dag/190332',0,1),('T70','k-yildiz/137232',3,1),
(7,'n-daglar/230882',3,1),('T86.5','k-cayir/44023',0,1),(8,'k-gol/201424',2,1),(9,'k-yagmur/119064',0,1),('T110','k-ekin/121876',0,1),(10,'k-hurma3/136384',0,1),(11,'n-filiz2/260395',3,.34),
(12,'k-petra/137573',0,1.1),(13,'k-antik/172465',4,1),(14,'k-antik/172472',0,1.1),(15,'n-dunya/55990',22,1),(16,'k-gol/203872',0,1),(17,'n-isinlar/4753',12,1),(18,'k-ay/227185',0,1),(19,'k-yaprak/136193',0,1),
(20,'n-simsek/226276',14,1),(21,'k-firtina/199856',0,1),(22,'n-sis-dag/93914',0,1),(23,'k-gok/142695',20,1),(24,'k-ates/127967',0,1),(26,'n-lav/152174',6,1),(27,'n-lav/152085',0,1),(28,'k-firtina/107336',22,1),(29,'n-simsek/16160',18,1),
(30,'n-lav/262905',0,1.1),(31,'n-selale/83375',0,1),(32,'k-kanyon/143027',0,1),(33,'k-cicek/33687',0,1),(34,'n-selale/175000',0,1),(35,'n-dere/232694',6,1),(36,'k-antik/172471',0,1.25),(37,'k-ekin/245681',0,1),(38,'n-dunya/24072',0,1.4),
(39,'n-sis-dag/30850',10,1),('T412','k-gok/124339',8,1),(40,'k-ay/218016',0,1.05),(41,'k-kanyon/81520',0,1),(42,'n-simsek/226276',22,1),(43,'n-filiz/343300',2,.33),(44,'n-toprak/89769',0,1),(45,'k-dag/386675',0,1),('T475','k-ekin/62390',0,1)]
S=[(v,k(f if f.count('/') and glob.glob(f'/home/claude/stok*/cikti/{f}.mp4') else f+'*'),a,b) for v,f,a,b in S]
json.dump(dict(sure_ad='Kâf Sûresi',kari='Mansûr es-Sâlimî',ses_son=486.3,okuma_son=484.3,ayet_bas=BAS,besmele=[1.0,4.4],meal=M,sahneler=S),open('ayar.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': [print(v,b,t) for (v,t),b in zip(M.items(),BAS)]
