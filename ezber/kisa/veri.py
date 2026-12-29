import json
from veri1 import M
D=json.load(open('/home/claude/ez/diyanet.json'))
AD={1:'fatiha',114:'nas',113:'felak',112:'ihlas',111:'tebbet',110:'nasr',109:'kafirun',108:'kevser',107:'maun',106:'kureys',105:'fil',104:'humeze',103:'asr'}
def birlesim(n):
    if n<=4: return [(tuple(range(k+1)),2) for k in range(1,n-1)]
    g=[];i=0
    while i<n:
        b=3 if n-i not in(4,2) else (4 if n-i==4 and n!=4 and False else 2); g.append(tuple(range(i,min(n,i+b)))); i+=b
    if len(g[-1])==1: g[-2]+=g[-1]; g.pop()
    B=[]
    for j,c in enumerate(g):
        for k in range(2,len(c)): B.append((c[:k],1))
        B.append((c,2))
        if 0<j<len(g)-1: B.append((tuple(range(c[-1]+1)),1))
    return B
P={}
for s,ad in AD.items():
    a_,pill,L=M[s]; n=len(L)
    P[ad]=dict(s=s,ad=a_,pill=pill,tek=5,son=3,bes=int(s!=1),U=[(f'{s}:{i+1}',[0],tr,nl) for i,(tr,nl) in enumerate(L)],et=[f'{i+1}. âyet / {n}' for i in range(n)],B=birlesim(n))
BES=('1:1',[0],"Rahmân ve Rahîm olan Allah’ın adıyla.","In de naam van Allah, de Barmhartige, de Genadevolle.")
if __name__=='__main__':
    for k,v in P.items(): print(k,v['B'])
