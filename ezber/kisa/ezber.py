import cv2,numpy as np,json,subprocess,sys
import cairocffi as cairo
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; SR=48000
M=json.load(open('w/meta.json')); HZ=json.load(open('hiz.json'))
from veri import P as PP,BES
AD=sys.argv[1]; PK=PP[AD]; U=list(PK['U']); N=len(U); OF=PK.get('of',0)
if PK.get('bes'): U.append(BES)      # son sırada besmele ekranı
R_=['']*len(U)
def lufs(v):
    s_,a_=v.split(':'); o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f'a/{int(s_):03d}{int(a_):03d}.mp3','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(o[o.rindex('I:')+2:].split('LUFS')[0])
KZ={v:10**((-18-lufs(v))/20) for v in {u[0] for u in U}}
BIL=[]; D={}; HQ={}
for j,(v,dn,tr,nl) in enumerate(U):
    h=HZ[v]; us=h['u']; ws=[w for q in dn for w in us[q][2]]; t0=us[dn[0]][0]; t1=us[dn[-1]][1]
    t0=max(0,t0-.15); nx=us[dn[-1]+1][0] if dn[-1]+1<len(us) else 1e9; t1=min(t1+.45,(t1+nx)/2)
    s_,a_=v.split(':'); x=np.fromfile(f'a/{int(s_):03d}{int(a_):03d}.pcm',np.float32)*KZ[v]; D[j]=x[int(t0*SR):int(t1*SR)]
    if str(dn[0]) in h.get('q',{}): R_[j]=h['q'][str(dn[0])]; ws=[z[0] for z in R_[j]]
    HQ[j]=[(z[0],z[1]-t0,z[2]-t0) for z in R_[j]] if R_[j] else [(h['k'][w][0],h['k'][w][1]-t0,h['k'][w][2]-t0) for w in ws]
    BIL.append(dict(tek=sum(z[3] for z in R_[j]) if R_[j] else 0,v=v,k=v.replace(':','_'),w=ws,gul=dn[-1]==len(us)-1 and (j<N or AD=='fatiha')))
def sar(t,n,fs,it=0,k=0,mx=1560):   # dengeli satır böl
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,8,8)); 
    while True:
        F(c,fs,it,k); g=lambda q:c.text_extents(q)[4]
        W_=t.split(); best=None
        if g(t)<=mx: return [t],fs
        if n==2:
            for i in range(1,len(W_)):
                a,b=' '.join(W_[:i]),' '.join(W_[i:]); m=max(g(a),g(b))-(260 if a[-1] in '.!?”:' else 90 if a[-1] in ',;' else 0)
                if max(g(a),g(b))<=mx and (best is None or m<best[0]): best=(m,[a,b])
        if best: return best[1],fs
        fs-=1
