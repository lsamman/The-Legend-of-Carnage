"""The trailer's music, made from scratch: 150 beats a minute, so one beat is exactly 24 pictures at 60 a second.
python3 music.py out.wav     sections (in bars): 0 quiet, 4 fighters, 12 stages, 20 breath, 21 ultimates, 37.5 title"""
import os,sys,math,random; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art')); import synth as Y; from multiprocessing import get_context
SR=Y.SR=44100; from synth import osc,noise,sh,mix; BEAT=.4; BAR=1.6; LEN=66.4
N={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def fr(n): return 440*2**((N[n[:-1]]+12*(int(n[-1])-4)-9)/12)
_c={}
def memo(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def put(o,x,t,g=1.0):
    s=int(t*SR); e=min(len(o),s+len(x))
    if s>=0: o[s:e]=[a+b*g for a,b in zip(o[s:e],x)]
def lead(n,d,duty=.25,g=.2): f=fr(n); return memo(('l',n,d,duty),lambda:mix(sh(osc(f,f,d,'sq',duty,vib=.005 if d>.3 else 0),.004,min(.08,d/3),g,1.2),sh(osc(f*1.005,f*1.005,d,'saw'),.004,min(.08,d/3),g*.35,1.2)))
def bass(n,d,g=.34): f=fr(n); return memo(('b',n,d),lambda:mix(sh(osc(f,f,d,'saw'),.002,.02,g*.7,5),sh(osc(f,f,d,'sq',.5),.002,.02,g*.5,4),sh(osc(f/2,f/2,d,'sin'),.002,.02,g*.7)))
def power(n,d,g=.5): f=fr(n); return memo(('p',n,d),lambda:[math.tanh(v*3.2)*g*.42 for v in sh(mix(osc(f,f,d,'saw'),osc(f*1.5,f*1.503,d,'saw'),osc(f*2,f*1.996,d,'saw')),.003,.05,.42,.8 if d>.5 else 3)])
def bell(n,d=.9,g=.13): f=fr(n); return memo(('e',n,d),lambda:mix(sh(osc(f,f,d,'tri'),.002,.2,g,3.5),sh(osc(f*2,f*2,d,'sin'),.002,.2,g*.5,6)))
def kick(): return memo('k',lambda:mix(sh(osc(170,42,.26,'sin',curve=.35),.001,.08,.95,6),sh(noise(.02,1,1,.3,2),.001,.01,.35)))
def snare(): return memo('s',lambda:mix(sh(noise(.2,1,.55,.25,4),.001,.08,.55,12),sh(osc(210,160,.12,'tri'),.001,.04,.45,14)))
def hat(o=0): return memo(('h',o),lambda:sh(noise(.22 if o else .045,1,1,.8,6),.001,.05 if o else .02,.2,9 if o else 40))
def crash(): return memo('c',lambda:sh(noise(1.7,1,.5,.5,8),.001,.9,.34,2.6))
def tom(f): return memo(('t',f),lambda:sh(osc(f,f*.55,.24,'sin',curve=.5),.001,.08,.7,7))
CH={'Am':('A2','A3','C4','E4'),'F':('F2','F3','A3','C4'),'C':('C3','G3','C4','E4'),'G':('G2','G3','B3','D4'),'E':('E2','E3','G#3','B3'),'Dm':('D3','A3','D4','F4'),'Bm':('B2','B3','D4','F#4'),'D':('D3','A3','D4','F#4'),'A':('A2','A3','C#4','E4'),'F#':('F#2','F#3','A#3','C#4')}
CHORDS=[None]*4+['Am','F','C','G','Am','F','G','E']+['Dm','F','Am','G','Dm','F','E','E']+[None]+['Am','Am','F','F','C','G','Am','E','F','G','Am','E']+['Bm','G','D','F#','Bm']
MEL={4:'A4:1 C5:.5 E5:1 D5:.5 C5:.5 D5:.5',5:'C5:1 A4:.5 F4:1 A4:.5 C5:1',6:'E5:1 G5:.5 E5:1 D5:.5 C5:.5 D5:.5',7:'D5:1 B4:.5 G4:1 B4:.5 D5:1',8:'A4:1 C5:.5 E5:1 A5:.5 G5:.5 E5:.5',9:'F5:1 E5:.5 C5:1 A4:.5 C5:1',10:'D5:.5 D5:.5 E5:.5 G5:1 E5:.5 D5:.5 B4:.5',11:'B4:.5 C5:.5 D5:.5 E5:1.5 E5:.25 E5:.25 G#5:.5',
 12:'D5:.75 F5:.75 A5:.5 G5:.75 F5:.75 E5:.5',13:'F5:1.5 C5:.5 A4:1 C5:1',14:'E5:.75 A5:.75 C6:.5 B5:.75 A5:.75 G5:.5',15:'G5:1.5 D5:.5 B4:1 D5:1',16:'D5:.75 F5:.75 A5:.5 G5:.75 F5:.75 E5:.5',17:'F5:1 G5:1 A5:1 C6:1',18:'B5:1.5 G#5:.5 E5:2',19:'E5:.5 F5:.5 G#5:.5 B5:.5 D6:.5 B5:.5 G#5:.5 E5:.5'}
def drums(_):
    o=[0.0]*int(LEN*SR)
    for b in range(4):
        for q in ((0,2) if b<2 else (0,1,2,3)): put(o,Y.beat(),b*BAR+q*BEAT,.8)
    for i in range(32): put(o,snare(),4.8+i*.05,.12+.55*(i/31)**1.5)                                   # roll into the drop
    for b in range(4,38):
        T=b*BAR
        if b==20: continue
        if b==37: put(o,kick(),T); put(o,snare(),T+BEAT); [put(o,tom(260-30*i),T+BEAT*(1.5+i*.125)) for i in range(4)]; continue    # half a bar, then silence
        big=b>=21; fill=b in(11,19,28,32); 
        for q in ((0,1.5,2,3.5) if not big else (0,.5,1.5,2,2.5,3.25)): put(o,kick(),T+q*BEAT)
        for q in (1,3): 
            if not(fill and q==3): put(o,snare(),T+q*BEAT)
        for q in range(8 if not big else 16): 
            w=q/2 if not big else q/4
            if not(fill and w>=3): put(o,hat(w%1==.5 and not big),T+w*BEAT,.9 if q%2==0 else .55)
        if fill: [put(o,(snare(),tom(240),tom(200),tom(160))[i%4 if i>3 else 0],T+(3+i*.125)*BEAT,.5+.06*i) for i in range(8)]
        if b in(4,8,12,16,21,25,29,33): put(o,crash(),T)
    return o
def low(_):
    o=[0.0]*int(LEN*SR); put(o,sh(mix(osc(55,55,6.3,'saw'),osc(55.4,55.4,6.3,'saw')),1.5,.3,.1),0); put(o,Y.charge(3.0,1.0),3.35,.8)
    for b in range(4,38):
        c=CHORDS[b]
        if not c: continue
        r=CH[c][0]; up=r[:-1]+str(int(r[-1])+1); T=b*BAR
        for q in range(8 if b<37 else 3): put(o,bass(up if q in(3,6) and b<21 else r,.19),T+q*BEAT/2)
        if b>=21:
            for q,d in(((0,.55),(1.5,.35),(2.5,.55)) if b<37 else ((0,.55),)): put(o,power(up,d),T+q*BEAT,.9)
        elif b>=12: put(o,power(up,1.4),T,.55)
    put(o,Y.charge(1.5,1.0),32.05,.9); put(o,Y.whoosh(.8),32.8)
    T=60.4; put(o,Y.boom(2.6,1.3),T,1.0); put(o,crash(),T,1.3); [put(o,power(n,3.6),T,g) for n,g in(('B2',.95),('B1',.8),('F#2',.5))]                      # the title lands
    put(o,power('G2',1.5),T+BEAT*8,.7); put(o,power('A2',1.5),T+BEAT*8+.8,.7); put(o,power('B2',2.2),T+BEAT*12-.8+.8,1.0); put(o,kick(),T+BEAT*12); put(o,crash(),T+BEAT*12,.9); return o
def top(_):
    o=[0.0]*int(LEN*SR)
    for b in range(0,4):
        for i,n in enumerate(('A4','E5','C5','E5') if b%2==0 else ('A4','F5','C5','F5')): put(o,bell(n,1.2),b*BAR+i*BEAT,1.1)
    for b,l in MEL.items():
        t=b*BAR
        for w in l.split(): 
            n,d=w.split(':'); d=float(d)*BEAT; put(o,lead(n,d*.92),t,.95); t+=d
    for b in range(4,38):
        c=CHORDS[b]
        if not c: continue
        A=CH[c][1:]; T=b*BAR; k=.36 if b<21 else .5
        for q in range(16 if b<37 else 6): n=A[(0,1,2,1)[q%4]]; n=n[:-1]+str(int(n[-1])+1+(q%8>3 and b>=12)); put(o,lead(n,.09,.125,.16),T+q*BEAT/4,k)
        if b>=21 and b<37:                                                                      # over the ultimates only short calls, so the scenes can be heard
            top_=A[2][:-1]+str(int(A[2][-1])+1); put(o,lead(top_,.3,.5,.17),T,.7); put(o,lead(top_,.14,.5,.17),T+BEAT*1.5,.6)
    put(o,Y.choir(3.4,123.47),60.4,.9)
    for i,n in enumerate(('B4','D5','F#5','B5')): put(o,lead(n,.18,.25),60.4+BEAT*8+i*BEAT/2,.8)
    put(o,lead('A5',.36),60.4+BEAT*10,.8); put(o,lead('B5',1.9),60.4+BEAT*12,.9); put(o,lead('F#5',1.9),60.4+BEAT*12,.6); return o
def _run(k): return (drums,low,top)[k](0)
def make():
    with get_context('fork').Pool(3) as p: D,L,T=p.map(_run,range(3))
    return [d*.8+l*.62+t*.62 for d,l,t in zip(D,L,T)]
if __name__=='__main__':
    o=make(); open(sys.argv[1],'wb').write(Y.wav(o)); print(len(o)/SR,'s, peak',max(abs(v) for v in o))
