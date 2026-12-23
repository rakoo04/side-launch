"""Original score and sounds for the drawer film, 20.5 s, 120 bpm so every cut lands on a beat."""
import numpy as np, wave, subprocess, os
from scipy.signal import butter, sosfilt
sr=48000; D=20.5; N=int(D*sr); X=np.zeros((N,2)); rng=np.random.default_rng(3); M=os.path.dirname(os.path.abspath(__file__))+'/sounds/'
hz=lambda n:440*2**((n-69)/12)
def put(s,at,g=1.,pan=0.):
    a=int(at*sr); n=min(len(s),N-a)
    if n<=0: return
    if s.ndim==1: s=np.stack([s*np.sqrt((1-pan)/2),s*np.sqrt((1+pan)/2)],1)*1.2
    X[a:a+n]+=s[:n]*g
def bp(s,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),s)
def pluck(n,d=.6,br=.5):
    P=sr/hz(n); L=int(P); b=rng.uniform(-1,1,L); b=np.convolve(np.r_[b,b],np.ones(5)/5,'same')[:L]*br+b*(1-br)*.5; T=int(d*sr); y=np.zeros(T); y[:L]=b
    k=.5+0*br; dec=.996**(1)
    for i in range(L,T,L):
        p=y[i-L:i]; q=np.r_[y[i-L-1] if i>L else 0,p[:-1]]; m=min(L,T-i); y[i:i+m]=(dec*(p*k+q*(1-k)))[:m]
    return y*np.exp(-np.arange(T)/sr*3.2)*np.minimum(1,np.arange(T)[::-1]/900)
def box(n,d=1.6):
    t=np.arange(int(d*sr))/sr; f=hz(n); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7)+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))*np.exp(-t*3.2)*np.minimum(1,t/.002)
