"""Movement and hit-reaction drawings for the six fighters.
One pose table drives all six; each fighter keeps their own head, clothes, prop and colours.
Limb angles: 0 = straight down, +90 = forward (right), -90 = back, 180 = up. Body angles: + = lean forward (clockwise)."""
import math
from px import *
import heads, fighters as F0
from fighters import F, CX, c, fist, sleeve, torso, prop
GROUND=71                       # lowest outlined row, same as the idle frames
NEAR_PROP={'Kanye','Hank Hill'}  # which hand carries the prop, as in the idle
def rot(u,w,a):
    a=math.radians(a); return (u*math.cos(a)-w*math.sin(a), u*math.sin(a)+w*math.cos(a))
def seg(p,a,l):
    a=math.radians(a); return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))
N4=((1,0),(-1,0),(0,1),(0,-1))
def interior(t):
    """a finished part without its outside outline, ready to be moved or turned"""
    return {q:p for q,p in t.p.items() if not (p==K and any((q[0]+a,q[1]+b) not in t.p for a,b in N4))}
def stamp(v,tex,piv,dst,ang=0,sq=1.0):
    """place a drawing with piv on dst, turned by ang; the outline is redrawn after turning so it stays clean"""
    out={}; ang=(ang+180)%360-180
    if ang==0 and sq==1.0:
        dx,dy=round(dst[0]-piv[0]),round(dst[1]-piv[1]); out={(x+dx,y+dy):p for (x,y),p in tex.items()}
    else:
        dst=(round(dst[0]),round(dst[1])); r=max(math.hypot(x-piv[0],y-piv[1]) for x,y in tex)+2; n=int(r)+1
        for X in range(-n,n+1):
            for Y in range(-n,n+1):
                u,w=rot(X+.5,Y+.5,-ang); q=(math.floor(u/sq+piv[0]),math.floor(w+piv[1]))
                if q in tex: out[(dst[0]+X,dst[1]+Y)]=tex[q]
        for q in [q for q in out if sum((q[0]+a,q[1]+b) in out for a,b in N4)<=1]: del out[q]   # stray corner pixels
    for (x,y) in out:
        for a,b in N4:
            if (x+a,y+b) not in out: v.p[(x+a,y+b)]=K
    v.p.update(out)
