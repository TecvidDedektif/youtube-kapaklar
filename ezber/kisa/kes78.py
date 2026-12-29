import sys,json,cv2
from kes import *
ESIK=363.0
def topla2(sure,sayfalar):
    R=[[]];S=[];ac=False;bit=False
    for pn in sayfalar:
        for b,W in satirlar(pn):
            if any([o[0] for o in w]==SURE_ for w in W):
                if ac: bit=True; break
                continue
            if any(o[0]==1078 for w in W for o in w): ac=True; continue
            if not ac: continue
            for w in W:
                if w[0][5]==KAH: S.append((w,b,pn)); R.append([])
                else: R[-1].append((w,b,pn))
        if bit: break
    R=[x for x in R if x]
    for a,L in enumerate(R):
        n=len(D[f'{sure}:{a+1}'].split()); i=0
        while len(L)<n and i<len(L):
            w,b,pn=L[i]; g=[o[0] for o in w]; k=None
            if 309 in g[-4:-1] and len(g)>5: k=len(g)-1-g[::-1].index(309)
            elif g[-1]==389 and len(g)>4: k=len(g)-1
            while k and g[-1]==389 and g[k-1] in(104,109): k-=1
            if k and w[k][0]!=309 and g[-1]!=389: k=None
            if k: L[i:i+1]=[(w[k:],b,pn),(w[:k],b,pn)]; i+=1
            i+=1
    if sure==78:   # 27: 'كَانُوا' mushafta iki parça, 'لَا یَرْجُونَ' tek parça geliyor
        L=R[26]; k1,k2,k3=L[1][0],L[2][0],L[3][0]; j=[o[0] for o in k3].index(309) if 309 in [o[0] for o in k3] else None
        xs=sorted(k3,key=lambda o:-o[1]); print('27/3:',[(o[0],round(o[1],1)) for o in xs])
        sinir=ESIK; lam=[o for o in k3 if o[1]>=sinir]; yer=[o for o in k3 if o[1]<sinir]
        R[26]=[L[0],(k1+k2,*L[1][1:]),(lam,*L[3][1:]),(yer,*L[3][1:]),L[4]]
    return R,S
if __name__=='__main__':
    R,S=topla2(78,(583,584)); print([(i+1,len(x),len(D[f'78:{i+1}'].split())) for i,x in enumerate(R) if len(x)!=len(D[f'78:{i+1}'].split())],len(R),len(S))
    M=json.load(open('w/meta.json'))
    for a,L in enumerate(R,1):
        for i,(w,b,pn) in enumerate(L):
            im,u=ciz(w,b); cv2.imwrite(f'w/78_{a}_{i}.png',im); M[f'78_{a}_{i}']=dict(ust=u,f=.5)
        cv2.imwrite(f'w/gul_78_{a}.png',gul(*S[a-1][:2]))
    json.dump(M,open('w/meta.json','w'))
