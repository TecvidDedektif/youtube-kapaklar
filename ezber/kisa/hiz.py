import torch,torchaudio,numpy as np,json,re,subprocess,os
from rom import D,SU,rom
from transformers import AutoModelForCTC,AutoTokenizer
from faster_whisper import WhisperModel
n='MahmoudAshraf/mms-300m-1130-forced-aligner'
m=AutoModelForCTC.from_pretrained(n).eval(); V=AutoTokenizer.from_pretrained(n).get_vocab(); wm=WhisperModel('small',compute_type='int8')
R={}
for s in SU:
    a=1
    while f'{s}:{a}' in D:
        v=f'{s}:{a}'; W=D[v].split(); ws=[rom(w,k==len(W)-1) for k,w in enumerate(W)]; f=f'a/{s:03d}{a:03d}'
        x=torch.tensor(np.fromfile(f+'.raw',np.float32))[None]
        with torch.no_grad(): lp=torch.log_softmax(m((x-x.mean())/x.std()).logits,-1)
        ids=[V[c] for w in ws for c in w]
        al,sc=torchaudio.functional.forced_align(lp,torch.tensor([ids]),blank=0); sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=0); k=x.shape[1]/lp.shape[1]/16000; i=0; q=[]
        for w in ws:
            z=sp[i:i+len(w)]; i+=len(w); q.append((w,round(z[0].start*k,2),round(z[-1].end*k,2),round(float(np.mean([y.score for y in z])),2)))
        o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f+'.mp3','-af','silencedetect=n=-32dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
        ss=[float(z) for z in re.findall(r'silence_start: ([\d.]+)',o)]; se=[float(z) for z in re.findall(r'silence_end: ([\d.]+)',o)]; L=x.shape[1]/16000
        if len(se)<len(ss): se.append(L)
        P=[];b=0.
        for p,e in zip(ss,se):
            if p>b+.3: P.append((round(b,2),round(p,2)))
            b=e
        if b<L-.3: P.append((round(b,2),round(L,2)))
        sg,_=wm.transcribe(x[0].numpy(),language='ar',word_timestamps=True,condition_on_previous_text=False); wh=[(y.word.strip(),round(y.start,1)) for g in sg for y in g.words]
        R[v]={'k':q,'p':P,'w':wh}
        gap=[(q[j][0],round((q[j+1][1] if j+1<len(q) else P[-1][1])-q[j][1],1)) for j in range(len(q))]
        fl=''
        if len(P)>1: fl+=' DURAK%d'%len(P)
        if len(wh)>len(W)+1: fl+=' FAZLA%d'%(len(wh)-len(W))
        if max(g[1] for g in gap)>3.2: fl+=' UZUN'+str([g for g in gap if g[1]>3.2])
        if min(z[3] for z in q)<.12: fl+=' ZAYIF'+str([(z[0],z[3]) for z in q if z[3]<.12])
        print(v,len(W),P,fl,(' '.join(w for w,_ in wh) if fl else ''),flush=True); a+=1
json.dump(R,open('hiz.json','w'))
