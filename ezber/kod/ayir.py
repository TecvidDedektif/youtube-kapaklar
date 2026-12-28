from dilim import *
import os
WAQ='\u06d6\u06d7\u06d8\u06d9\u06da\u06db\u06dc\u0615\u0617\u08de'
meta={}
for k,(F,V) in G.items():
    exp=[];Wd=[]
    for v in V:
        T_=D[v].split() if v!='1:1' else 'بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحٖیمِ'.split()
        for i,w in enumerate(T_):
            Wd.append((v,i,w)); exp+=[(len(Wd)-1,q) for q in paw(w)]
    e=0
    for f in F:
        im,al,lab,st,cen,gul=cc(f); T=satirlar(al); N=len(st)
        for li,t in enumerate(T):
            ids=[i for i in range(1,N) if st[i][4]>150 and not(st[i][2]<30 and st[i][3]<30) and np.any(lab[t-14:t-2,st[i][0]:st[i][0]+st[i][2]]==i)]
            ids.sort(key=lambda i:-(st[i][0]+st[i][2]))
            gr={}; el=[]; el2=[]
            for i in ids:
                wi,q=exp[e]; e+=1; gr.setdefault(wi,[]).append(i)
                if q=='ا': el.append(st[i][3])
                elif q.endswith('ا') and 'ل' not in q: el2.append(st[i][3]*.985)
            eh=float(np.median(el or el2 or [130.]))
            y0=t-235 if li==0 else (T[li-1]+112); y1=t+(112 if li+1<len(T) else 150)
            def kirmizi(i):
                x,y,w,h,a=st[i]; b,g_,r=im[y:y+h,x:x+w][lab[y:y+h,x:x+w]==i].mean(0); return r-g_>70
            def icinde(i):
                c=cen[i][1]; k_=kirmizi(i); u=T[li-1]+(90 if k_ else 108) if li else t-300; a_=t+(90 if k_ else 108) if li+1<len(T) else t+150
                return u<=c<a_
            kal=[i for i in range(1,N) if i not in ids and st[i][4]>12 and st[i][2]<420 and icinde(i)]
            # uzaklık haritaları
            ws=sorted(gr); dm={}
            for wi in ws:
                m=np.isin(lab[max(0,y0-60):y1+60],gr[wi]); dm[wi]=m
            Y=max(0,y0-60); pix={wi:np.argwhere(dm[wi][::3,::3])*3 for wi in ws}
            for i in kal:
                x,y,w,h,a=st[i]; px=np.argwhere(lab[y:y+h,x:x+w]==i)[::3]+[y-Y,x]
                b,g_,r=im[y:y+h,x:x+w][lab[y:y+h,x:x+w]==i].mean(0); kir=r-g_>70
                best=None
                # siyah ama kırmızı kelimenin parçası olmayanlar vs.
                medd=kir and w>70 and h<45
                aday=ws
                if kir and not medd and cen[i][1]<t-120:
                    wq=[wi for wi in ws if any(c in Wd[wi][2] for c in WAQ) ]
                    if wq and w<105 : 
                        # Allah lafzının kırmızı harekeleri waqf sayılmasın
                        yakin=min(ws,key=lambda wi:np.min(np.hypot((pix[wi][:,1]-cen[i][0])*1.6,pix[wi][:,0]-(cen[i][1]-Y))))
                        red=any(kirmizi(j) for j in gr[yakin] if st[j][4]>600)
                        if not(red and h<62 and cen[i][1]>t-190) and not(red and w<26 and h>22): aday=wq
                for wi in aday:
                    P=pix[wi]; dd=np.hypot((P[:,1][None]-px[:,1][:,None])*1.7,(P[:,0][None]-px[:,0][:,None])).min()
                    X0=min(st[j][0] for j in gr[wi]);X1=max(st[j][0]+st[j][2] for j in gr[wi]); out=max(0,X0-cen[i][0],cen[i][0]-X1)
                    c=dd+out*1.2
                    if best is None or c<best[0]: best=(c,wi)
                if f=='2_10' and kir and cen[i][1]<t-120 and w<80 and aday!=ws: best=(best[0],min(wq) if cen[i][0]>1960 else (wq[1] if cen[i][0]>1500 else wq[-1]))
                if best[0]>900: print('atildi',f,li,st[i],round(best[0]),Wd[best[1]][2]); continue
                gr[best[1]]=gr[best[1]]+[i]
            for wi,L in gr.items():
                m=cv2.dilate(np.isin(lab,L).astype(np.uint8),np.ones((5,5))); a=np.where(m>0,al,0)
                ys,xs=np.where(a>.2); A,B,C,Dd=max(0,ys.min()-3),ys.max()+4,xs.min()-3,xs.max()+4
                sub=im[A:B,C:Dd]; o=np.zeros(sub.shape[:2]+(4,),np.uint8); o[:,:,3]=(a[A:B,C:Dd]*255).astype(np.uint8)
                rk=(sub[:,:,2].astype(int)-sub[:,:,1]>70)&(sub[:,:,2]>140); rk=cv2.medianBlur(rk.astype(np.uint8),5)>0
                o[:,:,:3]=np.where(rk[:,:,None],np.array([48,38,226]),np.array([24,29,33]))
                v,i,w=Wd[wi]; ad=f'{v.replace(":","_")}_{i}'; cv2.imwrite(f'w/{ad}.png',o)
                meta[ad]=dict(ust=int(t-3-A),f=170/eh,n=len(L),kay=f'{f}/{li}')
        if gul:
            x0,y0,x1,y1=gul; g=im[y0:y1,x0:x1]; m=np.zeros(g.shape[:2],np.uint8); c=(g[:,:,2].astype(int)<178).astype(np.uint8); cs,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea); cv2.drawContours(m,[c],-1,255,-1); m=cv2.erode(m,np.ones((3,3))); m=cv2.GaussianBlur(m,(3,3),0); x,y,w_,h=cv2.boundingRect(c)
            v=Wd[exp[e-1][0]][0]; cv2.imwrite(f'w/gul_{v.replace(":","_")}.png',np.dstack([g,m])[y:y+h,x:x+w_])
    assert e==len(exp),(k,e,len(exp))
import shutil
for a,b in ((1,3),(2,4),(3,5),(4,6)): shutil.copy(f'w/59_22_{b}.png',f'w/2_255_{a}.png'); meta[f'2_255_{a}']=dict(meta[f'59_22_{b}'])
json.dump(meta,open('w/meta.json','w')); print(len(meta))
