# kayit -> kelime anlari -> ayar.json   (kullanim: python3 hazirla.py)
import json,re,difflib,subprocess,glob,os,numpy as np
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','salimi.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
sur=len(raw)/16000; resmi=abs(sur-599.1)<1
if not os.path.exists('kelime_yeni.json'):
    from faster_whisper import WhisperModel
    segs,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(raw,language='ar',word_timestamps=True)
    json.dump([(round(float(w.start),2),round(float(w.end),2),w.word.strip()) for s in segs for w in s.words],open('kelime_yeni.json','w'),ensure_ascii=False)
W=json.load(open('kelime_yeni.json'))
def n(s):
    s=re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]','',s); s=re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.sub('[^\u0621-\u064a]','',s)
Q={x['verse']:x['text'] for x in json.load(open('ara-quransimple.json'))['chapter']}
Q[1]='الرحمن' if 'بسم' in n(Q[1]) else Q[1]
if resmi:
    T=[x['start_time']/1000 for x in json.load(open('timing.json')) if x['ayah']>0]
    B=[round(float(min((np.mean(raw[int(u*16000):int((u+.12)*16000)]**2),u) for u in np.arange(max(0,t-.35),t+.6,.03))[1])+.06,2) for t in T]
else: B=json.load(open('ayet_bas.json'))
son=float(os.environ.get('OKUMA_SON',0)) or (W[-1][1]+.3)
SIN=B+[son]
def an(v,k):
    """v. ayetin k. kelimesinin okundugu an (harf bazli hizalama; tekrar varsa ilk okuyus)"""
    ref=[n(w) for w in Q[v].split() if n(w)]; hyp=[w for w in W if SIN[v-1]-.5<=w[0]<SIN[v]-.35]
    rc=[(c,i) for i,r in enumerate(ref) for c in r]; hc=[(c,i) for i,h in enumerate(hyp) for c in n(h[2])]
    mp={}
    for a,b,l in difflib.SequenceMatcher(None,[c for c,_ in rc],[c for c,_ in hc],autojunk=False).get_matching_blocks():
        for j in range(l): mp.setdefault(rc[a+j][1],hc[b+j][1])
    if k in mp: return hyp[mp[k]][0]
    L=sum(map(len,ref)); return SIN[v-1]+(SIN[v]-SIN[v-1])*sum(map(len,ref[:k]))/L
M=json.load(open('meal.json')); MEAL={int(a):b for a,b in M['meal'].items()}; NAK=set(M['nakarat'])
NP='O hâlde Rabbinizin|2 hangi nimetlerini|3 yalanlayabilirsiniz?'
P={5:'Güneş ve ay|1 bir hesaba göre hareket etmektedir.',6:'Bitkiler ve ağaçlar|2 secde ederler.',7:'Göğü O yükseltti|2 ve mizanı (dengeyi) O koydu.',9:'Ölçüyü adaletle tutun|3 ve eksik tartmayın.',10:'Allah, yeri canlılar için yaratmıştır.',
11:'Orada meyveler|2 ve salkımlı hurma ağaçları vardır.',12:'Yapraklı daneler|3 ve hoş kokulu bitkiler vardır.',14:'Allah insanı,|2 pişmiş çamura benzeyen bir balçıktan yarattı.',15:'Cinleri de|2 öz ateşten yarattı.',17:'O, iki doğunun|2 ve iki batının Rabbidir.',
19:'İki denizi|1 birbirine kavuşmak üzere salıvermiştir.',20:'Aralarında bir engel vardır,|2 birbirine geçip karışmazlar.',22:'İkisinden de|2 inci ve mercan çıkar.',24:'Denizde yüce dağlar gibi|3 yükselen gemiler de O’nundur.',26:'Yeryüzünde bulunan her canlı|3 yok olacak.',
27:'Ancak azamet ve ikram sahibi|3 Rabbinin zâtı bâkî kalacak.',29:'Göklerde ve yerde bulunan|3 herkes, O’ndan ister.|5 O, her an yaratma halindedir.',31:'Ey insan ve cin!|1 Sizin de hesabınızı ele alacağız.',
33:'Ey cin ve insan toplulukları!|4 Göklerin ve yerin çerçevesinden|8 çıkıp gitmeye gücünüz yetiyorsa geçin.|13 Ancak büyük bir güçle|15 çıkıp gidebilirsiniz.',35:'Üzerinize ateşten alev|5 ve duman gönderilir de|6 birbirinizi kurtaramaz ve yardımlaşamazsınız.',
37:'Gök yarılıp da|3 kızarmış yağ renginde gül gibi olduğu zaman.',39:'İşte o gün|2 insana da cine de|5 günahı sorulmaz.',41:'Suçlular, simalarından tanınır,|3 perçemlerinden ve ayaklarından|5 yakalanırlar.',43:'İşte bu,|2 suçluların yalanladıkları cehennemdir.',
44:'Onlar, cehennemle kaynar su arasında|3 dolaşır dururlar.',46:'Rabbinin huzurunda durmaktan korkan|4 kimselere iki cennet vardır.',48:'İki cennet de|1 çeşit çeşit ağaçlarla doludur.',50:'İkisinde de|1 akıp giden iki kaynak vardır.',52:'İkisinde de her türlü meyveden|4 çift çift vardır.',
54:'Hepsi de örtüleri atlastan|3 minderlere yaslanırlar.|6 İki cennetin de meyvesinin|8 devşirilmesi yakındır.',56:'Oralarda gözlerini yalnız eşlerine çevirmiş güzeller var ki,|3 bunlardan önce onlara|5 ne insan ne de cin dokunmuştur.',58:'Sanki onlar|1 yakut ve mercandırlar.',
60:'İyiliğin karşılığı|3 iyilikten başka bir şey midir?',62:'Bu ikisinden başka|2 iki cennet daha vardır.',66:'İkisinde de durmadan fışkıran|2 iki kaynak vardır.',68:'İkisinde de her türlü meyveler,|2 hurma ve nar vardır.',70:'İçlerinde huyu güzel|2 yüzü güzel kadınlar vardır.',
72:'Otağlar içinde|2 sahiplerine tahsis edilmiş huriler vardır.',74:'Bunlara onlardan önce|2 ne bir insan ne bir cin dokunmuştur.',76:'Yeşil yastıklara|4 ve harikulade güzel döşemelere yaslanırlar.',78:'Büyüklük ve ikram sahibi Rabbinin adı|4 yücelerden yücedir.'}
par={}
for v in range(1,79):
    s=(NP if v in NAK else P.get(v,MEAL[v])).split('|'); q=[[s[0],B[v-1]]]
    for x in s[1:]: k,m=x.split(' ',1); q.append([m,round(an(v,int(k))-.05,2)])
    assert ' '.join(m for m,_ in q)==MEAL[v],(v,q,MEAL[v]); par[v]=q