# ---- faces -----------------------------------------------------------------------------------------------
PAIN={
 'Kanye':{9:"sddssskkssskkssss.",10:"sddskkssddssskkss.",11:"sddssssssddssssss.",12:".ddskkkkddskkkkss.",14:"..dssssskkkkkssss.",15:"..dsssskwwwwwksss.",16:"..ddsskkmmmmmkkss.",17:"..ddssskmmmmmkss.."},
 'Steve Jobs':{10:"sddoiiiioooiiiio..",11:"sddokkkkodokkkko..",16:"..bbbbkwwwwwkbbb..",17:"..bbbbkmmmmmkbbb..",18:"...bbbkmmmmkbbb..."},
 'RFK':{9:"sddsssggsssggssss.",10:"sddsggssddsssggss.",11:"sddskkkksddkkkkss.",16:"..ddskkkkkkkkdsss.",17:"..ddskwwwwwwksss..",18:"...ddskmmmmksss..."},
 'Hank Hill':{9:"sddkkwwwkskwwwkks.",10:"sddkwkkwkkkwkkwks.",11:"sddkkwwwkskwwwkks.",15:"..dssssskkkkkssss.",16:"..dsssskwwwwwksss.",17:"..ddssskmmmmmksss.",18:"..ddssdkkkkkdssss."},
 'FS Martin Genius':{16:"..ddcskwkwkwwksss.",17:"..ddsskwkwkwwkss..",18:"...ddsskkkkkkss..."},
 'Chris':{10:"..bbbbbbbbbbbbbbbbbbbnNNnnnn",11:"..bbbbkkkkkbkkkkkbbbbnnnnnnn",12:"..bbbbbbbbbbbbbbbbbbbnnnnnnn",16:"..dbbbbbbkkkkkkkkbbbbbbbbd..",17:"..ddbbbbbkwwwwwwkbbbbbbdd...",18:"..ddbbbbbkmmmmmmkbbbbdd.....",19:"...ddbbbbbkkkkkkbbbdd......."},
}
def headtex(name,kind='face'):
    rows,p=getattr(heads,F[name]['head']); p=dict(p); p.setdefault('m',rgb('#8f3a34')); rows=list(rows)
    if kind=='pain':
        for i,s in PAIN[name].items(): assert len(s)==len(rows[0]),(name,i,len(s)); rows[i]=s
    t={(x,y):p[ch] for y,r in enumerate(rows) for x,ch in enumerate(r) if ch!='.'}
    if kind=='back':        # the back of the head, for somersaults and head-down poses
        o={}
        for (x,y) in t:
            ch=rows[y][x]
            if name=='Chris':
                if x>18: continue
                k=ch if y<5 else 'd' if x<4 or y>17 else 'b'
            elif y>=17: k='d' if name!='Steve Jobs' else 's'
            elif name=='Kanye': k='H' if 2<=y<=5 and 5<=x<=11 else 'h'
            elif name=='Steve Jobs': k='l' if ((x-9)/4.6)**2+((y-4.5)/4)**2<1 else 'G' if x>4 else 'g'
            elif name=='RFK': k='g' if x<3 or y>14 else 'L' if (x+y//5)%4<2 and 1<y<13 else 'G'
            elif name=='Hank Hill': k='H' if y in(1,2) and 3<=x<=13 else 'h'
            else: k='H' if (x+y//3)%4==0 and 1<y<13 else 'h'
            o[(x,y)]=p[k]
        t=o
    return t
# ---- limbs -----------------------------------------------------------------------------------------------
def leg(v,name,hip,th,sh,ft=None,l=(9,9)):
    """thigh, shin and shoe with a real knee. ft = shoe angle (0 flat, + toe down); by default it follows the shin"""
    f=F[name]; kn=seg(hip,th,l[0]); an=seg(kn,sh,l[1]); ft=-sh if ft is None else ft
    pts=[(-7,2.6),(1,2.6),(8,5.4),(8,8),(-8,8),(-8,4.6)]; P=[(an[0]+a,an[1]+b) for a,b in (rot(x,y,ft) for x,y in pts)]
    m=poly(*P); v.part(m,c(f['shoe']),c(f['shoeS']),(3,-1) if abs(ft)<50 else (1,1))
    v.dots([(x,y) for (x,y) in m if rot(x+.5-an[0],y+.5-an[1],-ft)[1]>=6.7],c(f['sole']))
    up=cap(hip,kn,5.3,4.9); lo=cap(kn,an,4.9,4.4); m=up|lo; v.part(m,c(f['leg']),c(f['legS']),(3,-1))
    if name=='RFK':
        for a,b,A in ((hip,kn,th),(kn,an,sh)):
            for o in (-2.6,.4,3): 
                n=seg((0,0),A+90,o); L=line((a[0]+n[0],a[1]+n[1]),(b[0]+n[0],b[1]+n[1])); v.dots([q for i,q in enumerate(L) if q in m and i%3 and v.p[q]!=K],c('#41568f'))
    if name=='Chris':       # rolled cuffs
        d=seg((0,0),sh,1); cu={q for q in lo if (q[0]+.5-an[0])*d[0]+(q[1]+.5-an[1])*d[1]>=-.6}
        v.part(cu,c('#c9ebdf'),c('#8cc0b4'),(2,-1))
    bend=((th-sh+180)%360)-180                    # crease behind a bent knee
    if abs(bend)>25: e=seg(kn,(th+sh)/2+(-90 if bend>0 else 90),2.5); v.dots([(int(e[0]),int(e[1])),(int(e[0]),int(e[1])+1)],c(f['legS']) if name!='RFK' else c('#0b1224'))
def saber(v,h,a,n=26):
    tip=seg(h,180-a,n+4); base=seg(h,180-a,5); G,Wt=c('#17c44a'),c('#d9ffe0')
    v.dots(cap(base,tip,2.3),G); v.dots(cap(base,tip,1.1),Wt); v.part(cap(seg(h,-a,3),base,1.6),c('#b7bcc6'),c('#6d7280'),(1,0))
def hold(v,name,h,a):
    if name=='RFK': return saber(v,h,a)
    t=Cv(9,9); prop(t,name,0,0,F[name]); stamp(v,interior(t),(0,0),h,a)
def arm(v,name,sh,up,fo,l,p=None):
    f=F[name]; el=seg(sh,up,l[0]); ha=seg(el,fo,l[1]); sleeve(v,sh,el,ha,f,name in('Hank Hill','FS Martin Genius'))
    e=seg(ha,fo,1.6)
    if p is not None: hold(v,name,e,p)
    fist(v,e[0],e[1],f,3.2)
# ---- figure ----------------------------------------------------------------------------------------------
def figure(name,P):
    f=F[name]; v=Cv(96,78); G=P.get('spin',0); ang=P.get('ang',0); td=P.get('td',0); sq=P.get('sq',1.0); hip=(CX+P.get('hx',0),52); l=P.get('l',(9,9)); al=P.get('al',(8.5,8.5))
    lean=0; TA=ang+G
    if G==0 and sq==1 and abs(ang)<=16: lean=round(20*math.tan(math.radians(ang))); TA=0      # small leans are sheared, which keeps the clothes crisp
    at=lambda u,w,k=1.0:(lambda q:(hip[0]+q[0],hip[1]+q[1]))(rot((u+lean*k)*sq,w,TA))
    t=Cv(9,9); torso(t,f,name,td,lean); tex=interior(t)
    if P.get('back'):
        for q in tex:
            if q[1]<(49 if name in('Hank Hill','Chris') else 99): tex[q]=c(f['topS']) if q[0]<CX-6 else c(f['top'])   # keep only belt / ribbing
    hw=P.get('hw',4.2); far,near=P['far'],P['near']
    pa=P.get('prop'); pn=pa if name in NEAR_PROP else None; pf=pa if name not in NEAR_PROP|{'Chris'} else None
    if name=='Chris': pf=None
    def L(which,s): d=P[which]; leg(v,name,at(s*hw,-1,0),d[0]-G,d[1]-G,(d[2]+G) if len(d)>2 else 0 if (G==0 and not P.get('lift') and abs(d[1])<=36) else None,l)
    def A(which,s,pp): d=P[which]; arm(v,name,at(-11 if s<0 else 10,-15+td,.8),d[0]-G,d[1]-G,al,None if pp is None else pp+G)
    def legs(): L('far',1); L('near',-1)
    def body(): stamp(v,tex,(CX,52),hip,TA,sq)
    def head():
        n=at(0,-21+td); n=(n[0]+P.get('hd',(0,0))[0],n[1]+P.get('hd',(0,0))[1]); H=P.get('hr',0)+G
        if name not in('Steve Jobs','Chris') and not P.get('noneck'): e=rot(0,-4,H); v.part(cap(at(0,-24+td),(n[0]+e[0],n[1]+e[1]),4.3),c(f['skinS']),None)
        stamp(v,headtex(name,P.get('face','face')),(10,23),n,H)
    acts={'fa':lambda:A('fa',1,pf),'legs':legs,'body':body,'head':head,'na':lambda:A('na',-1,pn)}
    for k in P.get('order',('fa','legs','body','head','na')): acts[k]()
    v.outer()
    # energy blade: green rim instead of a black one
    glow={q for q,p in v.p.items() if p==c('#17c44a')}
    for (x,y) in glow:
        for a,b in N4:
            q=(x+a,y+b)
            if v.p.get(q)==K and all(v.p.get((q[0]+i,q[1]+j),K) in (K,c('#17c44a'),c('#0b7a2c')) for i,j in N4): v.p[q]=c('#0b7a2c')
    body_low=max(y for (x,y),p in v.p.items() if p not in (c('#17c44a'),c('#0b7a2c'),c('#d9ffe0')))
    s=GROUND-P.get('lift',0)-body_low; v.p={(x,y+s):p for (x,y),p in v.p.items()}
    return v
# ---- poses -----------------------------------------------------------------------------------------------
def D(**k): return k
def swap(p): q=dict(p); q['near'],q['far'],q['na'],q['fa']=p['far'],p['near'],p['fa'],p['na']; return q
R=[D(hw=1.4,ang=12,near=(30,0),far=(-5,-80),na=(-50,20),fa=(35,138),prop=10),
   D(hw=1.4,ang=13,near=(8,-20),far=(32,-72),na=(-25,45),fa=(12,118),prop=10),
   D(hw=1.4,ang=14,near=(-26,-52),far=(72,-5),na=(15,112),fa=(-25,40),prop=15),
   D(hw=1.4,ang=15,near=(-58,-80),far=(76,48),na=(50,122),fa=(-60,-10),prop=20,lift=3)]
FD=('legs','fa','body','head','na'); FF=('legs','body','fa','head','na')
SQ1=D(near=(-58,4),far=(60,0),td=3,na=(-45,35),fa=(45,150),l=(8,8),prop=0,order=FF)
SQ2=D(near=(-72,8),far=(74,-4),td=5,na=(-50,45),fa=(45,150),l=(8,8),prop=0,order=FF)
J34=D(spin=120,ang=10,near=(35,-30),far=(62,-5),na=(60,110),fa=(80,140),face='back',lift=15)
KNEEL=D(ang=16,near=(-18,-90),far=(82,-4),na=(4,8),fa=(45,135),hr=8,face='pain',order=FF)
LIE=dict(spin=-90,sq=.6,near=(0,0),far=(4,2),na=(4,8),fa=(-6,0),l=(10,10),hd=(0,-2),hw=3,face='pain',noneck=True)
DASH=[D(near=(-50,4),far=(48,0),td=2,na=(-35,70),fa=(30,115),prop=0,order=FF),
      D(near=(-64,-42),far=(64,55,-18),na=(-55,5),fa=(48,75),prop=15,order=FF),
      D(near=(-58,-25),far=(60,32,0),td=1,na=(-50,15),fa=(45,75),prop=10,order=FF),
      D(near=(-36,-4),far=(36,4),td=1,na=(-45,30),fa=(38,85),prop=5,order=FF)]
JUMP=[D(ang=6,near=(-4,-6,38),far=(42,-55),na=(20,150),fa=(40,160),l=(8,8),lift=2,order=FF),
      D(ang=10,td=5,near=(-74,24),far=(86,-26),na=(-20,60),fa=(42,52),lift=13,order=('fa','body','legs','head','na')),
      J34,J34,
      D(spin=180,td=3,l=(5,6),near=(-24,6),far=(28,-4),na=(140,170),fa=(150,175),face='back',back=True,lift=14,order=('na','fa','head','legs','body')),
      D(spin=-90,hx=15,ang=10,sq=.8,near=(98,38),far=(82,58),na=(70,60),fa=(60,70),lift=17,order=('fa','head','body','legs','na')),
      D(near=(-20,0,22),far=(56,-16),na=(-40,110),fa=(40,140),lift=3,order=FF)]
KDOWN=[D(ang=26,near=(18,-22),far=(44,-38),na=(35,20),fa=(55,30),hr=14,face='pain',lift=2),
       D(spin=-66,hx=11,near=(44,8),far=(14,34),na=(60,88),fa=(98,112),face='pain',lift=6),
       D(spin=-78,hx=9,ang=8,sq=.8,near=(68,72),far=(80,92),na=(48,74),fa=(80,95),face='pain',hr=12,order=('fa','head','body','legs','na'))]
GETUP=[dict(LIE,sq=.52),dict(LIE,near=(14,-8),far=(8,0),na=(12,30),lift=1),dict(LIE,near=(10,-2),far=(0,0)),
       D(td=9,near=(-80,14),far=(82,-10),na=(-34,-6),fa=(36,8),l=(8,5),hd=(1,14),face='back',noneck=True,order=('legs','body','na','fa','head')),
       D(td=6,near=(-78,14),far=(80,-8),na=(-22,0),fa=(36,14),l=(8,6),hd=(1,5),face='pain',order=('legs','body','fa','head','na')),
       KNEEL,dict(KNEEL,td=1,hd=(0,0))]
HIT=D(ang=-24,near=(-42,12,-22),far=(80,44,-34),na=(-92,-104),fa=(96,82),hr=-20,face='pain',lift=2)
REEL=D(ang=-15,near=(-30,-4),far=(34,-10),na=(-40,62),fa=(48,162),hr=-30,face='pain',order=FF)
FALL=[D(ang=36,near=(-40,-44),far=(-30,-38),na=(24,112),fa=(30,62),hr=16,face='pain')]
DEAD=[D(ang=62,near=(-64,-72),far=(-56,-66),na=(42,18),fa=(60,30),hr=36,face='pain'),
      D(spin=90,sq=.6,near=(0,0,-50),far=(-4,-2,-50),na=(176,180),fa=(168,176),l=(10,10),hd=(0,1),hw=3,face='back',back=True,noneck=True)]
# move name (as in Obama's prefab) -> [(drawing key, ticks)]; a key used twice is the same drawing, exactly as the game reuses its own
S={'squat':[SQ1,SQ2],'dash':DASH,'run':R+[swap(p) for p in R],'turn':[D(ang=46,near=(-40,-12),far=(84,-2),na=(-62,-78),fa=(16,28),hr=12,prop=60,order=FF)],
   'air':[D(ang=4,near=(-10,-24,36),far=(62,-20),na=(-35,78),fa=(20,128),lift=1,prop=0,order=FF),D(near=(-3,-20,32),far=(56,-34),na=(-45,88),fa=(30,135),lift=1,prop=0,order=FF),
          D(near=(-8,-10,20),far=(52,-26),na=(-62,112),fa=(52,152),lift=1,prop=0,order=FF),D(near=(-16,4,16),far=(56,-10),na=(-100,165),fa=(92,172),lift=1,prop=0,order=FF)],
   'jump':JUMP,'hit':[HIT],'reel':[REEL],'fall':FALL,'dead':DEAD,'kdown':KDOWN,'getup':GETUP}
HOLD=1000000
MOVES={
 'Dash':[('dash',0,2),('dash',1,4),('dash',2,6),('dash',3,10)],'Reverse Dash':[('dash',0,2),('dash',1,4),('dash',2,6),('dash',3,10)],
 'Run':[('run',i,t) for i,t in enumerate((4,6,6,4,4,6,6,4))],'TurnAround':[('turn',0,1)],
 'JumpSquat':[('squat',0,1),('squat',1,2)],'Grounding':[('squat',1,2),('squat',0,1)],
 'Jump':[('jump',i,t) for i,t in zip((0,1,2,2,4,5,6),(3,4,5,4,3,4,3))],'DoubleJump':[('jump',i,t) for i,t in zip((0,1,2,2,4,5,6),(3,4,5,4,3,4,3))],
 'AirIdleUp':[('air',0,2)],'IdleSlowUp':[('air',1,2)],'AirIdleSlowDown':[('air',2,2)],'AirIdleDown':[('air',3,2)],
 'Hit':[('hit',0,10000)],'Tumble (1)':[('reel',0,1)],'SuperTumble':[('reel',0,1)],'Grabbed (1)':[('reel',0,10000000)],'GetShot':[('reel',0,120)],
 'Fall':[('fall',0,1)],'Dead':[('dead',0,3),('dead',1,100000000)],
 'JFK L':[('kdown',0,3),('kdown',1,3),('kdown',2,1000)],'NonLethalAnim (no automatic enemy win pose)':[('kdown',0,3),('kdown',1,3),('kdown',2,1000)],
 'SuperGrounded':[('getup',2,1)]}
for n in ('JFK L Grounded','NonLethalGrounded'): MOVES[n]=[('getup',i,t) for i,t in zip((0,0,1,1,2,3,4,5,6),(HOLD,3,3,3,10,3,3,3,HOLD))]
DRAW=sorted({(k,i) for m in MOVES.values() for k,i,_ in m})
def draw(name,key,i): return figure(name,S[key][i])
