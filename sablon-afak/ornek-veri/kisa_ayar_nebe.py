import json
a,b,c=['/home/claude/stok%d/cikti/n-'%i for i in (14,15,16)]; B=json.load(open('ayar.json'))['ayet_bas']
PR=json.load(open('ayar.json'))['parcalar']
GOLD={'neyi','büyük','haberi','döşek,','kazık','çifter','dinlenme','örtü','çalışıp','kazanma','yedi','kat','kandil'}
def A(v,_m,k,kb,cx,**e):
    q=[[' '.join('*'+w+'*' if w in GOLD else w for w in m.replace('(Orada) ','').split()),t-B[v-1]] for m,t in PR[str(v)]]
    return dict(bas=B[v-1],parca=q,klip=k,kb=kb,cx=cx if isinstance(cx,list) else [cx,cx],**e)
P=[dict(tur='okuma',kayit=[4.95,16.48],ayetler=[
 A(1,'Birbirlerine *neyi* soruyorlar?',c+'samanyolu/14955.mp4',0,[.36,.42],ust='Kur’ân soruyor',uy=760),A(2,'O *büyük* *haberi* mi?',b+'sis-dag/93914.mp4',4,[.45,.5])]),
 dict(tur='kart',sure=2.2,klip=b+'sis-dag/30850.mp4',kb=14,cx=[.515,.515],z1=1.2,yazilar=[dict(t0=.1,m='Önce *etrafına* *bak*',y=960,b=200)]),
 dict(tur='okuma',kayit=[28.5,62.82],ayetler=[
 A(6,'Biz yeryüzünü bir *döşek,*',a+'yeryuzu/232562.mp4',5,[.32,.45]),A(7,'dağları da birer *kazık* yapmadık mı?',a+'daglar/22512.mp4',2,.56),
 A(8,'Sizi *çifter* *çifter* yarattık.',a+'kuslar/44017.mp4',0,[.385,.385],z1=1.0),A(9,'Uykunuzu bir *dinlenme* kıldık.',c+'gol/188595.mp4',3,[.5,.58]),
 A(10,'Geceyi bir *örtü* yaptık.',a+'gece-sehir/218016.mp4',1.2,[.31,.42],z1=1.0),A(11,'*Gündüzü* de çalışıp kazanma zamanı kıldık.',a+'gunduz/66810.mp4',4,[.55,.45]),
 A(12,'Üstünüzde *yedi* *kat* sağlam göğü bina ettik.',a+'gokyuzu/209898.mp4',0,[.4,.5]),A(13,'Alev alev yanan bir *kandil* yarattık.',a+'gunes/22441.mp4',1,.5,z1=1.18)]),
 dict(tur='kart',sure=6.4,klip=a+'daglar/22512.mp4',kb=9,cx=[.56,.56],z1=1.1,yazilar=[dict(t0=.1,t1=2.3,m='Peki o *büyük* *haber* ne?',y=960,b=190),
  dict(t0=2.45,m='Nebe Sûresi',y=900,b=210,altin=1),dict(t0=2.6,m='Mansûr es-Sâlimî',y=1040,b=46,aile='Poppins'),dict(t0=3.1,m='Tamamı aşağıdaki videoda',y=1240,b=60,aile='Poppins')])]
json.dump(dict(tarz='buyuk',parcalar=P,ok_son=3.1,kapak=dict(klip=a+'daglar/22512.mp4',kb=6,cx=.56,yazilar=[dict(m='O büyük haber ne?',y=880,b=112),dict(m='Nebe Sûresi',y=1040,b=220,altin=1)])),open('kisa.json','w'),ensure_ascii=False,indent=1)