if os.path.exists('duzelt.json'):
    for v,q in json.load(open('duzelt.json')).items(): par[int(v)]=q
L=[(t,m,v) for v in par for m,t in par[v]]+[(son,'',79)]
for (t,m,v),(u,_,_) in zip(L,L[1:]):
    if u-t<max(.9,len(m)/18): print('bak',v,t,round(u-t,2),m)
def k(ad):
    f=glob.glob(f'/home/claude/stok*/cikti/*/{ad}.mp4'); assert f,ad; return f[0]
S=[(0,190332,0,1.3),(3,15779,0,2),(5,370344,8,1),(6,3258,0,1),(7,9825,0,1),(8,212437,0,1),(10,204738,0,1.6),(11,136384,0,1),(12,121876,0,1),(14,45455,0,1),(15,12205,0,1),(17,30850,10,1),(19,85209,0,1.6),(22,207042,0,1),(24,237249,0,1),(26,204736,0,1.8),(27,14955,0,1),(29,10339,0,1),
(31,6961,0,1.8),(33,218646,0,2),(35,262905,0,1.2),(37,231493,0,1),(39,124339,4,1),(41,257593,0,1),(43,152085,0,1),(46,335040,0,1),(48,169991,0,1),(50,246856,0,1),(52,27461,0,1),(54,173640,0,1.3),(56,3863,0,1.3),(58,35427,0,1.6),(60,338904,0,1),(62,163990,0,1),(64,287510,0,1),(66,2969,0,1),
(68,137605,0,1),(70,92377,0,1),(72,232694,0,1),(74,240320,0,1),(76,49981,0,1),(78,22555,0,1)]
sah=[]
for v,i,kb,y in S:
    try: sah.append([v,k(str(i)),kb,y])
    except AssertionError: print('KLIP YOK',v,i)
bes=[max(0.2,B[0]-4.2),B[0]-.4] if B[0]>3 else None
json.dump(dict(sure_ad='Rahmân Sûresi',kari='Mansûr es-Sâlimî',ses_son=round(son+1.7,2),okuma_son=round(son,2),ayet_bas=B,besmele=bes,meal={v:MEAL[v] for v in MEAL},nakarat=sorted(NAK),sahneler=sah,parcalar=par,yanki=0.32 if resmi else 0),open('ayar.json','w'),ensure_ascii=False,indent=1)
print('resmi' if resmi else 'eski kayit',round(sur,1),'son',son,'besmele',bes,'son kelimeler',W[-3:])