KOYU=(.20,.14,.06); YESIL=(.055,.235,.215); ALTIN=(.70,.53,.24)
def yeni(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def np_(s): s.flush(); return np.ndarray((H,W,4),np.uint8,bytearray(s.get_data()))[:,:,:3].copy()
def yuv(c,x,y,w,h,r):
    p=np.pi; c.new_sub_path(); c.arc(x+w-r,y+r,r,-p/2,0); c.arc(x+w-r,y+h-r,r,0,p/2); c.arc(x+r,y+h-r,r,p/2,p); c.arc(x+r,y+r,r,p,1.5*p); c.close_path()
def F(c,b,it=0,k=0): c.select_font_face('Lora',cairo.FONT_SLANT_ITALIC if it else 0,k); c.set_font_size(b)
def yaz(c,t,x,y,b,renk=KOYU,hiza='o',it=0,k=0,ara=0):
    F(c,b,it,k); w=c.text_extents(t)[4]+ara*(len(t)-1); x=x-w/2 if hiza=='o' else x-w if hiza=='s' else x; c.set_source_rgb(*renk)
    if not ara: c.move_to(x,y); c.show_text(t)
    else:
        for h in t: c.move_to(x,y); c.show_text(h); x+=c.text_extents(h)[4]+ara
    return w
def zemin():
    s,c=yeni(); g=cairo.RadialGradient(W/2,430,80,W/2,480,1150)
    for q,r in ((0,(.984,.957,.894)),(.55,(.957,.918,.827)),(1,(.914,.843,.698))): g.add_color_stop_rgb(q,*r)
    c.set_source(g); c.paint()
    def cer(d,w,r): c.rectangle(d,d,W-2*d,H-2*d); c.set_line_width(w); c.set_source_rgb(*r) if isinstance(r,tuple) else c.set_source(r); c.stroke()
    g=cairo.LinearGradient(0,0,W,H)
    for q,r in ((0,(.72,.55,.29)),(.25,(.52,.36,.17)),(.5,(.76,.59,.33)),(.75,(.52,.36,.17)),(1,(.72,.55,.29))): g.add_color_stop_rgb(q,*r)
    cer(36,3,(.16,.11,.06)); cer(53,17,g); cer(67,2.5,(.16,.11,.06)); cer(74,1.2,(.80,.45,.38))
    yuv(c,W/2-163,86,326,94,47); c.set_source_rgb(*YESIL); c.fill_preserve(); c.set_line_width(3); c.set_source_rgb(*ALTIN); c.stroke()
    yuv(c,W/2-155,94,310,78,39); c.set_line_width(1.2); c.stroke()
    a=np_(s); im=Image.fromarray(a[:,:,::-1]); d=ImageDraw.Draw(im); fs=58
    while 1:
        f=ImageFont.truetype('scheherazade-new-arabic-700-normal.ttf',fs,layout_engine=ImageFont.Layout.RAQM)
        if d.textlength(PK['pill'],font=f,direction='rtl',language='ar')<268: break
        fs-=1
    d.text((W/2,133),PK['pill'],font=f,fill=(247,222,150),anchor='mm',direction='rtl',language='ar'); return np.array(im)[:,:,::-1].copy()
Z=zemin()
def koy(a,p,x,y):   # p: BGRA
    h,w=p.shape[:2]; r=a[y:y+h,x:x+w]; al=p[:,:,3:].astype(np.float32)/255; a[y:y+h,x:x+w]=(p[:,:,:3]*al+r*(1-al)+.5).astype(np.uint8)
def pw(k,i,olc):
    m=M[f'{k}_{i}']; f=m['f']*olc; p=cv2.imread(f'w/{k}_{i}.png',-1); return cv2.resize(p,(round(p.shape[1]*f),round(p.shape[0]*f)),interpolation=cv2.INTER_AREA if f<1 else 2),round(m['ust']*f)
def gulr(k,d): return cv2.resize(cv2.imread(f'w/gul_{k}.png',-1),(d,d),interpolation=cv2.INTER_AREA)
def bol(gs,n,ara):   # gs: genişlikler, dengeli n satır
    import itertools
    L=len(gs); best=None
    for kes in itertools.combinations(range(1,L),n-1):
        k=(0,)+kes+(L,); m=max(sum(gs[a:b])+ara*(b-a-1) for a,b in zip(k,k[1:]))
        if best is None or m<best[0]: best=(m,[range(a,b) for a,b in zip(k,k[1:])])
    return best
MX=1660
def yerles(j):
    b=BIL[j]; k=b['k']; sec=None
    for n,os_ in ((1,(.68,.64,.60,.55)+((.51,.47) if k=='1_1' else ())),(2,(.52,.50,.48,.46)),(3,(.42,.40,.38))):
        for o in os_:
            gs=[pw(k,i,o)[0].shape[1] for i in b['w']]
            if b['gul']: gs[-1]+=round(178*o+73*o)
            if len(gs)<n: continue
            m,L=bol(gs,n,73*o)
            if m<=MX: sec=(n,o,L); break
        if sec: break
    n,o,L=sec; TBs=({1:(530,),2:(400,617),3:(372,507,642)} if PK['s']==78 else {1:(530,),2:(414,612),3:(382,521,660)})[n]; out=[]; ara=73*o
    for li,(l,tb) in enumerate(zip(L,TBs)):
        par=[(i,)+pw(k,b['w'][i],o) for i in l]; par=[(i,p,tb-u) for i,p,u in par]
        for i,p,_ in par:
            if i<b['tek']: p[:,:,3]=(p[:,:,3]*.42).astype(np.uint8)
        if b['gul'] and li==n-1: d=round(178*o); par.append(('g',gulr(k,d),tb-round(62*o)-d//2))
        top=sum(p.shape[1] for _,p,_ in par)+ara*(len(par)-1); x=W/2+top/2
        for i,p,y in par: x-=p.shape[1]; out.append((i,p,round(x),y,tb,li)); x-=ara
    b['o']=o; b['TB']=TBs; return out
def ust(c,v,etiket,renk,sag=None):
    yaz(c,PK['ad'],104,146,33,hiza='l'); yaz(c,sag or ('Besmele' if v>=N else PK['et'][v]),W-104,146,33,hiza='s')
    F(c,30,0,1); w=c.text_extents(etiket)[4]; yuv(c,W/2-w/2-34,196,w+68,54,27); c.set_source_rgb(*renk); c.fill(); yaz(c,etiket,W/2,234,30,(1,.97,.88),k=1)
def alt(c,sol,nokta=None):
    F(c,28,0,1); w=c.text_extents(sol)[4]; yuv(c,104,926,w+52,50,25); c.set_source_rgb(*YESIL); c.fill(); yaz(c,sol,130,961,28,(.98,.93,.80),'l',k=1)
    if nokta:
        n,t=nokta; x=104+w+52+30
        for i in range(t): c.new_path(); c.arc(x+i*30,951,9,0,7); c.set_source_rgb(*(ALTIN if i<n else (.86,.79,.65))); c.fill()
    yaz(c,'Kârî: Ali el-Huzeyfî',W-104,961,28,hiza='s'); yaz(c,'HİKMETİN DÖNÜŞÜ',W/2,992,17,(.55,.42,.22),ara=4)
def ayrac(c,y=712):
    c.set_line_width(2); c.set_source_rgb(*ALTIN)
    for a,b in ((590,910),(1010,1330)): c.move_to(a,y); c.line_to(b,y); c.stroke()
    for x in (930,990): c.new_path(); c.arc(x,y,4,0,7); c.fill()
    c.move_to(960,y-10); c.line_to(970,y); c.line_to(960,y+10); c.line_to(950,y); c.close_path(); c.set_line_width(3.5); c.set_source_rgb(.78,.16,.2); c.stroke()
def meal(c,v):
    ayrac(c)
    a,fa=sar(U[v][2],2,37,k=1); y=770 if len(a)==2 else 786
    for t in a: yaz(c,t,W/2,y,fa,k=1); y+=46
    a,fb=sar(U[v][3],2,28,it=1); y=860 if len(a)==2 or True else 0
    for i,t in enumerate(a): yaz(c,t,W/2,y+i*34,fb,(.40,.31,.18),it=1)
YER={j:yerles(j) for j in range(len(U))}
def uzeri(a,ciz):   # cairo ile a'nın üstüne çiz
    b=np.dstack([a,np.full((H,W),255,np.uint8)]).copy(); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,b); c=cairo.Context(s); ciz(c); s.flush(); return b[:,:,:3].copy()
def kutular(v):   # kelime vurgu kutuları (sağ, sol, satır)
    K={}
    for i,p,x,y,tb,li in YER[v]:
        if i!='g': K[i]=(x+p.shape[1]+9,x-9,li)
    ks=sorted(K)
    for a,b in zip(ks,ks[1:]):
        if K[a][2]==K[b][2]:
            o=(K[a][1]+K[b][0])/2; 
            if K[b][0]>K[a][1]-4: K[a]=(K[a][0],round(o)+3,K[a][2]); K[b]=(round(o)-3,K[b][1],K[b][2])
    return K
KUT={v:kutular(v) for v in YER}; Y0=lambda v,li:round(BIL[v]['TB'][li]-222*BIL[v]['o']); Y1=lambda v,li:round(BIL[v]['TB'][li]+91*BIL[v]['o'])
def dinle(v,etiket,sol,nokta,renk=YESIL):
    a=uzeri(Z,lambda c:(ust(c,v,etiket,renk),meal(c,v),alt(c,sol,nokta),tekn(c,v)))
    b=a.copy()
    for i,(r,l,li) in KUT[v].items():
        y0,y1=Y0(v,li),Y1(v,li); yy=np.arange(y0,y1); al=np.clip(np.minimum(yy-y0,y1-yy)/14,0,1)[:,None,None]*.95
        b[y0:y1,l:r]=(np.array([112,208,255])*al+b[y0:y1,l:r]*(1-al)).astype(np.uint8)
    for i,p,x,y,_,_ in YER[v]: koy(a,p,x,y); koy(b,p,x,y)
    return a,b
def yuru(a,b,v,t):   # t: âyet içi saniye
    o=a.copy(); Q=HQ[v]; n=len(Q)
    bas=[max(0,q[1]-.04) for q in Q]; son=bas[1:]+[Q[-1][2]+.25]
    for i,(r,l,li) in KUT[v].items():
        if t<=bas[i]: break
        k=min(1,(t-bas[i])/max(.2,min(son[i]-bas[i],2.2))); y0,y1=Y0(v,li)-0,Y1(v,li)
        if k>=1: o[y0:y1,l:r]=b[y0:y1,l:r]
        else:
            e=r-(r-l+18)*k; xx=np.arange(l,r); m=(np.clip((xx-e)/18,0,1)*256).astype(np.uint16)[None,:,None]
            A=a[y0:y1,l:r].astype(np.uint16);B=b[y0:y1,l:r].astype(np.uint16); o[y0:y1,l:r]=((B*m+A*(256-m))>>8).astype(np.uint8)
    return o
def tekn(c,v):
    if BIL[v]['tek']: yaz(c,'Soluk kelimeler: kârînin bağlamak için tekrar okuduğu yer',W/2,952,23,(.45,.33,.16),it=1)
def bar(c,x,y,w,h): yuv(c,x,y,w,h,h/2); c.set_source_rgba(.70,.53,.24,.28); c.fill()
def oku(v,etiket='ŞİMDİ SEN OKU'):
    def ciz(c):
        ust(c,v,etiket,(.62,.16,.17)); meal(c,v); alt(c,'Ezberden'); tekn(c,v)
        for i,p,x,y,tb,li in YER[v]:
            if i!='g' and i>BIL[v]['tek']: bar(c,x,tb-50,p.shape[1],40)
    a=uzeri(Z,ciz)
    for i,p,x,y,_,_ in YER[v]:
        if i=='g' or i<=BIL[v]['tek']: koy(a,p,x,y)
    return a
def okuhepsi():
    uc=N>12; iki=N>4; sat=(N+2)//3 if uc else (N+1)//2 if iki else N; adim=min(140,(510 if N>10 else 480)//sat); o=.40 if adim>105 else .32 if adim>=95 else .27; y0=300+adim*.72; H_=[]
    for q in range(N):
        kol=q//sat; x=(1770-kol*565) if uc else (1740 if kol==0 else 900) if iki else 1500; gen=530 if uc else 780 if iki else 1080; H_.append((q,x,y0+(q%sat)*adim,gen))
    def ciz(c):
        ust(c,0,'ŞİMDİ SEN OKU',(.62,.16,.17),'Baştan sona'); alt(c,'Ezberden')
        for q,x,y,gen in H_:
            c.new_path(); c.arc(x-24,y-20,24,0,7); c.set_source_rgb(*YESIL); c.fill(); yaz(c,str(q+1+OF),x-24,y-10,28,(.98,.93,.80),k=1)
        yaz(c,'Hepsini baştan sona ezberden oku. Her '+('bölümün' if AD=='beyyine' else 'âyetin')+' yalnız ilk kelimesi görünüyor.',W/2,860,34,k=1)
        for q,x,y,gen in H_:
            b=BIL[q]; p,_=pw(b['k'],b['w'][b['tek']],o); r_=x-70-p.shape[1]-28; l_=x-gen
            if len(b['w'])>1: bar(c,l_,y-36,r_-l_,30)
    a=uzeri(Z,ciz)
    for q,x,y,gen in H_:
        b=BIL[q]; p,u=pw(b['k'],b['w'][b['tek']],o); koy(a,p,round(x-70-p.shape[1]),round(y-u))
    return a
def sure_(a,k):  # kalan süre çizgisi
    o=a.copy(); w=int(560*(1-k)); o[272:278,680:1240]=(170,205,225); o[272:278,960-w//2:960+w//2]=(60,45,160); return o
# --- akış ---
A=[]; t=.4
def d(v,et,sol,nk,ara=1.2,renk=YESIL):
    global t; n=len(D[v])/SR; A.append(('d',v,et,sol,nk,renk,t,t+n,t+n+ara)); t+=n+ara
def s(v,sn):
    global t; A.append(('s',v,'',None,None,None,t,t+sn,t+sn+.5)); t+=sn+.5
def tek(v,n):
    for i in range(n): d(v,'DİNLE VE TAKİP ET',f'Tekrar {i+1} / {n}',(i+1,n))
    s(v,len(D[v])/SR*1.25+1); d(v,'KONTROL ET','Kontrol',None,1.8)
def aralik(v,L): # âyet içinde kısa, âyet arasında biraz uzun
    return 1.6 if v==L[-1] else .75 if BIL[v]['gul'] else .3
def birlestir(L,n,ad):
    for i in range(n):
        for v in L: d(v,ad,f'Tekrar {i+1} / {n}',(i+1,n),aralik(v,L))
BOL=[]
if PK.get('bes'): d(N,'BESMELE','Dinle',None,1.0)
kal=list(PK['B']); 
for v in range(N):
    BOL.append((t,f'{v+1+OF}. '+('bölüm' if AD=='beyyine' else 'âyet'))); tek(v,PK['tek'])
    while kal and max(kal[0][0])==v:
        L,n=kal.pop(0); BOL.append((t,f'Birleştir: {L[0]+1+OF}–{L[-1]+1+OF}. '+('bölüm' if AD=='beyyine' else 'âyet'))); birlestir(L,n,f'BİRLEŞTİR: {L[0]+1+OF} – {L[-1]+1+OF}. '+('BÖLÜM' if AD=='beyyine' else 'ÂYET'))
BOL.append((t,'Baştan sona dinle')); birlestir(range(N),PK['son'],'BAŞTAN SONA')
BOL.append((t,'Şimdi sen oku')); s('h',sum(len(D[v]) for v in range(N))/SR*1.25+3)
BOL.append((t,'Son kontrol'))
for v in range(N): d(v,'SON KONTROL','Kontrol',None,aralik(v,range(N)))
TOP=t
if __name__=='__main__':
    if sys.argv[2]=='plan':
        print(AD,'%d:%02d'%divmod(TOP,60)); json.dump(BOL,open(f'c/{AD}.json','w'))
        ses=np.zeros(int(TOP*SR)+SR//2,np.float32)
        for x in A:
            if x[0]=='d': q=D[x[1]].copy(); f=int(.02*SR); q[:f]*=np.linspace(0,1,f); f=int(.15*SR); q[-f:]*=np.linspace(1,0,f); j=int(x[6]*SR); ses[j:j+len(q)]+=q
        ses.tofile(f'c/{AD}.pcm')
    cache={}
    def kare(T):
        i=next((j for j,x in enumerate(A) if T<x[8]),len(A)-1)
        def tam(i,T):
            x=A[i]; k=x[:5]
            if k not in cache:
                if len(cache)>3: cache.pop(next(iter(cache)))
                cache[k]=dinle(x[1],x[2],x[3],x[4],x[5]) if x[0]=='d' else okuhepsi() if x[1]=='h' else oku(x[1])
            if x[0]=='d': return yuru(*cache[k],x[1],T-x[6]) if T>x[6] else cache[k][0]
            return sure_(cache[k],np.clip((T-x[6])/(x[7]-x[6]),0,1))
        o=tam(i,T)
        g=A[i][8]-T; gec=.3
        if i+1<len(A) and g<gec: q=1-g/gec; o=cv2.addWeighted(tam(i+1,A[i][8]),q,o,1-q,0)
        return o
    if sys.argv[2]=='kare':
        for T in sys.argv[3:]: cv2.imwrite(f'/tmp/{AD}_{T}.png',kare(float(T)))
    if sys.argv[2]=='video':
        n=int(TOP*FPS); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'c/{AD}_g.mp4'],stdin=subprocess.PIPE)
        for f in range(n): p.stdin.write(kare(f/FPS).tobytes())
        p.stdin.close(); p.wait()
