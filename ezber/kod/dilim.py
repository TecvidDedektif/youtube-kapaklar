import cv2,numpy as np,json,re,sys
D=json.load(open('diyanet.json'))
G={'amener':(['2_0','2_1','2_2','2_3','2_4'],['2:285','2:286']),'kursi':(['2_5','2_6','2_7'],['2:255']),'besmele':(['2_8'],['1:1']),
 'b1':(['2_9'],['2:1']),'b2':(['2_10'],['2:2']),'b3':(['2_11'],['2:3']),'b4':(['2_12'],['2:4']),'b5':(['2_13'],['2:5']),
 'hasr':(['59_0','59_1','59_2'],['59:22','59:23','59:24']),'imran':(['3_2','3_3','3_4','3_5'],['3:26','3:27']),'tevbe':(['9_1','9_2','9_3'],['9:128','9:129']),'nur':(['24_0','24_1','24_2'],['24:35'])}
def paw(w):
    w=w.replace('شَیْءٍ','شَیْ'); t=re.sub(r'[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d0-\u08ff\u0640]','',w); n=[];c=''
    for ch in t:
        if ch=='ء':
            if c: n.append(c); c=''
            n.append('ء'); continue
        c+=ch
        if ch in 'اآأإٱدذرزوؤة': n.append(c); c=''
    if c: n.append(c)
    return n
def cc(f):
    im=cv2.imread(f's/{f}.png'); b,g,r=[im[:,:,i].astype(np.float32) for i in range(3)]
    al=np.clip((165-g)/105,0,1); al=np.maximum(al,np.clip((r-g-42)/75,0,1)*(g-b<30))
    al[:, :220]=0; al[:, 3640:]=0; al[845:]=0
    # gül: kahverengi dolu alan
    kah=((abs(r-125)<28)&(abs(g-100)<28)&(abs(b-68)<30)).astype(np.uint8); kah[:, :215]=0; kah[:, 3640:]=0; kah[840:]=0; kah=cv2.morphologyEx(kah,cv2.MORPH_OPEN,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(kah); gul=[]
    for i in range(1,n):
        if st[i][4]>2500: gul.append(st[i])
    if gul:
        x0=min(s[0] for s in gul);x1=max(s[0]+s[2] for s in gul);y0=min(s[1] for s in gul);y1=max(s[1]+s[3] for s in gul); al[y0-14:y1+14,x0-14:x1+14]=0; gul=(int(x0-6),int(y0-6),int(x1+6),int(y1+6))
    m=(al>.35).astype(np.uint8); n,lab,st,cen=cv2.connectedComponentsWithStats(m,connectivity=8)
    return im,al,lab,st,cen,gul
def satirlar(al):
    m=(al>.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    # uzun harflerin (elif, lâm) alt ucu = taban; çok harfli satırlar için yoğun bandın alt kenarı
    p=m.sum(1).astype(np.float32); p=cv2.GaussianBlur(p.reshape(-1,1),(1,9),0).ravel()
    ust=[st[i] for i in range(1,n) if st[i][3]>95 and st[i][4]>700]
    if not ust: return []
    B=sorted([s_[1]+s_[3]/2 for s_ in ust]); G=[[B[0]]]
    for y in B[1:]:
        if y-G[-1][-1]>120: G.append([y])
        else: G[-1].append(y)
    R=[]
    for g in G:
        c=int(np.median(g)); lo,hi=max(0,c-40),min(len(p),c+110); y=lo+int(p[lo:hi].argmax()); e=y
        while e<len(p)-1 and p[e+1]>.5*p[y]: e+=1
        R.append(e)
    return R
if __name__=='__main__':
    for k,(F,V) in G.items():
        exp=[]
        for v in V:
            W=D[v].split() if v!='1:1' else 'بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحٖیمِ'.split()
            for i,w in enumerate(W): exp+= [(v,i,q) for q in paw(w)]
        tot=0; s=''
        for f in F:
            im,al,lab,st,cen,gul=cc(f); T=satirlar(al)
            for t in T:
                ids=[i for i in range(1,len(st)) if st[i][4]>150 and np.any(lab[t-14:t-2,st[i][0]:st[i][0]+st[i][2]]==i)]
                s+=f' {f}@{t}:{len(ids)}'; tot+=len(ids)
        print(k,'beklenen',len(exp),'bulunan',tot,s)
