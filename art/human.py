"""Two-legged fighters on the body engine. Every number that makes a silhouette (heights, widths, limb lengths, shoulders,
stoop) and every pose belongs to the fighter, not to this file."""
from body import *; import heads, moves
D=lambda **k:k
def tex(p,cells,ox,oy):          # place a pixel-map drawing (a face) with any lean, then give it its line
    X=[p.P((x-ox,y-oy)) for x,y in ((-1,-1),(30,-1),(-1,32),(30,32))]; out={}
    for i in range(int(min(q[0] for q in X))-1,int(max(q[0] for q in X))+2):
        for j in range(int(min(q[1] for q in X))-1,int(max(q[1] for q in X))+2):
            u,w=p.L(i+.5,j+.5); z=(math.floor(u+ox),math.floor(w+oy))
            if z in cells: out[(i,j)]=cells[z]
    for z in [z for z in out if sum((z[0]+a,z[1]+b) in out for a,b in N4)<=1]: del out[z]
    for x,y in out:
        for a,b in N4:
            if (x+a,y+b) not in out: p.v.p[(x+a,y+b)]=K
    p.v.p.update(out)
def pixhead(name):
    def f(p,face): p.v.last=None; tex(p,moves.headtex(name,'pain' if face=='pain' else 'back' if face=='back' else 'face'),9,22)
    return f
def tube(o,pts,prof):
    """cloth or flesh round a bent limb, with its own outline front and back. prof = (t, back, front); t counts joints:
    0 = shoulder/hip, 1 = elbow/knee, 2 = wrist/ankle"""
    m=set(); n=len(pts)-1; end=min(n,prof[-1][0]); beg=prof[0][0]
    def at(t):
        for (a,b,f),(a2,b2,f2) in zip(prof,prof[1:]):
            if a<=t<=a2: q=(t-a)/(a2-a) if a2>a else 1; return b+(b2-b)*q,f+(f2-f)*q
        return prof[-1][1:] if t>prof[-1][0] else prof[0][1:]
    for i in range(n):
        if end<=i or beg>=i+1: continue
        (ax,ay),(bx,by)=pts[i],pts[i+1]; L=math.hypot(bx-ax,by-ay) or 1; ux,uy=(bx-ax)/L,(by-ay)/L; t0,t1=max(i,beg),min(i+1,end); F=[]; B=[]
        for t in [t0]+[q[0] for q in prof if t0<q[0]<t1]+[t1]: b,f=at(t); x,y=ax+(bx-ax)*(t-i),ay+(by-ay)*(t-i); F.append((x+uy*f,y-ux*f)); B.append((x-uy*b,y+ux*b))
        m|=o.poly(*F,*B[::-1])
    for i in range(1,n):
        if beg<i<end: b,f=at(i); m|=o.ell(*pts[i],(b+f)/2*.94)
    return m
