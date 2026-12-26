"""The trailer's cut list: python3 cut.py <folder with the filmed pictures and logs> <work folder> <song.wav>
writes cut.txt (what to draw in every picture), the lettering, and mix.wav (the song + the ultimates' own sounds)
The song is "GTA VI" by Yuno Miles, 163 beats a minute. It is not in this project: turn your own copy into a 44.1 kHz stereo wav first.
Every cut sits on one of its beats, counted from the drop at 23.595 s. The hook comes back at beat 128, where the title lands."""
import sys,os,re,json,math,random,wave; from array import array
H=os.path.dirname(os.path.abspath(__file__)); ART=os.path.join(H,'..','art'); sys.path[:0]=[ART,H]
import pngio,cine; from px import Cv
S,OUT=sys.argv[1].rstrip('/'),sys.argv[2].rstrip('/'); os.makedirs(OUT+'/txt',exist_ok=True)
BPM,DROP=163,23.595; fb=lambda b:round((16+b)*3600/BPM); N=fb(148); F=[[] for _ in range(N)]; SND=[]                     # drawing orders per picture; (sound, second, loudness)
hx=lambda c:tuple(int(c[i:i+2],16) for i in (1,3,5)); lerp=lambda a,b,t:a+(b-a)*t; ease=lambda t:1-(1-max(0,min(1,t)))**3
def shade(c,f): return tuple(int(v*f) for v in c)
_t={}
def text(s,k,col='#ffffff',sh='#8e1c1c',skew=-.15,d=2):
    """draws one line of lettering, returns (file, width, height) at a quarter of the final size"""
    key=(s,k,col,sh,skew,d)
    if key not in _t:
        v=Cv(1,1); cine.word(v,s,0,0,k,col,sh,skew,d=d); X=[p[0] for p in v.p]; Y=[p[1] for p in v.p]; x0,y0,w,h=min(X),min(Y),max(X)-min(X)+1,max(Y)-min(Y)+1; b=bytearray(w*h*4)
        for (x,y),c in v.p.items():
            if c is None: continue
            c=hx(c) if isinstance(c,str) else c; q=((y-y0)*w+x-x0)*4; b[q:q+4]=bytes((*c[:3],255))
        f=f'{OUT}/txt/{len(_t)}.png'; pngio.write(f,w,h,b); _t[key]=(f,w,h)
    return _t[key]
def put(n,s): F[n].append(s)
def rect(n,x,y,w,h,c,a=1): put(n,f'r|{x:.0f}|{y:.0f}|{w:.0f}|{h:.0f}|{c[0]}|{c[1]}|{c[2]}|{a:.3f}')
def poly(n,c,pts,a=1): put(n,f'p|{c[0]}|{c[1]}|{c[2]}|{a:.3f}|'+'|'.join(f'{x:.0f}|{y:.0f}' for x,y in pts))
def pic(n,f,x,y,w,h,a=1,flip=0,smooth=False): put(n,f'{"s" if smooth else "i"}|{f}|{x:.0f}|{y:.0f}|{w:.0f}|{h:.0f}|{a:.3f}|{flip}')
def label(n,t,cx,cy,k=4,a=1): f,w,h=t; pic(n,f,cx-w*k/2,cy-h*k/2,w*k,h*k,a)
def cam(n,z=1,x=0,y=0): put(n,f't|{z:.4f}|{x:.0f}|{y:.0f}')
def shake(n,i,amp,length=12):
    if i<length: r=random.Random(n); q=amp*(1-i/length); cam(n,1+q/900,r.uniform(-q,q),r.uniform(-q,q))
def flash(n,i,a=.8,l=6):
    if i<l: rect(n,-200,-200,2320,1480,(255,255,255),a*(1-i/l))
def slam(n,t,i,cx,cy,k=4,big=2.2):                       # lettering that drops onto the screen
    if i>=0: z=lerp(big,1,ease(i/7)); label(n,t,cx,cy,k*z,min(1,(i+1)/4))
# ---- what was filmed
D={}; HITS={}; SCENE={}
for t in 'V1 V2 V3 V4 U1 U2 U3 U4'.split():
    for l in open(f'{S}/{t}.txt'):
        m=re.search(r'EVENT (\S+) hits(.*)',l); 
        if m: HITS[m[1]]=[int(x) for x in m[2].split()]
        m=re.search(r'EVENT (\S+) (\d+) scene$',l.strip()); 
        if m: SCENE[m[1]]=int(m[2])
        m=re.search(r'RESULT filmed (\S+?):? ?(?:,|\d|$)',l)
        if m: D[m[1].rstrip(',:')]=f'{S}/drv_{t}/{m[1].rstrip(",:")}'
