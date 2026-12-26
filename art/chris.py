"""Chris. Mostly head: a tall column with a long snout on a small pear-shaped sweater, stubby cuffed legs, big sneakers.
He fights with his hands in his pockets, leans back, and never hurries. Only the ball wakes him up."""
import math
from body import *
from human import tube
FUR,FD,FL='#b9803d','#8a5a28','#d6a260'; SW,SD,SL='#a4a8a9','#73787b','#c6cacb'; PT,PD,PL='#86cdb9','#54988a','#b9ebdc'; RED,RD='#b9483a','#7a2a24'; WH,WD='#f1ede0','#b9b3a0'; NOSE,NH='#120f10','#4b4648'
ORA,OD,OH='#e8792b','#a8481a','#ffb066'
def ball(p,x,y,r=5.2,spin=0,sq=1.0,fire=False,line=True):
    q=p.at(x,y,0,1,1,sq); m=p.part(q.ell(0,0,r),ORA if not fire else '#ff9b2e',OD if not fire else '#e0431c',(1.5,-1.5),OH if not fire else '#fff0a0',(-1.6,1.6),line); o=q.at(0,0,spin)
    n=max(8,int(12*p.k))
    for f in (lambda t:(t*r,0),lambda t:(0,t*r),lambda t:(r*(.92-.5*(1-t*t)),t*r),lambda t:(-r*(.92-.5*(1-t*t)),t*r)):
        pts=[f(-1+2*i/n) for i in range(n+1)]
        for a,b in zip(pts,pts[1:]): o.stroke('#3a1608',a,b,.9,on=m)
    return m
def ears(p,back=0,wig=0):
    for x,a,s in ((-7.4,-4,1.1),(-.6,15,1.05)):
        e=p.at(x,-20.5,a-back*(38 if s==1 else 48)+wig); e.part(e.poly((-2.4*s,1),(-2.9*s,-4),(-2*s,-9),(-.2,-10.8*s),(1.8*s,-9),(2.7*s,-4),(2.2*s,1)),FUR,FD,(1,-1),FL,(-1,1)); e.part(e.poly((-.9,-1),(-.9,-6),(.2,-8),(1.2,-6),(1.2,-1)),FD,line=False)