class Fighter:
    legp=armp=forep=None; wr=6.5; gus=3; FIST=((-2.5,-1.8),(1.9,-2.2),(3.3,-.4),(3.3,2.6),(2.1,4.1),(-1.8,4.1),(-3.1,2)); fk=1.0
    th=9; sh=9; lw=(5.3,4.9,4.4); hw=4.2; ul=8.5; fl=8.5; aw=(4.1,3.6,3.0); sn=(-10,-16); sf=(10,-16); neck=(0,-20); nr=4; nl=-1; short=False; order=('fa','legs','body','head','na'); hr=3.2; two=False; stoop=0
    top=('#222','#111','#333'); leg=('#334','#112',None); skin=('#d98','#a65'); shoes=('#222','#111','#888')
    def shoe(s,p): m=p.part(p.poly((-4.5,-1.5),(2.5,-1.5),(9,1.6),(9,4.5),(-5,4.5),(-5,1)),s.shoes[0],s.shoes[1],(3,-1)); p.part(p.poly((-5,3.4),(9,3.4),(9,4.8),(-5,4.8)),s.shoes[2],line=False)
    def legart(s,p,m,hip,kn,an): pass
    def hand(s,p,w,fo): q=p.at(*w,-fo,s.fk); q.part(q.poly(*s.FIST),s.skin[0],s.skin[1],(1,-1)); q.ink(s.skin[1],(-1,2),(-1,3),(1,2),(1,3)); q.stroke(s.skin[1],(1.6,-1.4),(3.4,1),1)
    def prop(s,p,P): pass
    def back(s,p,P): pass
    def front(s,p,P): pass
    def fx(s,o,P): pass
    def drawleg(s,o,hip,d,P):
        th,sh=d[0],d[1]; l=P.get('l',(s.th,s.sh)); kn=seg(hip,th,l[0]); an=seg(kn,sh,l[1]); ft=d[2] if len(d)>2 else (0 if abs(sh)<34 and not P.get('lift') else -sh); s.shoe(o.at(an[0],an[1]-1,ft)); m=o.part(tube(o,(hip,kn,an),s.legp) if s.legp else o.limb((hip,kn,an),s.lw),s.leg[0],s.leg[1],(3,-1),s.leg[2],(-2,1)); s.legart(o,m,hip,kn,an)
        if abs(((th-sh+180)%360)-180)>25: e=seg(kn,(th+sh)/2+(-90 if th>sh else 90),s.lw[1]*.55); o.ink(s.leg[1],(e[0],e[1]),(e[0],e[1]+1),on=m)
    def drawarm(s,o,sh,d,P,w):
        l=P.get('al',(s.ul,s.fl)); el=seg(sh,d[0],l[0]); ha=seg(el,d[1],l[1]); tip=seg(ha,d[1],1.8); s.grip=getattr(s,'grip',{}); s.grip[w]=(tip,d[1])
        if P.get('pr',True): s.held(o,w,tip,d,P,False)
        o.v.soft=True
        if s.forep:      # a sleeve that ends somewhere, and the bare arm coming out of it
            if s.armp[-1][0]<1.99: o.part(tube(o,(sh,el,ha),s.forep),s.skin[0],s.skin[1],(1,-1))
            s.hand(o,tip,d[1]); s.wrist(o,ha,d[1],w); o.arm(tube(o,(sh,el,ha),s.armp),sh,s.top[0],s.top[1],(2,-1),s.top[2],(-2,1),s.wr,s.gus); s.sleeve(o,sh,el,ha,d,w)
        elif s.armp: s.hand(o,tip,d[1]); s.wrist(o,ha,d[1],w); o.arm(tube(o,(sh,el,ha),s.armp),sh,s.top[0],s.top[1],(2,-1),s.top[2],(-2,1),s.wr,s.gus); s.sleeve(o,sh,el,ha,d,w)
        elif s.short:
            s.hand(o,tip,d[1]); o.part(o.limb((sh,el,ha),(s.aw[0]-.6,s.aw[1]-.5,s.aw[2])),s.skin[0],s.skin[1],(1,-1)); mid=(sh[0]+(el[0]-sh[0])*.7,sh[1]+(el[1]-sh[1])*.7); o.part(o.cap(sh,mid,s.aw[0],s.aw[0]+.3),s.top[0],s.top[1],(2,-1))
        else: s.hand(o,tip,d[1]); o.part(o.limb((sh,el,ha),s.aw),s.top[0],s.top[1],(2,-1),s.top[2],(-2,1))
        o.v.soft=False
        if P.get('pr',True): s.held(o,w,tip,d,P,True)
    def held(s,o,w,tip,d,P,after): pass
    def wrist(s,o,ha,fo,w): pass
    def sleeve(s,o,sh,el,ha,d,w): pass
    def figure(s,P,v=None,at=(0,0),k=1.0,fx=1,g=True):
        v=v or Cv(1,1); fresh(v); o=Pen(v).at(*at,0,k,fx); sp=P.get('spin',0); a=P.get('a',0)+s.stoop*(0 if sp else 1)
        if sp: o=o.at(0,-s.neck[1]*-.6,sp).at(0,s.neck[1]*-.6)
        hip=(P.get('hx',0),P.get('hy',0)); T=o.at(*hip,a,1,1,P.get('sy',1)); J=lambda u,w:(lambda q:(hip[0]+q[0],hip[1]+q[1]))(rot(u,w*P.get('sy',1),a)); hw=P.get('hw',s.hw); s.P=P; s.o=o; s.J=J
        hd=P.get('hd',(0,0)); H=lambda:(lambda q:o.at(q[0]+hd[0],q[1]+hd[1],P.get('h',0)+(0 if not sp else 0)))(J(*s.neck))
        def head():
            q=J(*s.neck); r=J(s.neck[0],s.neck[1]+s.nl)
            if s.nr: o.part(o.cap(r,(q[0]+hd[0],q[1]+hd[1]-1),s.nr+.4,s.nr),s.skin[1],line=True)
            s.head(H(),P.get('face','face'))
        acts={'back':lambda:s.back(T,P),'fa':lambda:P.get('fa') and s.drawarm(o,J(*s.sf),P['fa'],P,'f'),'na':lambda:P.get('na') and s.drawarm(o,J(*s.sn),P['na'],P,'n'),'legs':lambda:(s.drawleg(o,J(hw,-1),P['far'],P),s.drawleg(o,J(-hw,-1),P['near'],P)),'body':lambda:torso_on(v,lambda:s.torso(T,P),k),'head':lambda:worn(v,head),'front':lambda:s.front(T,P)}
        s.fx(o,P)
        for x in ('back',)+tuple(P.get('order',s.order))+('front',): acts[x]()
        if g: v.outer(); ground(v,0,P.get('lift',0))
        return v
    # shared bookkeeping: a pose list per move
    def down(s,l=(9,9)):
        lie=D(spin=-90,near=(0,0,-60),far=(8,2,-60),na=(8,14),fa=(-6,0),face='pain',pr=False)
        return {'kdown':[D(a=-24,h=-14,near=(10,-14),far=(46,16),na=(-50,-90),fa=(70,110),face='pain',lift=4,pr=False),D(spin=-62,near=(40,6),far=(60,30),na=(-20,-50),fa=(70,100),face='pain',lift=6,pr=False),lie],'fall':[D(spin=-48,near=(24,-16),far=(50,0),na=(-30,-80),fa=(60,120),face='pain',lift=6,pr=False)],
          'getup':[lie,dict(lie,near=(30,-20,0)),D(a=34,h=-10,near=(-70,-94),far=(74,-10),na=(4,6),fa=(30,20),face='pain',pr=False),D(a=20,h=-8,near=(-56,-60),far=(70,-6),na=(10,40),fa=(30,60)),s.IDLE[0]],'dead':[D(spin=-50,near=(10,0),far=(36,10),na=(-60,-100),fa=(60,100),face='pain',lift=4,pr=False),lie]}
    TICKS={'idle':[9]*5,'run':[4,6,6,4,4,6,6,4],'walk':[2,4,6,10],'squat':[1,2],'jump':[3,4,9,3,4,3],'doublejump':[3,4,9,3,4,3],'air':[2]*4,'turn':[1],'punch':[5,2,2,2,10],'hit':[10],'reel':[10],'fall':[4],'kdown':[3,3,20],'getup':[20,8,10,6,6],'dead':[3,60],'win':[8]*4}
    def moves(s):
        M=dict(s.down()); M.update({'idle':s.IDLE,'run':s.RUN,'walk':s.DASH,'squat':s.SQUAT,'jump':s.JUMP,'doublejump':getattr(s,'DJUMP',s.JUMP),'air':s.AIR,'turn':s.TURN,'punch':s.PUNCH,'hit':s.HIT,'reel':s.REEL,'win':s.WIN}); M.update(getattr(s,'MORE',{})); return M
    def frames(s): return {k:([P(s) if callable(P) else s.figure(P) for P in L],s.TICKS[k][:len(L)]+[6]*(len(L)-len(s.TICKS[k]))) for k,L in s.moves().items()}
def half(L,n=4): return L+[dict(p,near=p['far'],far=p['near']) for p in L]
def sheet(path,names,cast,keys=('idle','run','walk','jump','doublejump','punch','hit','kdown','win'),W=96,H=112,per=22,z=1):
    import pngio; L=[]
    for n in names:
        S=cast[n]().frames(); row=[v for k in keys for v in S[k][0][:(5 if k=='punch' else 8 if k=='run' else 4)]]; pick=[S['idle'][0][0],S['idle'][0][2]]+S['run'][0][:4]+S['walk'][0][1:2]+S['jump'][0][1:3]+S['doublejump'][0][2:3]+S['punch'][0][:2]+S['hit'][0]+S['kdown'][0][2:]+S['getup'][0][2:3]+S['win'][0][:1]; L+=[cells(v,W,H,3) for v in pick]; v=S['idle'][0][0]; print(n,'height',1-min(y for _,y in v.p),'width',max(x for x,_ in v.p)-min(x for x,_ in v.p)+1,'drawings',sum(len(f) for f,_ in S.values()))
    pngio.montage(path,L,16,W*z,H*z,(150,150,160))