def film(n,name,k,a=1): 
    f=f'{D[name]}/{k:04d}.png'; assert os.path.exists(f),f; pic(n,f,0,0,1920,1080,a)
# ---- fighters
ORDER='Chris Kanye SteveJobs RFK HankHill FSMartinGenius Claude Flowery Plankton BoeJiden Spamton TungTungTungSahur LilJokez DraculaFlow'.split()
src=open(ART+'/menu.py').read(); TG=eval(re.search(r'^TG=(\{.*\})',src,re.M)[1]); MV={f:json.load(open(f'{ART}/out/{f}/moves.json')) for f in ORDER}; _s={}
def size(f):
    if f not in _s: _s[f]=pngio.read(f)[:2]
    return _s[f]
def pose(f,m,t):
    L=MV[f][m]; t%=sum(d for _,d in L)
    for p,d in L:
        if t<d: return f'{ART}/out/{f}/{p}'
        t-=d
def fighter(n,f,m,t,cx,foot,k,flip=0,a=1): p=pose(f,m,t); w,h=size(p); pic(n,p,cx-w*k/2,foot-h*k,w*k,h*k,a,flip)
def stripes(n,i,c1,c2,tilt=260,wide=190,speed=5):
    rect(n,-100,-100,2120,1280,c2)
    for q in range(-3,9): x=q*wide*2+(i*speed)%(wide*2); poly(n,c1,[(x,1180),(x+wide,1180),(x+wide+tilt,-100),(x+tilt,-100)],.30)
def rays(n,i,c1,c2,cx=960,cy=430,N=14):
    rect(n,-100,-100,2120,1280,c2)
    for q in range(N): a=math.tau*q/N+i*.004; b=a+math.tau/N/2; poly(n,c1,[(cx,cy)]+[(cx+1700*math.cos(v),cy+1700*math.sin(v)) for v in (a,b)])
# ==== four quiet bars
T1=text('THE BALLOT WAS FULL.',3); T2=text('THEN CHRIS',4,'#ffd84a'); T3=text('SHOWED UP.',4,'#ffd84a')
a,b,c,d=fb(-12),fb(-4.5),fb(-4),fb(-2)
for n in range(0,fb(0)):
    if n<a: label(n,T1,960,540,4,max(0,min(1,(n-4)/14,(a-6-n)/12)))
    elif n<b: k=n-a; film(n,'menu',min(299,int(40+k*1.35)),min(1,k/12)); rect(n,0,0,1920,1080,(0,0,0),max(0,(k-(b-a-16))/14))
    elif n>=c:
        if n<d: slam(n,T2,n-c,960,400,4,1.4)
        else: label(n,T2,960,400); slam(n,T3,n-d,960,640,4,1.4)
        shake(n,n-(c if n<d else d),14)
for t in (c,d): SND.append(('boom',t/60,.45))
# ==== the drop: title card, then two beats for each fighter
A14=text('14 NEW',7,'#ffffff'); AF=text('FIGHTERS',7,'#ffd84a')
for n in range(fb(0),fb(4)): i=n-fb(0); j=n-fb(2); shake(n,i if j<0 else j,22); stripes(n,i,(214,52,60),(28,44,120)); slam(n,A14,i,960,360); slam(n,AF,j,960,690); flash(n,i)
for q,f in enumerate(ORDER):
    c1,c2=map(hx,TG[f]); left=q%2==0; nm=f'{ART}/out/{f}/menu_name.png'; nw,nh=size(nm); w0,h0=size(pose(f,'idle',0)); k=min(13,int(840/max(h0,size(pose(f,'punch',6))[1]))); num=text(f'{q+1}/14',3,'#ffffff','#101018')
    st,mid,en=fb(4+2*q),fb(5+2*q),fb(6+2*q)
    for n in range(st,en):
        i=n-st; j=i if n<mid else n-mid; shake(n,j,10 if n<mid else 7,8); stripes(n,i+q*20,c1,c2,speed=7*(1 if left else -1)); s=ease(i/9); cx=lerp(-500,560,s) if left else lerp(2420,1360,s)
        poly(n,(0,0,0),[(0,930),(1920,930),(1920,1080),(0,1080)],.35); m,t=('idle',i) if n<mid or sum(d for _,d in MV[f]['punch'])<=j else ('punch',j)
        fighter(n,f,m,t,cx,1000,k,0 if left else 1); z=4*(1+.05*max(0,1-j/6)); x=lerp(2500,1370,s) if left else lerp(-580,550,s); pic(n,nm,x-nw*z/2,470-nh*z/2,nw*z,nh*z); label(n,num,1720 if left else 200,130); flash(n,i,.55,4)
    SND.append(('whoosh',(st-4)/60,.25)); SND.append(('hit',(mid+5)/60,.3))
