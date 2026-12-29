import torch,torchaudio,numpy as np,json
from rom import D,rom
from transformers import AutoModelForCTC,AutoTokenizer
n='MahmoudAshraf/mms-300m-1130-forced-aligner'; m=AutoModelForCTC.from_pretrained(n).eval(); V=AutoTokenizer.from_pretrained(n).get_vocab()
H=json.load(open('hiz_ham.json')); O={}
def par(v,seg,ws,tek):
    W=D[v].split(); p,q=H[v]['p'][seg]; s,a=v.split(':'); o=max(0,p-.3); x=np.fromfile(f'a/{int(s):03d}{int(a):03d}.raw',np.float32)[int(o*16000):int((q+.4)*16000)]; x=torch.tensor(x)[None]
    R_=[rom(W[w],w==len(W)-1) for w in ws]
    with torch.no_grad(): lp=torch.log_softmax(m((x-x.mean())/x.std()).logits,-1)
    al,sc=torchaudio.functional.forced_align(lp,torch.tensor([[V[c] for w in R_ for c in w]]),blank=0); sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=0); k=x.shape[1]/lp.shape[1]/16000; i=0; r=[]
    for j,(w,t) in enumerate(zip(ws,R_)):
        z=sp[i:i+len(t)]; i+=len(t); r.append([w,round(o+z[0].start*k,2),round(o+z[-1].end*k,2),int(j<tek)]); print(t,r[-1][1],round(float(np.mean([y.score for y in z])),2),end=' | ')
    print(); return r
S={'98:5':[(0,range(0,13),0),(1,range(13,16),0)],'98:6':[(0,range(0,12),0),(1,range(12,16),0)],'98:8':[(0,range(0,12),0),(1,range(9,17),3),(2,range(17,21),0)]}
G=json.load(open('hiz.json'))
for v,L in S.items():
    h=dict(k=H[v]['k'],u=[],q={})
    for seg,ws,tek in L: r=par(v,seg,list(ws),tek); h['u'].append((*H[v]['p'][seg],[z[0] for z in r])); h['q'][str(seg)]=r
    G[v]=h
json.dump(G,open('hiz.json.y','w')); import os; os.replace('hiz.json.y','hiz.json')
