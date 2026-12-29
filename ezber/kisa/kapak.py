import cv2,numpy as np,json,subprocess,cairocffi as cairo,sys
sys.path.insert(0,'/home/claude/nebe/sablon/kod')
W,H=1280,720; PX=500
M=json.load(open('w/meta.json')); MT={}
KOYU=(.20,.14,.06)
def yuv(c,x,y,w,h,r):
    p=np.pi; c.new_sub_path(); c.arc(x+w-r,y+r,r,-p/2,0); c.arc(x+w-r,y+h-r,r,0,p/2); c.arc(x+r,y+h-r,r,p/2,p); c.arc(x+r,y+r,r,p,1.5*p); c.close_path()
def F(c,b,it=0,k=0): c.select_font_face('Lora',cairo.FONT_SLANT_ITALIC if it else 0,k); c.set_font_size(b)
def yaz(c,t,x,y,b,r=KOYU,h='o',it=0,k=0,ara=0):
    F(c,b,it,k); w=c.text_extents(t)[4]+ara*(len(t)-1); x=x-w/2 if h=='o' else x; c.set_source_rgb(*r)
    for q in (t if ara else [t]): c.move_to(x,y); c.show_text(q); x+=c.text_extents(q)[4]+ara
def al(k,i,o,tah=0):
    m=(MT if tah else M)[f'{k}_{i}']; p=cv2.imread((f'../taha/k/w_{k}_{i}.png' if tah else f'w/{k}_{i}.png'),-1); f=m['f']*o
    return cv2.resize(p,None,fx=f,fy=f,interpolation=cv2.INTER_AREA),round(m['ust']*f)
def koy(a,p,x,y):
    y0=max(0,-y); p=p[y0:]; y=max(0,y); h,w=p.shape[:2]; r=a[y:y+h,x:x+w]; q=p[:,:,3:]/255.; a[y:y+h,x:x+w]=(p[:,:,:3]*q+r*(1-q)).astype(np.uint8)
def yap(ad,bas,alt,k,sat1,sat2,tr,nl,kari,tah=0,rozet='EZBER VİDEOSU'):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    g=cairo.RadialGradient(PX/2,300,40,PX/2,340,620); g.add_color_stop_rgb(0,.07,.42,.53); g.add_color_stop_rgb(1,.02,.17,.25); c.set_source(g); c.rectangle(0,0,PX,H); c.fill()
    c.set_source_rgb(.85,.69,.40); c.set_line_width(1.5); c.rectangle(18,18,PX-44,H-36); c.stroke()
    cx=PX+(W-PX)/2; g=cairo.RadialGradient(cx,300,40,cx,330,560); g.add_color_stop_rgb(0,.99,.965,.90); g.add_color_stop_rgb(1,.93,.86,.72); c.set_source(g); c.rectangle(PX,0,W-PX,H); c.fill()
    c.set_source_rgb(.74,.56,.32); c.rectangle(PX-8,0,16,H); c.fill()
    c.set_source_rgb(.16,.11,.06); c.set_line_width(3); c.rectangle(PX+30,20,W-PX-50,H-40); c.stroke(); c.set_source_rgb(.74,.56,.32); c.set_line_width(8); c.rectangle(PX+40,30,W-PX-70,H-60); c.stroke()
    F(c,30,0,1); rw=c.text_extents(rozet)[4]+2*(len(rozet)-1); yuv(c,44,120,rw+48,56,28); g=cairo.LinearGradient(0,120,0,176); g.add_color_stop_rgb(0,.98,.86,.55); g.add_color_stop_rgb(1,.86,.66,.32); c.set_source(g); c.fill(); yaz(c,rozet,68,159,30,(.03,.2,.28),'l',k=1,ara=2)
    fs=112
    while 1:
        F(c,fs,0,1)
        if max(c.text_extents(q)[4] for q in bas)<=400: break
        fs-=1
    y=186+fs*.98
    for q in bas: yaz(c,q,42,y+4,fs,(.01,.1,.15),'l',k=1); yaz(c,q,42,y,fs,(1,.97,.88),'l',k=1); y+=fs*1.02
    y+=52-fs*.72; yaz(c,alt,44,y,50,(.96,.80,.45),'l',k=1)
    yaz(c,'Dinle · Oku · Ezberle',44,610,34,(1,.97,.88),'l'); yaz(c,'Luister · Lees · Leer uit het hoofd',44,650,24,(.85,.90,.90),'l',it=1)
    # Arapça
    def satir(ws,tb,o,vurgu,bar=()):
        L=[al(*i,o) for i in ws]; ar=60*o; w=sum(p.shape[1] for p,_ in L)+ar*(len(L)-1)+sum(b+ar for b in bar); x=cx+w/2; out=[]
        for p,u in L:
            x-=p.shape[1]
            if vurgu: c.set_source_rgba(1,.80,.42,.95); yuv(c,x-7,tb-222*o,p.shape[1]+14,313*o,8); c.fill()
            out.append((p,round(x),tb-u)); x-=ar
        for b in bar: x-=b; yuv(c,x,tb-70*o-14,b,28,14); c.set_source_rgba(.70,.53,.24,.38); c.fill(); x-=ar
        return out
    def en(ws,o,bar=()): return sum(al(*i,o)[0].shape[1] for i in ws)+60*o*(len(ws)-1+len(bar))+sum(bar)
    o=.55
    while max(en(sat1,o),en(sat2,o,(150,110)))>640: o-=.01
    K=satir(sat1,235,o,1)+satir(sat2,235+round(330*o),o,0,(150,110))
    y=532; 
    for t in tr: yaz(c,t,cx,y,36,k=1); y+=44
    y+=2; yaz(c,nl,cx,y,25,(.40,.31,.18),it=1); yaz(c,kari,cx,664,20,(.45,.33,.16),ara=2)
    s.flush(); a=np.ndarray((H,W,4),np.uint8,bytearray(s.get_data()))[:,:,:3].copy()
    for p,x,yy in K: koy(a,p,x,yy)
    cv2.imwrite('/tmp/kp.png',a); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/kp.png','-q:v','2',f'/home/claude/youtube-kapaklar/ezber/kisa/{ad}.jpg'],check=True)