def head(p,face='chill',ear=0,wig=0):
    """origin = where the neck enters the sweater; the column and the chin are one shape"""
    ears(p,ear,wig); m=p.part(p.poly((-8.6,5),(-10.2,-1),(-11,-8),(-10.8,-16),(-8.6,-20.4),(-4,-22.4),(3,-22),(10,-19.6),(17,-18.6),(21.6,-17.4),(22,-5.6),(16,-3.4),(11,-2.2),(8.8,.6),(8.2,5)),FUR,FD,(3,-1),FL,(-1,2))
    n=p.part(p.poly((18.4,-18.6),(22.4,-20.4),(26.8,-18),(29,-12.6),(27.8,-6.6),(24,-3.4),(19.6,-4.4),(17.8,-9),(17.4,-14)),NOSE); p.part(p.ell(24,-16.4,2.3,1.5),NH,line=False); 
    e='#1a1210'
    if face in('chill','smirk'):
        for x in (-7,1): p.ink(e,*[(x+i,-15) for i in range(5)]); p.ink(WH,(x+1,-14),(x+2,-14)); p.ink(e,(x+3,-14),(x+4,-14),(x+3,-13),(x+2,-13)); p.ink(FD,(x+1,-13),(x+4,-13))
        p.ink(e,*[(-7+i,-18) for i in range(4)],(1,-18),(2,-19),(3,-19),(4,-19),(5,-18))
    elif face=='sharp':      # the switch flips
        for x,d in ((-7,1),(2,-1)):
            p.ink(e,*[(x+i,-17+(i//2 if d>0 else (4-i)//2)) for i in range(5)],*[(x+i,-18+(i//2 if d>0 else (4-i)//2)) for i in range(5)]); p.ink(WH,*[(x+i,-14) for i in range(1,5)],*[(x+i,-13) for i in range(1,5)]); p.ink('#ff8a1e',(x+2,-14),(x+3,-14),(x+2,-13),(x+3,-13)); p.ink(e,(x+3,-13))
    elif face=='pain':
        for x in (-7,1): p.ink(e,(x,-16),(x+1,-15),(x+2,-14),(x+1,-13),(x,-12),(x+3,-14)) if x<0 else p.ink(e,(x+4,-16),(x+3,-15),(x+2,-14),(x+3,-13),(x+4,-12))
    elif face=='shut':
        for x in (-7,1): p.ink(e,*[(x+i,-14) for i in range(5)],(x,-15),(x+4,-15))
    p.ink('#d8704a',(-9,-10),(-8,-10),(-8,-9),(-9,-8))
    if face=='yell': 
        for x,d in ((-7,1),(2,-1)): p.ink(e,*[(x+i,-18+(i//2 if d>0 else (4-i)//2)) for i in range(5)]); p.ink(WH,*[(x+i,-15) for i in range(1,5)],*[(x+i,-14) for i in range(1,5)]); p.ink('#ff8a1e',(x+3,-15),(x+3,-14))
        q=p.part(p.poly((-3,-9),(15,-8),(14,-2),(6,1),(-1,-2)),'#5a1c1c'); p.part(p.poly((2,-3),(11,-3),(6,0)),'#e08070',line=False); p.ink(WH,*[(i,-8) for i in range(0,14)])
    elif face=='pain': p.ink(e,(0,-5),(1,-6),(2,-5),(3,-6),(4,-5),(5,-6),(6,-5))
    elif face=='sharp': p.ink(e,*[(i,-5) for i in range(-1,9)],(9,-6),(10,-7)); p.ink(WH,(4,-6),(5,-6),(6,-6))
    else: p.ink(e,(-3,-7),(-2,-6),(-1,-5),*[(i,-5) for i in range(0,6)],(6,-6),(7,-7))
def torso(p):
    m=p.part(p.poly((-6.4,-18),(6,-18),(8.6,-14),(10.4,-8),(12.8,-3.4),(12,.4),(9.6,1.4),(-9.6,1.4),(-12,.2),(-12.6,-3.6),(-10,-9),(-8.8,-14)),SW,SD,(3,-1),SL,(-2,2)); 
    [p.stroke(SD,a,b,1,on=m) for a,b in (((-10,-4),(-5,-6)),((9,-5),(5,-3)),((-3,-3),(1,-5)))]; h=p.part(p.poly((-9.8,.2),(9.8,.2),(9.2,3.6),(-9.2,3.6)),SD); p.ink(SW,*[(i,1) for i in range(-9,10,2)],*[(i,2) for i in range(-9,10,2)],on=h)
    q=p.part(p.poly((-8.4,-20.4),(7.8,-20.4),(8.2,-16.6),(-8.8,-16.6)),SL,SD,(3,0)); p.ink(SD,*[(i,-19) for i in range(-8,8,2)],*[(i,-18) for i in range(-8,8,2)],on=q); return m
def leg(p,hip,th,sh,ft=None,l=(8,7.6)):
    kn=seg(hip,th,l[0]); an=seg(kn,sh,l[1]); ft=-sh if ft is None else ft; s=p.at(an[0],an[1],ft)
    b=s.part(s.poly((-5.4,-2.6),(3.6,-2.6),(7.4,.4),(11.6,.6),(13.6,3),(13.4,6),(-6.4,6),(-6.4,1)),RED,RD,(3,-1)); s.part(s.poly((7,.8),(11.6,.6),(13.6,3),(13.4,5),(7,5)),WH,line=False); s.part(s.poly((-6.6,4.4),(13.8,4.4),(13.4,6.6),(-6.4,6.6)),WH,WD,(9,0)); s.ink(WH,(1,-1),(2,0),(3,1))
    m=p.part(tube(p,(hip,kn,an),[(0,5.8,6),(.6,6.2,5.8),(1,5.0,6.8),(1.4,6.2,5.2),(2,5.8,5.8)]),PT,PD,(3,-1),PL,(-2,1)); p.stroke(PD,(kn[0]-3.6,kn[1]-1),(kn[0]+2.6,kn[1]+.8),1,on=m); p.stroke(PL,(kn[0]+1,kn[1]-3),(kn[0]+4,kn[1]-2),1,on=m); u=seg((0,0),sh,1); a=seg(an,sh,-2.6); w=(u[1]*6.9,-u[0]*6.9); p.part(p.poly((a[0]-w[0],a[1]-w[1]),(a[0]+w[0],a[1]+w[1]),(an[0]+w[0]+u[0]*1.5,an[1]+w[1]+u[1]*1.5),(an[0]-w[0]+u[0]*1.5,an[1]-w[1]+u[1]*1.5)),PL,PD,(3,-1))
    return an
def arm(p,sh,up,fo,l=(8,8),hand='fist'):
    el=seg(sh,up,l[0]); ha=seg(el,fo,l[1]); w=seg(ha,fo,3.6)
    p.v.soft=True
    if hand: q=p.at(*seg(ha,fo,2.4),-fo); q.part(q.poly((-3,-2.4),(2.6,-2.6),(4,0),(3.8,3.2),(2,4.8),(-2.2,4.6),(-3.6,2)),FUR,FD,(1,-1),FL,(-1,1)); q.ink(FD,(-1,3),(1,3),(-1,2),(1,2))
    p.v.soft=False; m=p.arm(tube(p,(sh,el,ha),[(0,4.0,4.0),(.5,4.6,4.0),(1,4.2,5.2),(1.5,5.0,4.4),(1.8,4.6,4.4),(1.86,3.2,3.2),(2,3.2,3.2)]),sh,SW,SD,(2,-1),SL,(-2,1)); p.stroke(SD,(el[0]-1,el[1]-2),(el[0]+2,el[1]),1,on=m); return w
def figure(P,v=None,at=(0,0),k=1.0,fx=1,g=True):
    """a torso lean, h head tilt, near/far=(thigh,shin,foot), na/fa=(upper,fore) or 'pocket'"""
    v=v or Cv(1,1); fresh(v); o=Pen(v).at(*at,0,k,fx); a=P.get('a',0); hip=(0,P.get('hy',0)); sp=P.get('spin',0)
    if sp: o=o.at(0,-14,sp).at(0,14)
    T=o.at(*hip,a); hw=P.get('hw',5.2); ln=P.get('l',(8,7.6)); f,n=P['far'],P['near']; J=lambda u,w:(lambda q:(hip[0]+q[0],hip[1]+q[1]))(rot(u,w,a))
    def A(w,x):
        d=P.get(w,'pocket'); s=J(x,-12.5)
        if d=='pocket':
            d_=1 if x>0 else -1; el=J(x+d_*(5.2 if x<0 else 3.6),-5.5); ha=J(x+d_*-1.5,1.5); m=o.arm(tube(o,(s,el,ha),[(0,3.8,3.8),(.6,4.2,4.2),(1,4.2,4.8),(1.6,3.8,3.8),(2,3,3)]),s,SW,SD,(2,-1),SL,(-2,1)); o.stroke(SD,(el[0]-2,el[1]-1),(el[0]+2,el[1]+1),1,on=m); return None
        return arm(o,s,d[0],d[1],P.get('al',(8,8)))
    hands={}
    acts={'fa':lambda:hands.__setitem__('f',A('fa',8.5)),'legs':lambda:(leg(o,J(hw,0),*f,l=ln),leg(o,J(-hw,0),*n,l=ln)),'body':lambda:torso_on(v,lambda:torso(T),k),'head':lambda:worn(v,lambda:head(T.at(P.get('hx',0),-17.5+P.get('hd',0),P.get('h',0)),P.get('face','chill'),P.get('ear',0),P.get('wig',0))),'na':lambda:hands.__setitem__('n',A('na',-9))}
    for x in P.get('order',('fa','legs','body','head','na')): acts[x]()
    if P.get('ball'): b=P['ball']; ball(o,*b[:2],spin=b[2] if len(b)>2 else 0,sq=b[3] if len(b)>3 else 1)
    v.hands={x:o.P(q) if q else None for x,q in hands.items()}
    if g: v.outer(); ground(v,0,P.get('lift',0))
    return v
def balled(i,lift=0,r=17):       # "All Balled Up": he is the ball
    v=Cv(1,1); o=Pen(v); q=o.at(0,0,i*45); m=o.part(q.ell(0,0,r),FUR,FD,(4,-3),FL,(-3,3))
    s=q.part(q.poly((-r,2),(r,2),(r,r),(-r,r))&m,SW,SD,(3,-2),line=False); q.stroke(K,(-r,2),(r,2),1.2,on=m)
    q.part(q.poly((-r,9),(r,9),(r,r),(-r,r))&m,PT,PD,(3,-2),line=False); q.stroke(K,(-r,9),(r,9),1.2,on=m); q.part(q.ell(10,-7,4.2,5),NOSE); q.ink('#1a1210',*[(-6+j,-6) for j in range(5)],*[(1+j,-7) for j in range(4)],(0,-1),(1,0),(2,0),(3,0),(4,-1))
    q.part(q.poly((-6,12),(6,11),(8,15),(-5,16))&m,RED,line=False); v.outer(); return ground(v,0,lift)
D=lambda **k:k; PK='pocket'
IDLE=[D(a=-5,h=4,near=(-4,0),far=(8,0)),D(a=-5,h=4,hd=.4,near=(-4,0),far=(8,0)),D(a=-6,h=5,hd=1,near=(-4,0),far=(8,0),face='shut',wig=4),D(a=-6,h=5,hd=1,near=(-4,0),far=(8,0),wig=-3),D(a=-5,h=4,hd=.4,near=(-4,0),far=(8,0))]
STEP=[(26,8),(14,2),(2,-4),(-10,-12),(-22,-34),(-14,-58),(8,-50),(26,-16)]     # an unhurried stroll, whatever the ground speed
RUN=[D(a=-9,h=9,hy=(0,1,0,-1)[i%4],near=STEP[i],far=STEP[(i+4)%8],wig=(0,5,0,-5)[i%4],hw=3) for i in range(8)]
DASH=[D(a=-14,h=12,near=(14,30,0),far=(34,44,0),ear=.4),D(a=-20,h=17,near=(26,44,-6),far=(48,58,-6),ear=.8),D(a=-20,h=17,near=(28,46,-6),far=(50,60,-6),ear=1),D(a=-12,h=10,near=(12,22,0),far=(32,32,0),ear=.5)]
SQUAT=[D(a=-4,h=4,near=(-40,20),far=(44,-16),l=(6,5)),D(a=-3,h=3,near=(-56,26),far=(60,-22),l=(6,4.5))]
JUMP=[D(a=-4,h=2,near=(-8,-8,30),far=(20,-30),lift=2,ear=.5),D(a=-8,h=4,near=(30,-30),far=(62,-20),lift=10,ear=.8),D(a=-14,h=8,near=(50,-10),far=(78,10),lift=14),D(a=-16,h=10,near=(56,10),far=(80,30),lift=14,face='shut'),D(a=-8,h=6,near=(20,-10),far=(50,0),lift=9),D(a=-4,h=4,near=(-10,2),far=(24,-4),lift=3)]
AIR=[D(a=-6,h=3,near=(-6,-20,28),far=(34,-30),lift=1,ear=.7),D(a=-8,h=4,near=(10,-24,20),far=(48,-20),lift=1,ear=.4),D(a=-8,h=5,near=(14,-6,6),far=(44,-10),lift=1),D(a=-4,h=6,near=(-8,6),far=(30,0),lift=1,ear=-.3)]
PUNCH=[D(a=-14,h=8,near=(-14,-4),far=(20,0),na=(-70,-20)),D(a=16,h=-8,near=(-34,-18),far=(36,-6),na=(86,92),al=(10,13),face='smirk'),D(a=14,h=-6,near=(-32,-16),far=(34,-6),na=(82,90),al=(10,11),face='smirk'),D(a=10,h=-4,near=(-28,-12),far=(30,-4),na=(70,92),al=(9,9),face='smirk'),D(a=0,h=0,near=(-14,-4),far=(18,-2),na=(10,40))]
HIT=[D(a=-24,h=-14,near=(-20,10),far=(50,36,-24),na=(-60,-110),fa=(60,110),face='pain',ear=1.2,lift=2)]; REEL=[D(a=-20,h=-20,near=(-26,-4),far=(28,-4),na=(-50,-20),face='pain',ear=1.2)]
FALL=[D(spin=-60,near=(20,-20),far=(50,0),na=(-30,-80),fa=(60,120),face='pain',ear=1,lift=6)]
KDOWN=[D(a=-20,h=-10,near=(10,-10),far=(40,10),na=(-50,-100),fa=(70,120),face='pain',ear=1,lift=4),D(spin=-70,near=(30,10),far=(50,20),na=(-20,-60),fa=(60,100),face='pain',ear=1,lift=5),D(spin=-90,near=(0,0),far=(10,4),face='pain',ear=.6)]
LIE=D(spin=-90,near=(0,0),far=(8,2),face='shut',ear=.2)
GETUP=[LIE,D(spin=-90,near=(0,0),far=(8,2),face='chill'),D(a=-40,h=24,near=(74,84,-6),far=(86,92,-6),face='chill',hy=0),D(a=-10,h=8,near=(-50,20),far=(56,-20),l=(6,5)),IDLE[0]]
DEAD=[D(spin=-60,near=(10,0),far=(30,0),face='pain',lift=4),LIE]
TURN=[D(a=6,h=-14,near=(-14,0),far=(14,0),wig=8)]; WIN=[D(a=-6,h=5,near=(-4,0),far=(8,0),fa=(70,165),al=(8,6),ball=(24,-41,0)) ,D(a=-6,h=5,near=(-4,0),far=(8,0),fa=(70,165),al=(8,6),ball=(24,-41,45),face='shut'),D(a=-6,h=5,near=(-4,0),far=(8,0),fa=(70,165),al=(8,6),ball=(24,-41,90)),D(a=-6,h=5,near=(-4,0),far=(8,0),fa=(70,165),al=(8,6),ball=(24,-41,135))]
def frames():
    F=lambda L:[figure(P) for P in L]
    return {'idle':(F(IDLE),[9]*5),'run':(F(RUN),[4,6,6,4,4,6,6,4]),'walk':(F(DASH),[2,4,6,10]),'squat':(F(SQUAT),[1,2]),'jump':(F(JUMP),[3,4,9,3,4,3]),'doublejump':([balled(i,8) for i in range(6)],[3,4,9,3,4,3]),'air':(F(AIR),[2]*4),'turn':(F(TURN),[1]),'punch':(F(PUNCH),[5,2,2,2,10]),
     'hit':(F(HIT),[10]),'reel':(F(REEL),[10]),'fall':(F(FALL),[4]),'kdown':(F(KDOWN),[3,3,20]),'getup':(F(GETUP),[20,8,10,6,6]),'dead':(F(DEAD),[3,60]),'win':(F(WIN),[6]*4)}
if __name__=='__main__':
    import sys,pngio
    S=frames(); pngio.montage(sys.argv[1]+'/v/chris.png',[cells(v) for k,(f,_) in S.items() for v in f],11,150,144,(150,150,160)); print({k:len(f) for k,(f,_) in S.items()}); v=S['idle'][0][0]; print('height',1-min(y for _,y in v.p),'width',max(x for x,_ in v.p)-min(x for x,_ in v.p)+1)
