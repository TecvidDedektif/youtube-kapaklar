import torch,torchaudio,numpy as np,json,re,subprocess
from transformers import AutoModelForCTC,AutoTokenizer
n='MahmoudAshraf/mms-300m-1130-forced-aligner'
m=AutoModelForCTC.from_pretrained(n).eval(); V=AutoTokenizer.from_pretrained(n).get_vocab()
T={'1:1':"bismi allahi arrahmani arrahim",
'2:1':"alifllaammmiiim",
'2:2':"thalika alkitabu la rayba fihi hudan lilmuttaqin",
'2:3':"allathina yu'minuna bilghaybi wayuqimuna assalata wamimma razaqnahum yunfiqun",
'2:4':"wallathina yu'minuna bima unzila ilayka wama unzila min qablika wabilakhirati hum yuqinun",
'2:5':"ulaika ala hudan min rabbihim waulaika humu almuflihun",
'2:255':"allahu la ilaha illa huwa alhayyu alqayyum la ta'khuthuhu sinatun wala nawm lahu ma fi assamawati wama fi alard man tha allathi yashfa'u indahu illa biithnih ya'lamu ma bayna aydihim wama khalfahum wala yuhituna bishay'in min ilmihi illa bima sha' wasi'a kursiyyuhu assamawati walard wala yauduhu hifthuhuma wahuwa al'aliyyu al'athim",
'2:285':"amana arrasulu bima unzila ilayhi min rabbihi walmu'minun kullun amana billahi wamalaikatihi wakutubihi warusulihi la nufarriqu bayna ahadin min rusulih waqalu sami'na waata'na ghufranaka rabbana wailayka almasir",
'2:286':"la yukallifu allahu nafsan illa wus'aha laha ma kasabat wa'alayha ma iktasabat rabbana la tuakhithna in nasina aw akhta'na rabbana wala tahmil alayna isran kama hamaltahu ala allathina min qablina rabbana wala tuhammilna ma la taqata lana bih wa'fu anna waghfir lana warhamna anta mawlana fansurna ala alqawmi alkafirin",
'3:26':"quli allahumma malika almulki tu'ti almulka man tasha'u watanzi'u almulka mimman tasha'u watu'izzu man tasha'u watuthillu man tasha' biyadika alkhayr innaka ala kulli shay'in qadir",
'3:27':"tuliju allayla fi annahari watuliju annahara fi allayl watukhriju alhayya mina almayyiti watukhriju almayyita mina alhayy watarzuqu man tasha'u bighayri hisab",
'9:128':"laqad ja'akum rasulun min anfusikum azizun alayhi ma anittum harisun alaykum bilmu'minina ra'ufun rahim",
'9:129':"fain tawallaw faqul hasbiya allahu la ilaha illa huwa alayhi tawakkaltu wahuwa rabbu al'arshi al'athim",
'24:35':"allahu nuru assamawati walard mathalu nurihi kamishkatin fiha misbah almisbahu fi zujajah azzujajatu kaannaha kawkabun durriyyun yuqadu min shajaratin mubarakatin zaytunatin la sharqiyyatin wala gharbiyyah yakadu zaytuha yudi'u walaw lam tamsashu nar nurun ala nur yahdi allahu linurihi man yasha' wayadribu allahu alamthala linnas wallahu bikulli shay'in alim",
'59:22':"huwa allahu allathi la ilaha illa huwa alimu alghaybi washshahadah huwa arrahmanu arrahim",
'59:23':"huwa allahu allathi la ilaha illa huwa almaliku alquddusu assalamu almu'minu almuhayminu al'azizu aljabbaru almutakabbir subhana allahi amma yushrikun",
'59:24':"huwa allahu alkhaliqu albariu almusawwiru lahu alasma'u alhusna yusabbihu lahu ma fi assamawati walard wahuwa al'azizu alhakim"}
D=json.load(open('diyanet.json')); D['1:1']='a b c d'
R={}
for v,t in T.items():
    ws=t.split(); assert len(ws)==len(D[v].split()),(v,len(ws),len(D[v].split()))
    s,a=v.split(':'); f=f'{int(s):03d}{int(a):03d}'
    x=torch.tensor(np.fromfile(f'a/{f}.raw',dtype=np.float32))[None]
    with torch.no_grad(): lp=torch.log_softmax(m((x-x.mean())/x.std()).logits,-1)
    ids=[V[c] for w in ws for c in w]
    al,sc=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=0); sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=0)
    k=x.shape[1]/lp.shape[1]/16000; i=0; R[v]=[]
    for w in ws:
        q=sp[i:i+len(w)]; i+=len(w); R[v].append((w,round(q[0].start*k,2),round(q[-1].end*k,2),round(float(np.mean([z.score for z in q])),2)))
    # duraklar
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f'a/{f}.mp3','-af','silencedetect=n=-32dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(z) for z in re.findall(r'silence_start: ([\d.]+)',o)]; se=[float(z) for z in re.findall(r'silence_end: ([\d.]+)',o)]; L=x.shape[1]/16000
    if len(se)<len(ss): se.append(L)
    P=[];b=0.
    for p,q in zip(ss,se):
        if p>b+.3: P.append((b,p))
        b=q
    if b<L-.3: P.append((b,L))
    print(v)
    U=[]
    for p,q in P:
        W=[j for j,z in enumerate(R[v]) if p-.25<=(z[1]+min(z[2],z[1]+.6))/2<=q+.25]; U.append((round(p,2),round(q,2),W)); print('  %.1f-%.1f'%(p,q),' '.join(f'{R[v][j][0]}@{R[v][j][1]}' for j in W),'| en düşük',min([R[v][j][3] for j in W] or [0]))
    assert [j for u in U for j in u[2]]==list(range(len(ws))),v
    R[v]={'k':R[v],'u':U}
json.dump(R,open('hiz.json','w'))
