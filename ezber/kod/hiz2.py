exec(open('hiz.py').read().split("D=json.load")[0])
H=json.load(open('hiz.json'))
def hz(v,seg,ws,tek):
    h=H[v]; W=T[v].split(); s,a=v.split(':'); p,q,_=h['u'][seg]; o=max(0,p-.3)
    x=np.fromfile(f'a/{int(s):03d}{int(a):03d}.raw',np.float32)[int(o*16000):int((q+.4)*16000)]; x=torch.tensor(x)[None]
    with torch.no_grad(): lp=torch.log_softmax(m((x-x.mean())/x.std()).logits,-1)
    ids=[V[c] for w in ws for c in W[w]]; al,sc=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=0); sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=0); k=x.shape[1]/lp.shape[1]/16000; i=0; R=[]
    for n,w in enumerate(ws):
        z=sp[i:i+len(W[w])]; i+=len(W[w]); R.append([w,round(o+z[0].start*k,2),round(o+z[-1].end*k,2),int(n<tek)]); print(W[w],R[-1][1],round(float(np.mean([y.score for y in z])),2),end=' | ')
    print(); h.setdefault('q',{})[str(seg)]=R
hz('3:26',0,range(0,15),0)
hz('3:26',1,range(12,20),3)
hz('9:128',1,range(5,14),4)
hz('24:35',1,range(4,15),0)
hz('24:35',2,range(12,25),3)
hz('24:35',3,range(21,32),4)
json.dump(H,open('hiz.json','w'))
