import cv2,numpy as np,glob,os,re
S=2.0
sc={}
def oku(im,adet=14):
    m=0
    for b in range(adet):
        x=int((b*40+20)*1568/1920)
        if im[8,x].mean()>128: m|=1<<b
    return m
for f in sorted(glob.glob('/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-17984971[5-9]*.jpg')+glob.glob('/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-17984972*.jpg')):
    im=cv2.imread(f)
    if im.shape[1]!=1568 or im[8,1500].mean()>30: continue
    m=oku(im); y=m&1; yb=225 if m&8192 else 270; r=(m&8191)>>1; n,i=r>>4,r&15
    k=1568/1920; z=1900/870*k; a=im[round(30*k):round((30+840.8)*k), :round(1900*k)]
    a=cv2.resize(a,(round(870*S),round(385*S)),interpolation=cv2.INTER_CUBIC)
    sc.setdefault((n,i,yb),{})[y]=a
out=[]
for (n,i,yb),d in sorted(sc.items()):
    if n==3 and i in(2,4) and yb==270: continue
    assert set(d)=={0,1},(n,i,yb)
    H=round(480*S); C=np.zeros((H,round(1920*S),3),np.uint8); C[:]=(212,232,243)
    o=round((yb-220)*S); h=d[0].shape[0]; h=min(h,H-o)
    x0,x1=round(110*S),round(930*S); C[o:o+h,x0:x0+d[0].shape[1]]=d[0][:h]; cut=round(955*S)
    C[o:o+h,cut:x1+d[1].shape[1]]=d[1][:h,cut-x1:]
    cv2.imwrite(f's/{n}_{i}.png',C); out.append(f'{n}_{i}')
B=cv2.imread('/mnt/user-data/uploads/Downloads/ezber_mushaf_bakara.png'); print(B.shape)
for i in range(14):
    a=cv2.resize(B[i*440:(i+1)*440],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); C=np.zeros((round(480*S),a.shape[1],3),np.uint8); C[:]=(212,232,243); o=round(30*S); C[o:o+a.shape[0]]=a; cv2.imwrite(f's/2_{i}.png',C); out.append(f'2_{i}')
print(out)