# ==== the stages, four beats each
ST=[('projects','THE PROJECTS'),('casino','THE 6 7 CASINO'),('freddy',"FREDDY FAZBEAR'S"),('cyber','CYBER CITY'),('shadow','THE SHADOW REALM'),('senate','GALACTIC SENATE'),('towers','THE TWELVE TOWERS'),('court','THE COURT')]
for q,(sid,nm) in enumerate(ST):
    name=next(d for d in D if d.startswith(sid+'_') and not d.endswith('_ult')); hs=HITS[name]; best=max(range(0,440,2),key=lambda a:(sum(a+12<=h<=a+76 for h in hs),-abs(min([h for h in hs if h>=a+12] or [999])-a-34))); t=text(nm,4,'#ffd84a'); sm=text(f'NEW STAGE {q+1}/8',2)
    st,en=fb(32+4*q),fb(36+4*q)
    for n in range(st,en):
        i=n-st; shake(n,i,12,8); film(n,name,best+i); s=ease((i-4)/10) if i<74 else 1-ease((i-74)/13); W=t[1]*4+170; x=lerp(-W-80,0,s)
        poly(n,(142,28,28),[(x-60,828),(x+W+46,828),(x+W-36,1046),(x-60,1046)]); poly(n,(14,16,44),[(x-60,840),(x+W+16,840),(x+W-60,1034),(x-60,1034)]); pic(n,sm[0],x+60,852,sm[1]*2.5,sm[2]*2.5); pic(n,t[0],x+56,910,t[1]*3.4,t[2]*3.4); flash(n,i,.7,5)
    SND+= [('hit',(st+h-best)/60,.45) for h in hs if best<=h<best+en-st]; print(sid,best,hs)
# ==== the verse starts: one card
B1=text('14 NEW',7); B2=text('ULTIMATES',7,'#ff6a4a','#5a0c1c')
for n in range(fb(64),fb(68)): i=n-fb(64); j=n-fb(66); shake(n,i if j<0 else j,24); rays(n,i,(44,10,20),(14,4,10)) if j>=0 else None; slam(n,B1,i,960,360); slam(n,B2,j,960,690); flash(n,i,.5); flash(n,j,.8) if j>=0 else None
for t in (fb(64),fb(66)): SND.append(('boom',t/60,.5))
# ==== the ultimates.  name, fighter, [(first picture counted from the scene's start, beats)]
U=[('senate_RFK_DraculaFlow_ult','RFK',[(90,4)]),('towers_SteveJobs_Kanye_ult','STEVE JOBS',[(54,2),(150,4)]),('freddy_HankHill_LilJokez_ult','HANK HILL',[(185,4),(302,2)]),('casino_Claude_SteveJobs_ult','CLAUDE',[(100,4)]),('shadow_LilJokez_Chris_ult','LIL JOKEZ',[(39,2),(219,2)]),
   ('senate_BoeJiden_RFK_ult','BOE JIDEN',[(125,6)]),('cyber_Spamton_HankHill_ult','SPAMTON',[(298,4)]),('shadow_Flowery_Claude_ult','FLOWERY',[(177,2),(314,2),(449,2)]),('projects_Kanye_RFK_ult','KANYE WEST',[(55,2),(160,4)]),('court_Chris_BoeJiden_ult','CHRIS',[(48,1),(172,12)])]
