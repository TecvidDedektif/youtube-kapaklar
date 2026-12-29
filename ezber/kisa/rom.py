import json,re
D=json.load(open('/home/claude/ez/diyanet.json'))
SU=[1]+list(range(114,92,-1))
C={'ب':'b','ت':'t','ث':'th','ج':'j','ح':'h','خ':'kh','د':'d','ذ':'th','ر':'r','ز':'z','س':'s','ش':'sh','ص':'s','ض':'d','ط':'t','ظ':'th','ع':"'",'غ':'gh','ف':'f','ق':'q','ك':'k','ک':'k','ل':'l','م':'m','ن':'n','ه':'h','ة':'h','ۀ':'h'}
H={'\u064e':'a','\u064f':'u','\u0650':'i','\u064b':'an','\u064c':'un','\u064d':'in','\u0670':'a','\u0656':'i','\u0657':'u','\u08f0':'an','\u08f1':'un','\u08f2':'in'}
def rom(w,son):
    o='' ; L=list(w); i=0; onceki=''
    while i<len(L):
        ch=L[i]; h=[]; j=i+1
        while j<len(L) and re.match(r'[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d0-\u08ff\u0640]',L[j]): h.append(L[j]); j+=1
        v=''.join(H.get(x,'') for x in h if x!='\u0651'); sed='\u0651' in h
        if ch in 'اآأإٱىئؤءوی ي'.replace(' ',''):
            if ch in 'ویيى':
                c='w' if ch=='و' else 'y'
                if v or sed or '\u0652' in h:
                    if v and v[0] in 'au' and not ('\u064e' in h or '\u064f' in h or '\u064c' in h) and v=='a' : o+='a' if not o.endswith('a') else ''
                    else: o+=c*(2 if sed else 1)+v
                elif onceki in('u','i','a') : pass
            else: o+=v
        elif ch in C:
            if ch=='ة' and v and not son: o+='t'+v
            elif ch=='ل' and not v and not sed and '\u0652' not in h and i+1<len(L): pass   # şemsî lâm
            else: o+=(C[ch]*2 if sed and i>0 and len(C[ch])==1 else C[ch])+v
        onceki=o[-1:] ; i=j
    o=o.replace("''","'").strip("'") if len(o)>2 else o
    if son:
        if re.search(r'\u0670[\u06d6-\u06ed\u08d0-\u08ff\u0610-\u061a]*$',w): o+='' if o.endswith('a') else 'a'
        elif o.endswith('an') and '\u064b' in w: o=o[:-1]
        elif re.search('ا[^ء-ي]*$',w): pass
        else: o=re.sub(r'(un|in|an|[uia])$','',o)
    return o or 'a'
if __name__=='__main__':
    for s in SU:
        a=1
        while f'{s}:{a}' in D:
            W=D[f'{s}:{a}'].split(); print(s,a,len(W),' '.join(W),'|',' '.join(rom(w,k==len(W)-1) for k,w in enumerate(W))); a+=1
