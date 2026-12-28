import subprocess,numpy as np,sys,json,random
sys.argv=['x',sys.argv[1],'x']
exec(open('ezber.py').read().split("if __name__")[0])
from faster_whisper import WhisperModel
F_=f'c/{AD}.mp4'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F_,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('small',compute_type='int8'); DD=json.load(open('diyanet.json'))
sus=[float(np.abs(x[int((a[6]+.1)*16000):int((a[7]-.1)*16000)]).max()) for a in A if a[0]=='s']; print(AD,'sen oku en yüksek ses',max(sus),len(sus))
for a in [q for q in A if q[2]=='SON KONTROL']:
    s,_=m.transcribe(x[int(max(0,a[6]-.3)*16000):int((a[7]+.2)*16000)],language='ar',word_timestamps=True,condition_on_previous_text=False)
    w=[(z.word.strip(),round(z.start-.3,1)) for q in s for z in q.words]
    print(' ',a[1]+1,'bizim:',' '.join(f'{q[1]:.1f}' for q in HQ[a[1]])); print('     duyulan:',' '.join(f'{p}@{t}' for p,t in w))
