"""Every sound here is computed from scratch (sines, squares, noise); nothing is sampled except Flowery's own voice clips."""
import math,random,struct,wave,os,io
from array import array
SR=22050; HERE=os.path.dirname(os.path.abspath(__file__)); TAU=2*math.pi
def env(n,a,r): A=max(1,int(a*SR)); R=max(1,int(r*SR)); return [min(1,i/A,(n-i)/R) for i in range(n)]
def osc(f0,f1,d,w='sq',duty=.5,vib=0,curve=1):
    n=int(d*SR); p=0.0; o=[0.0]*n; q=f1-f0; sin=math.sin
    for i in range(n):
        t=i/n; f=f0+q*(t if curve==1 else t**curve); 
        if vib: f*=1+vib*sin(TAU*6*i/SR)
        p+=f/SR; x=p-int(p); o[i]=(1.0 if x<duty else -1.0) if w=='sq' else sin(TAU*x) if w=='sin' else 2*x-1 if w=='saw' else 4*abs(x-.5)-1
    return o
def noise(d,lo=1.0,lo2=None,hp=0,seed=1):     # one-pole low-pass sweeping from lo to lo2, optional high-pass
    r=random.Random(seed).random; n=int(d*SR); y=z=0.0; o=[0.0]*n; lo2=lo if lo2 is None else lo2
    for i in range(n): a=lo+(lo2-lo)*i/n; y+=a*(2*r()-1-y); z+=hp*(y-z); o[i]=y-z if hp else y
    m=max(1e-6,max(abs(v) for v in o)); return [v/m for v in o]
def sh(x,a=.002,r=.05,g=1.0,dec=0): e=env(len(x),a,r); return [v*k*g*(math.exp(-dec*i/SR) if dec else 1) for i,(v,k) in enumerate(zip(x,e))]
def mix(*L): n=max(len(x) for x in L); o=[0.0]*n; [o.__setitem__(i,o[i]+v) for x in L for i,v in enumerate(x)]; return o
def at(o,x,t,g=1.0):
    s=int(t*SR); e=min(len(o),s+len(x))
    for i in range(max(0,s),e): o[i]+=x[i-s]*g
_C={}
def snd(n):
    if n not in _C: _C[n]=MAKE[n.split(':')[0]](*[float(a) for a in n.split(':')[1:]])
    return _C[n]
def boom(d=1.1,g=1): return mix(sh(noise(d,.35,.02,seed=3),.001,.4,.8*g,3),sh(osc(120,28,d*.8,'sin',curve=.4),.001,.3,.9*g,3))
def hit(g=1): return mix(sh(noise(.16,.8,.1,seed=5),.001,.05,.7*g,14),sh(osc(260,50,.16,'sq'),.001,.05,.35*g,12))
def whoosh(d=.35,g=1): n=noise(d,.05,.5,.05,7); return [v*math.sin(math.pi*i/len(n))**1.5*.6*g for i,v in enumerate(n)]
def fall(d=.5): return sh(osc(1400,180,d,'tri'),.01,.05,.35)
def charge(d=1.0,g=1): a=osc(90,700,d,'saw',curve=2); b=osc(92,712,d,'saw',curve=2); n=noise(d,.1,.7,.02,9); m=len(a); return [(x+y)*.16*g*(i/m)**.7+z*.15*(i/m)**2 for i,(x,y,z) in enumerate(zip(a,b,n))]
def beam(d=1.0,g=1): a=osc(110,104,d,'saw'); b=osc(166,158,d,'saw'); c=osc(884,830,d,'sin',vib=.03); n=noise(d,.5,.3,.05,11); return sh([(x+y)*.2*g+z*.1+w*.28*g for x,y,z,w in zip(a,b,c,n)],.01,.15)
def slash(g=1): return sh(noise(.14,1,.6,.5,13),.001,.1,.6*g,16)
def clang(g=1): return mix(*[sh(osc(f,f,.9,'sin'),.001,.3,.28*g,k) for f,k in ((523,5),(1247,6),(1910,8),(2734,10),(3350,14))],sh(noise(.05,1,1,.3,15),.001,.02,.5*g))
def ding(f=1320): return mix(sh(osc(f,f,.8,'sin'),.001,.2,.35,5),sh(osc(f*2.01,f*2.01,.5,'sin'),.001,.2,.14,9))
def spark(d=.6): r=random.Random(2); o=[0.0]*int((d+.2)*SR); [at(o,sh(osc(f:=r.choice((1568,1976,2349,2637,3136)),f,.1,'sq',.25),.001,.05,.12,20),q*d/12) for q in range(12)]; return o
def glitch(d=.4,seed=1): r=random.Random(seed); o=[]; [o.extend(sh(osc(f:=r.randrange(80,3000),f*r.choice((.5,1,2)),.02+r.random()*.03,'sq'),.001,.004,.22) if r.random()<.75 else [0.0]*400) for _ in range(int(d/.034))]; return o
def tick(f=1100): return sh(osc(f,f,.03,'sq'),.001,.01,.25)
def step(): return sh(noise(.07,.3,.1,seed=17),.001,.04,.45,20)
def beat(): o=[0.0]*int(.5*SR); at(o,sh(osc(70,42,.14,'sin'),.004,.08,.9),0); at(o,sh(osc(64,40,.14,'sin'),.004,.08,.7),.2); return o
def choir(d=1.5,root=220): L=[]; [L.append(sh(osc(root*m*(1+dt),root*m*(1+dt),d,'tri',vib=.004),.25,.3,.13)) for m in (1,1.25,1.5,2,3) for dt in (-.004,.004)]; return mix(*L)
def ha(d=.7): o=[0.0]*int((d+.2)*SR); k=int(d/.12); [at(o,sh(osc(620-q*22,470-q*22,.085,'saw'),.005,.03,.26),q*.12) or at(o,sh(noise(.085,.3,.3,.1,q),.005,.03,.12),q*.12) for q in range(k)]; return o
def modem(d=2.0):
    o=[0.0]*int(d*SR); 
    for q,(a,b) in enumerate(((697,1209),(770,1336),(852,1477),(941,1336),(697,1477))): at(o,mix(sh(osc(a,a,.07,'sin'),.003,.01,.16),sh(osc(b,b,.07,'sin'),.003,.01,.16)),q*.09)
    at(o,sh(osc(2100,2100,.35,'sin'),.01,.02,.2),.55); r=random.Random(4); t=.95
    while t<d-.05: f=r.choice((1200,2400,980,1650,2225)); at(o,sh(mix(osc(f,f*r.choice((1,1.3)),.06,'sq'),noise(.06,.8,.8,.2,int(t*99))),.002,.004,.14),t); t+=.05
    return o