def thud(f0=110,d=.18): t=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*(f0*t-f0*.9*t*t))*np.exp(-t*24)+.25*bp(rng.uniform(-1,1,len(t)),300,1800)*np.exp(-t*60)
def tick(f=1500,d=.05): t=np.arange(int(d*sr))/sr; return bp(rng.uniform(-1,1,len(t)),f*.6,f*1.6)*np.exp(-t*90)*2.4+np.sin(2*np.pi*f*.5*t)*np.exp(-t*110)*.5
def boing(a,b,d=.28): t=np.arange(int(d*sr))/sr; f=a+(b-a)*(t/d)**.6; return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)*np.minimum(1,t/.004)
def cc0(f,at,g,rate=1.):
    if not os.path.exists(M+f): return  # optional extras, see README
    r=subprocess.run(['ffmpeg','-v','error','-i',M+f,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True,check=True).stdout; s=np.frombuffer(r,'f4').reshape(-1,2).astype(float); s/=np.abs(s).max()+1e-9
    i=np.arange(0,len(s)-1,rate); s=np.stack([np.interp(i,np.arange(len(s)),s[:,c]) for c in(0,1)],1); put(s[:int(1.2*sr)],max(0,at-np.argmax(np.abs(s).max(1))/sr),g)
F=lambda f:f/12
# --- in the drawer: music box, snores, wood
for b,n in [(0,76),(.5,72),(1,67),(1.5,72),(2.5,74),(3,71),(3.5,67)]: put(box(n),b,.2,.25 if n>72 else -.2)
for b,n in [(0,48),(1,52),(2.5,43),(3.5,47)]: put(box(n+12,2),b,.1)
for a in (.55,2.3): 
    t=np.arange(int(1.15*sr))/sr; e=np.sin(np.pi*np.minimum(t/1.15,1))**2; put(bp(rng.uniform(-1,1,len(t)),160,520)*e*(.65+.35*np.sin(2*np.pi*24*t)),a,.17,-.5)
for f in (33,43): put(tick(900),F(f),.12)
put(tick(700),F(50),.15)
# --- drawer opens
t=np.arange(int(.85*sr))/sr; put(bp(rng.uniform(-1,1,len(t)),90,900)*np.sin(np.pi*t/.85)**1.2*(.7+.3*np.sin(2*np.pi*31*t)),F(54),.8); put(thud(85,.25),F(63.5),.55)
for i,n in enumerate([60,64,67,72,76,79]): put(box(n,1.8),F(55)+i*.075,.13,(i%2-.5)*.6)
put(boing(380,880),F(58),.17); cc0('60007_71257-hq.mp3',F(66),.17); cc0('506546_6142149-hq.mp3',F(71),.28)
# --- bouncy part, 7.0 to 17.5
CH=dict(C=(48,[64,67,72]),F=(53,[65,69,72]),G=(43,[62,67,71]),A=(45,[64,69,72]))
seq=['C','C','F','G','C','A','F','G','C','F','G']
def bar(c,at,mel=()):
    r,ch=CH[c]; put(pluck(r,.7,.8),at,.62); put(pluck(r+(7 if c!='G' else 12),.5,.8),at+.5,.4)
    for k,o in enumerate((.25,.75)):
        for j,n in enumerate(ch): put(pluck(n,.28,.35),at+o+j*.011,.27,.3*(j-1))
    for o in (.25,.75): put(tick(5200,.03),at+o,.05)
    for o,n in mel: put(pluck(n,.45,.15),at+o,.42,.1); put(box(n+12,.7),at+o,.05,.1)
ML=[[(0,76),(.25,79),(.5,76)],[(0,72),(.5,76),(.75,79)],[(0,81),(.25,79),(.5,77)],[(0,74),(.5,79)],[(0,76),(.25,79),(.5,84)],[(0,81),(.5,76)],[(0,77),(.25,81),(.5,84)],[(0,83),(.25,79),(.5,74)],[(0,72),(.25,76),(.5,79),(.75,84)],[(0,81),(.25,84),(.5,81)],[(0,79),(.25,77),(.5,74)]]
for i,c in enumerate(seq[:10]): bar(c,7+i,ML[i])
bar('G',17,[(0,79)]) if False else None
put(box(76),6.5,.12); put(pluck(43,.5,.8),6.5,.5); put(pluck(47,.4,.8),6.75,.45)
# --- actions
cc0('506546_6142149-hq.mp3',F(89),.3,1.2); put(box(88,.8),F(90),.15); cc0('60007_71257-hq.mp3',F(103),.2)
for i,k in enumerate((0,.09,.16)): put(box(93-i*3,.4),F(107)+k,.09,-.5)
put(boing(240,620),F(110.5),.2); put(thud(130),F(116),.4)
for k in range(2): 
    for j in range(5): put(tick(2600+400*j,.03),F(135+8*k)+j*.045,.13,.3)
for f in (160,165): put(tick(1900),F(f),.4,-.3 if f<163 else .3); put(thud(170,.1),F(f),.25)
for f in (183,): put(thud(150,.12),F(f),.35)
put(boing(300,900,.4),F(186),.2); put(thud(95,.25),F(191),.8)
for i in range(5): put(thud(190-10*(i%2),.09),F(201+i*2.03),.34,.1+.15*i)
# --- who's next: a held breath, then the ending
cc0('244654_3624044-hq.mp3',F(215),.4,.9); put(boing(420,840,.2),F(215),.14)
for f in (217,220.5,224): put(tick(1200),F(f),.12)
put(boing(300,700,.2),F(223),.13)
for o,n in ((0,67),(.25,71),(.5,74)): put(pluck(n,.4,.2),17.75+o,.36)
for j,n in enumerate((48,55,64,67,72,76)): put(pluck(n,1.6,.5),18.5+j*.022,.42,(j-2.5)*.12)
put(box(84,2),18.5,.16); put(box(88,2),18.75,.1); put(box(91,2),19,.1)
rv=np.zeros_like(X)
for d,g in ((.023,.16),(.041,.13),(.067,.1),(.097,.07)): k=int(d*sr); rv[k:]+=X[:-k,::-1]*g
Y=np.tanh((X+rv)*1.15); Y[-int(.35*sr):]*=np.linspace(1,0,int(.35*sr))[:,None]
with wave.open('mix.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((Y/np.abs(Y).max()*.84*32767).astype('<i2').tobytes())
