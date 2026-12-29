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
# Fâtiha: besmele yalnız başta bir kere, ezber 2. âyetten (Mecit, 29 Ara 2026)
f_=P['fatiha']; f_['U']=f_['U'][1:]; f_['et']=f_['et'][1:]; f_['bes']=1; f_['of']=1; f_['B']=birlesim(6)
from veri2 import M2,B98
AD2={102:'tekasur',101:'karia',100:'adiyat',99:'zilzal',98:'beyyine',97:'kadir',96:'alak',95:'tin',94:'insirah',93:'duha'}
for s,ad in AD2.items():
    if s==98: a_,pill,Q=B98; U=[(v_,[d_],tr,nl) for v_,d_,tr,nl in Q]; et=[]; ay=[u[0].split(':')[1] for u in U]; et=[f"{y}. âyet / 8"+(f" · {ay[:i+1].count(y)}. kısım" if ay.count(y)>1 else '') for i,y in enumerate(ay)]
    else: a_,pill,L=M2[s]; U=[(f'{s}:{i+1}',[0],tr,nl) for i,(tr,nl) in enumerate(L)]; et=[f'{i+1}. âyet / {len(L)}' for i in range(len(L))]
    n=len(U); uz=s in(98,96)
    P[ad]=dict(s=s,ad=a_,pill=pill,tek=3 if uz else 4 if n>8 else 5,son=2 if uz else 3,bes=1,U=U,et=et,B=birlesim(n),kelime='bölüm' if s==98 else 'âyet')
from veri3 import ekle as _e; _e(P,birlesim)
BES=('1:1',[0],"Rahmân ve Rahîm olan Allah’ın adıyla.","In de naam van Allah, de Barmhartige, de Genadevolle.")
if __name__=='__main__':
    for k,v in P.items(): print(k,v['B'])