bt=68; n=fb(bt)
for name,who,segs in U:
    t=text(who,2,'#ffffff','#101018'); fid=name.split('_')[1]; first=n
    for a,l in segs:
        bt+=l; l=fb(bt)-n
        SND.append(((fid,a/60,l/60),n/60,.55))
        for i in range(l):
            film(n,name,SCENE[name]+a+i); j=n-first
            if j<46: s=ease(j/8); label(n,t,lerp(-300,60+t[1]*2,s),1010,4,min(1,(46-j)/8))
            flash(n,j,.6,4); n+=1
print('ultimates end at',n); assert bt==127
# ==== the title, after one black beat
G1=text('THE LEGEND OF',4,'#ffffff','#8e1c1c'); G2=text('CARNAGE',9,'#ffd84a','#8e1c1c',d=4); G3=text('A MOD FOR ELECTORAL CARNAGE',2,'#ffffff','#14204c'); G4=text('MUSIC: GTA VI - YUNO MILES',1,'#ffd8c0','#3a0a14',0,1); t0,t8,t12=fb(128),fb(136),fb(140)
back='RFK HankHill FSMartinGenius Claude BoeJiden TungTungTungSahur DraculaFlow'.split(); front='Kanye SteveJobs Flowery Chris Plankton Spamton LilJokez'.split(); assert sorted(back+front)==sorted(ORDER)
for n in range(t0,N):
    i=n-t0; shake(n,i,46,22); shake(n,n-t12,16,12) if n>=t12 else None; rays(n,i,(150,30,38),(92,14,28)); poly(n,(16,20,56),[(-100,860),(2020,860),(2020,1200),(-100,1200)]); rect(n,-100,860,2220,8,(255,216,74)); m='win' if n>=t12 else 'idle'
    for r,(L,foot,k) in enumerate(((back,960,4),(front,1062,4))):
        for q,f in enumerate(L): u=ease((i-14-q*3-r*6)/12); fighter(n,f,m,i+q*7,(960+(q-3)*262+(131 if r==0 else 0)-(65)),foot+(1-u)*520,k,1 if q>3 or(q==3 and r==0) else 0)
    slam(n,G1,i,960,130,4,3); slam(n,G2,i,960,370,4,3); 
    if n>=t8: slam(n,G3,n-t8,960,590,3,1.5); label(n,G4,960,34,3,min(1,(n-t8)/12))
    flash(n,i,1,14); 
    if n>N-34: rect(n,-200,-200,2320,1480,(0,0,0),min(1,(n-N+34)/28))
open(OUT+'/cut.txt','w').write('\n#\n'.join('\n'.join(x) for x in F))
SND.append(('boom',t0/60,.6))
# ==== sound: the song from four bars before the drop, a little softer under the ultimates, plus each scene's own sound
import synth as Y
Y.SR=44100; M=int(N/60*44100); fx=[0.0]*(M+200000); made={'boom':Y.boom(1.4,1),'whoosh':Y.whoosh(.3),'hit':Y.hit()}
w=wave.open(sys.argv[3]); assert w.getframerate()==44100 and w.getnchannels()==2; w.setpos(int((DROP-16*60/BPM)*44100)); o=array('h',w.readframes(M)); w.close()
def scene(f,a,l):
    w=wave.open(f'{H}/../mod/fighters/{f}/super/scene.wav'); d=array('h',w.readframes(w.getnframes())); d=d[int(a*22050):int((a+l)*22050)]; r=[0.0]*(2*len(d))
    for i in range(len(d)-1): r[2*i]=d[i]/32768; r[2*i+1]=(d[i]+d[i+1])/65536
    e=min(700,len(r)//4)
    for i in range(e): r[i]*=i/e; r[-1-i]*=i/e
    return r
for s,t,g in SND:
    x=made[s] if isinstance(s,str) else scene(*s); p=max(0,int(t*44100)); fx[p:p+len(x)]=[a+b*g for a,b in zip(fx[p:p+len(x)],x)]
a,b=int(fb(68)/60*44100),int(t0/60*44100); g=1.0; out=array('h'); top=0
for i in range(M):
    want=.74 if a<=i<b else 1.0; g+=(want-g)*.0004; v=g*.82*min(1,i/13230,(M-i)/75000)/32768; x=fx[i]*.8
    for c in (0,1): q=math.tanh((o[2*i+c]*v+x)*1.05)*.94; top=max(top,abs(q)); out.append(int(q*32767))
w=wave.open(OUT+'/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(out.tobytes()); w.close(); print('pictures',N,'seconds',round(N/60,2),'loudest',round(top,2))