from veri import P
from rom import D
KM={'fatiha':(['“Hamd, âlemlerin Rabbi','Allah’a mahsustur.”'],'“Alle lof is aan Allah, de Heer der werelden.”'),'nas':(['“De ki: İnsanların','Rabbine sığınırım…”'],'“Ik zoek toevlucht bij de Heer van de mensen…”'),
'felak':(['“De ki: Sabahın','Rabbine sığınırım…”'],'“Ik zoek toevlucht bij de Heer van de dageraad…”'),'ihlas':(['“De ki:','O Allah birdir.”'],'“Zeg: Hij is Allah, de Ene.”'),'tebbet':(['“Ebû Leheb’in','iki eli kurusun!”'],'“Mogen de handen van Aboe Lahab vergaan!”'),
'nasr':(['“Allah’ın yardımı','ve fetih geldiği zaman…”'],'“Wanneer de hulp van Allah komt…”'),'kafirun':(['“Sizin dininiz size,','benim dinim banadır.”'],'“Voor jullie jullie godsdienst en voor mij de mijne.”'),'kevser':(['“Şüphesiz biz sana','Kevser’i verdik.”'],'“Voorwaar, Wij hebben jou al-Kawthar gegeven.”'),
'maun':(['“Dini yalanlayanı','gördün mü?”'],'“Heb je hem gezien die de godsdienst loochent?”'),'kureys':(['“Bu evin Rabbine','kulluk etsinler.”'],'“Laten zij de Heer van dit Huis aanbidden.”'),'fil':(['“Rabbinin fil sahiplerine','ne yaptığını görmedin mi?”'],'“Wat deed jouw Heer met de mensen van de olifant?”'),
'humeze':(['“Arkadan çekiştiren herkesin','vay hâline!”'],'“Wee iedere lasteraar en spotter!”'),'asr':(['“Asra yemin olsun ki','insan ziyan içindedir.”'],'“Voorwaar, de mens lijdt verlies.”'),
'tekasur':(['“Çoklukla övünmek','sizi oyaladı.”'],'“De wedijver om meer heeft jullie afgeleid.”'),'karia':(['“Nedir o','kapı çalan?”'],'“Wat is de Slaande?”'),'adiyat':(['“İnsan, Rabbine karşı','pek nankördür.”'],'“De mens is ondankbaar jegens zijn Heer.”'),
'zilzal':(['“Yeryüzü şiddetle','sarsıldığı zaman…”'],'“Wanneer de aarde wordt geschud…”'),'beyyine':(['“Onlar yaratıkların','en hayırlısıdır.”'],'“Zij zijn de besten van de schepselen.”'),'kadir':(['“Kadir gecesi bin aydan','daha hayırlıdır.”'],'“De Nacht van al-Qadr is beter dan duizend maanden.”'),
'alak':(['“Yaratan Rabbinin','adıyla oku!”'],'“Lees, in de naam van jouw Heer Die schiep.”'),'tin':(['“Biz insanı en güzel','biçimde yarattık.”'],'“Wij hebben de mens in de mooiste vorm geschapen.”'),'insirah':(['“Zorlukla beraber','bir kolaylık vardır.”'],'“Met de moeite komt verlichting.”'),'duha':(['“Rabbin seni bırakmadı','ve sana darılmadı.”'],'“Jouw Heer heeft jou niet verlaten.”')}
import os; os.makedirs('/home/claude/youtube-kapaklar/ezber/kisa',exist_ok=True)
BUY=lambda t:t.replace('i','İ').replace('ı','I').upper()
for ad,p in P.items():
    s_=p['s']; bas=2 if s_==1 else 1; W3=[(f'{s_}_{a}',i) for a in range(bas,4) if f'{s_}:{a}' in D for i in range(len(D[f'{s_}:{a}'].split()))]
    n=max(int(k.split(':')[1]) for k in D if k.startswith(f'{s_}:'))
    if ad=='karia': W3=[W3[0],None,W3[1]]
    yap(ad,[BUY(p['ad'].split()[0]),'SÛRESİ'],f'{n} âyet',None,[q for q in W3[:2] if q],W3[2:3],*KM[ad],'KÂRÎ: ALİ EL-HUZEYFÎ')
f=[f'/home/claude/youtube-kapaklar/ezber/kisa/{a}.jpg' for a in P]; I=[cv2.resize(cv2.imread(q),(512,288),interpolation=3) for q in f]; I+=[I[0]*0]*(-len(I)%4); cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