def bubble(): o=[0.0]*int(.5*SR); [at(o,sh(osc(300+q*90,620+q*140,.07,'sin'),.004,.02,.3),q*.09) for q in range(5)]; return o
def bounce(g=1): return mix(sh(osc(190,70,.12,'sin'),.001,.04,.9*g,16),sh(noise(.04,.4,.2,seed=19),.001,.02,.3*g))
def swish(): return sh(noise(.35,.9,.4,.4,21),.02,.25,.5)
def squeak(): return sh(osc(1700,2300,.08,'tri'),.004,.03,.22)
def low(d=1.2,f=55): return sh(mix(osc(f,f*.94,d,'saw'),osc(f*1.01,f*.95,d,'saw')),.02,.4,.3)
def fan(key=0):         # short closing fanfare
    o=[0.0]*int(1.7*SR); k=2**(key/12)
    for t,s,d in ((0,0,.12),(.12,0,.12),(.24,4,.12),(.36,7,.8)): 
        for iv,w,g in ((0,'sq',.2),(-12,'tri',.35),(4 if s!=4 else 3,'sq',.1)): f=523.25*k*2**((s+iv)/12); at(o,sh(osc(f,f,d,w,.25 if w=='sq' else .5,vib=.004 if d>.5 else 0),.004,.06 if d<.5 else .4),t,g)
    return o
def noisebed(d=1,lo=.02,g=.3): return sh(noise(d,lo,lo,seed=23),.1,.3,g)
MAKE={k:v for k,v in globals().items() if callable(v) and k not in('env','osc','noise','sh','mix','at','snd')}
MAKE['pad']=choir
def voice(n,lead=0):
    w=wave.open(os.path.join(HERE,'..','audio','Flowery',n+'.wav')); ch,sw,sr,N=w.getparams()[:4]; a=array('h',w.readframes(N)); a=a[::ch]; k=sr/SR; m=int(len(a)/k); return [a[min(len(a)-1,int(i*k))]/32768 for i in range(int(m))]
def wav(o,peak=.8,limit=True):
    if limit: o=[math.tanh(v*1.15) for v in o]
    m=max(1e-6,max(abs(v) for v in o)); g=min(1.6,peak/m); b=io.BytesIO(); w=wave.open(b,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array('h',[int(v*g*32767) for v in o]).tobytes()); w.close(); return b.getvalue()
