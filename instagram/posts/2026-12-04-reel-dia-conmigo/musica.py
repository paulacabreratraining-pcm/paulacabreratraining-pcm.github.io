import numpy as np, wave
sr=44100; bpm=96; beat=60/bpm; dur=40.5
N=int(sr*dur); out=np.zeros(N); rng=np.random.default_rng(11)
def add(w,s):
    s=int(s*sr); e=min(N,s+len(w))
    if e>s: out[s:e]+=w[:e-s]
def tone(f,l,amp,dec,h=(1,0.35,0.12)):
    t=np.arange(int(l*sr))/sr; w=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))
    return w*np.exp(-t*dec)*(1-np.exp(-t*150))*amp
hz=lambda m:440*2**((m-69)/12)
prog=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]]  # Cmaj7 Am7 Fmaj7 G7
for b in range(int(dur/(4*beat))+1):
    st=b*4*beat; c=prog[b%4]
    add(tone(hz(c[0]-24),4*beat,0.25,1.2,(1,0.4)),st)
    for q in [0,1.5,2.5]:
        for k,m in enumerate(c): add(tone(hz(m),beat*1.2,0.05,3),st+q*beat+0.01*k)
    for q,m in enumerate([c[3]+12,c[2]+12,c[1]+12,c[2]+12]): add(tone(hz(m),beat*0.7,0.045,4,(1,0.15)),st+q*beat+beat/2)
    if b>=1:
        for q in range(4):
            tt=np.arange(int(0.3*sr))/sr; f=48+90*np.exp(-tt*35)
            if q in (0,2): add(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*10)*0.6,st+q*beat)
            if q in (1,3):
                n=int(0.18*sr); add(rng.standard_normal(n)*np.exp(-np.arange(n)/sr*28)*0.16,st+q*beat)
            n=int(0.04*sr); add(np.diff(np.r_[0,rng.standard_normal(n)])*np.exp(-np.arange(n)/sr*90)*0.05,st+q*beat+beat/2)
fi=int(0.8*sr); out[:fi]*=np.linspace(0,1,fi); fo=int(2.5*sr); out[-fo:]*=np.linspace(1,0,fo)
out=np.tanh(out*1.1); out/=np.abs(out).max(); out*=0.85
st2=np.stack([out,np.roll(out,int(0.012*sr))],1)
with wave.open('musica.wav','w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st2*32767).astype(np.int16).tobytes())
