import pymupdf,json,collections,io
from fontTools.cffLib import CFFFontSet
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
d=pymupdf.open('/mnt/user-data/uploads/8c4c7a92-kuran.pdf')
n,ext,_,buf=d.extract_font(2496); fs=CFFFontSet(); fs.decompile(io.BytesIO(buf),None); top=fs[0]; cs=top.CharStrings; order=top.charset
print(n,ext,len(buf),len(order),top.rawDict.get('FontMatrix'),getattr(top,'FDArray',None) and top.FDArray[0].rawDict.get('FontMatrix'))
_g={}
def glif(g):
    if g not in _g:
        r=RecordingPen(); c=cs['cid%05d'%g]; c.draw(r); b=BoundsPen(None); cs['cid%05d'%g].draw(b); _g[g]=(r.value,b.bounds)
    return _g[g]
def sayfa(pn):
    """satırlar: [(taban, [(gid,x,y,sx,sy,renk),...akış sırası])]"""
    O=[]
    for t in d[pn-1].get_texttrace():
        if not t['font'].startswith('Suleyman'): continue
        for c in t['chars']: O.append((c[1],c[2][0],c[2][1],t['size'],c[3][3]-c[3][1],tuple(round(x,2) for x in t['color']),t['seqno']))
    return O

from rom import D
KAH=(0.51,0.42,0.29); KIR=(0.87,0.11,0.25)
SURE_=[105,67,104,75,378,105,334]
def satirlar(pn):
    O=[o for o in sayfa(pn) if o[5]!=(1.0,1.0,1.0) and o[2]>60 and o[2]<740]
    H=collections.Counter(round(o[2],1) for o in O if o[0]==1 or o[5]==KAH)
    for o in O:
        if o[0]==1078: H[round(o[2],1)]+=5
    tb=[]
    for y,n in sorted(H.items(),key=lambda q:-q[1]):
        if all(abs(y-b)>25 for b in tb): tb.append(y)
    tb.sort(); L={b:[] for b in tb}; grup={}; g=0
    for o in O:
        if o[0]==1: g+=1; continue
        b=min(tb,key=lambda b:abs((o[2]+4)-b))
        if o[2]-b>20 or o[2]-b<-28: continue
        if o[5]==KAH: g+=1; grup.setdefault((b,g),[]).append(o); g+=1; continue
        grup.setdefault((b,g),[]).append(o)
    for (b,_),c in grup.items(): L[b].append(c)
    return [(b,sorted(L[b],key=lambda c:-max([o[1] for o in c if abs(o[2]-b)<.6 and o[5]!=KIR or o[5]==KAH] or [o[1] for o in c if abs(o[2]-b)<.6] or [o[1] for o in c]))) for b in tb]
def topla():
    """{sûre:[ [kelime glifleri...] âyet âyet ]} , {sûre:[madalyon]}"""
    R={};S={};sira=[1]+list(range(91,115)); si=-1; ac=False
    for pn in [2]+list(range(596,607)):
        for b,W in satirlar(pn):
            if any([o[0] for o in w]==SURE_ for w in W): ac=False; continue
            if pn==2:
                if b<240: continue
                if b>540: ac=False; continue
                if not ac: ac=True; si=0; s=1; R[s]=[[]];S[s]=[]
            elif any(o[0]==1078 for w in W for o in w):
                si+=1; s=sira[si]; R[s]=[[]];S[s]=[]; ac=True; continue
            if not ac: continue
            for w in W:
                if w[0][5]==KAH: S[s].append((w,b,pn)); R[s].append([])
                else: R[s][-1].append((w,b,pn))
    R={k:[x for x in v if x] for k,v in R.items()}
    for s in R:
        for a,L in enumerate(R[s]):
            n=len(D[f'{s}:{a+1}'].split()); i=0
            while len(L)<n and i<len(L):
                w,b,pn=L[i]; g=[o[0] for o in w]; k=None
                if 309 in g[-4:-1] and len(g)>5: k=len(g)-1-g[::-1].index(309)
                elif g[-1]==389 and len(g)>4: k=len(g)-1; 
                while k and g[-1]==389 and g[k-1] in(104,109): k-=1
                if k and w[k][0]!=309 and g[-1]!=389: k=None
                if k: L[i:i+1]=[(w[k:],b,pn),(w[:k],b,pn)]; i+=1
                i+=1
    return R,S
if __name__=='__main__':
    R,S=topla()
    for s in R:
        n=0
        while f'{s}:{n+1}' in D: n+=1
        print(s,'âyet',len(R[s]),n,'gül',len(S[s]),'' if [len(x) for x in R[s]]==[len(D[f'{s}:{i+1}'].split()) for i in range(n)] else ('KELİME FARKI',[len(x) for x in R[s]],[len(D[f'{s}:{i+1}'].split()) for i in range(n)]))
