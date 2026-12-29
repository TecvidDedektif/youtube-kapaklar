import cairocffi as cairo,numpy as np,cv2,json,os,math
from pdfkel import *
OL=340/633.; os.makedirs('w',exist_ok=True)
def ciz(w,b,oran=OL,pad=6):
    sy=max(o[4] for o in w); P=[]
    x0=min(o[1] for o in w)
    for g,x,y,sx,sy_,ren,_ in w:
        # yatay sıkıştırmayı aç: 1 birim = em/1000
        P.append((g,(x-x0)/sx*1000*oran,(y-b)/sy_*1000*oran,ren))
    B=[]
    for g,x,y,_ in P:
        bb=glif(g)[1]
        if bb: B.append((x+bb[0]*oran,y-bb[3]*oran,x+bb[2]*oran,y-bb[1]*oran))
    X0=min(q[0] for q in B)-pad;Y0=min(q[1] for q in B)-pad;X1=max(q[2] for q in B)+pad;Y1=max(q[3] for q in B)+pad
    Wp,Hp=math.ceil(X1-X0),math.ceil(Y1-Y0); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,Wp,Hp); c=cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    for g,x,y,ren in P:
        ox,oy=x-X0,y-Y0; cur=(0,0); c.new_path()
        for op,a in glif(g)[0]:
            a=[(ox+p[0]*oran,oy-p[1]*oran) for p in a]
            if op=='moveTo': c.move_to(*a[0])
            elif op=='lineTo': c.line_to(*a[0])
            elif op=='curveTo': c.curve_to(*a[0],*a[1],*a[2])
            elif op in('closePath','endPath'): c.close_path()
        c.set_source_rgb(*((.137,.122,.125) if ren==(0.14,0.12,0.13) else (.878,.11,.18) if ren==KIR else ren)); c.fill()
    s.flush(); a=np.ndarray((Hp,Wp,4),np.uint8,bytearray(s.get_data())).astype(np.float32); al=a[:,:,3:]; rgb=np.where(al>0,a[:,:,:3]*255/np.maximum(al,1),0)
    return np.dstack([rgb,al]).clip(0,255).astype(np.uint8),-Y0
def gul(w,b):
    im,_=ciz([w[0]],b,OL,2); h,wd=im.shape[:2]; c=np.zeros((h,wd,4),np.uint8); m=np.zeros((h,wd),np.uint8); cv2.circle(m,(wd//2,h//2),int(min(h,wd)*.40),255,-1,cv2.LINE_AA)
    c[:,:,:3]=(222,240,250); c[:,:,3]=m; al=im[:,:,3:]/255.; o=c.copy(); o[:,:,:3]=im[:,:,:3]*al+c[:,:,:3]*(1-al); o[:,:,3]=np.maximum(m,im[:,:,3]); return o
if __name__=='__main__':
    R,S=topla(); M={}
    for s in R:
        if s in(91,92): continue
        for a,L in enumerate(R[s],1):
            for i,(w,b,pn) in enumerate(L):
                ks=sorted([o for o in w if o[0]==90],key=lambda o:o[1])   # satır doldurma uzatmalarını kısalt
                if s==1 and ks:
                    at=[]; tut=0; onc=None
                    for o in ks:
                        if onc is None or o[1]-onc>9: tut=0
                        tut+=1; onc=o[1]
                        if tut>(2 if (a,i)==(1,0) else 1): at.append(o)
                    for o in sorted(at,key=lambda o:-o[1]):
                        ad=5.6*o[3]/18; w=[q if q[1]<=o[1] else (q[0],q[1]-ad,*q[2:]) for q in w if q is not o]
                im,u=ciz(w,b); cv2.imwrite(f'w/{s}_{a}_{i}.png',im); M[f'{s}_{a}_{i}']=dict(ust=u,f=.5)
            cv2.imwrite(f'w/gul_{s}_{a}.png',gul(*S[s][a-1][:2]))
    json.dump(M,open('w/meta.json','w')); print(len(M))
