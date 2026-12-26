from human import *
class Boe(Fighter):              # old and stooped in a suit a size too big; shuffles stiff-legged... until the dance move
    th=9.5; sh=9.5; lw=(5.0,4.7,4.6); hw=3.2; ul=9; fl=9; aw=(4.4,4.0,3.6); sn=(-8,-19); sf=(8,-18); neck=(4,-23); nr=3.4; stoop=9; hr=2.8
    top=('#8b8f98','#5d616b','#aeb2ba'); leg=('#7d818a','#555963',None); skin=('#eebfa4','#b57d64'); shoes=('#1d1a1c','#0c0b0c','#2f2b2e')
    def head(s,p,face):
        if face=='back': m=p.part(p.poly((-9,0),(-10,-12),(-8,-19),(-3,-22),(5,-22),(9,-18),(9,-6),(7,0)),'#e9e6de','#b9b5aa',(3,-1)); return
        p.part(p.ell(-8,-9,2.4,3.4),s.skin[0],s.skin[1],(1,0)); m=p.part(p.poly((-7,1),(-8.5,-8),(-8,-17),(-4,-20),(5,-20),(9,-16),(10,-9),(9,-2),(6,2),(-3,3)),s.skin[0],s.skin[1],(3,-1),'#ffdcc6',(-2,2)); h=p.part(p.poly((-9.5,-9),(-10,-16),(-6,-21),(1,-23),(7,-21),(9,-17),(4,-18.5),(-3,-18),(-6,-14),(-6.5,-9)),'#f2efe8','#c2beb3',(2,-1)); p.ink('#c2beb3',(-3,-20),(0,-21),(3,-20))
        p.stroke(s.skin[1],(-2,-15),(5,-16),1,on=m); p.ink('#a59f90',*[(i,-13) for i in (-4,-3,-2,-1,4,5,6)])
        if face=='pain': p.ink(K,(-3,-10),(-2,-9),(-1,-10),(4,-10),(5,-9),(6,-10)); p.part(p.poly((0,-3),(6,-3),(5,0),(1,0)),'#7a2f2c')
        else: p.ink('#4a3530',(-4,-11),(-3,-11),(-2,-11),(-1,-11),(3,-11),(4,-11),(5,-11),(6,-11)); p.ink('#ffffff',(-3,-10),(-1,-10),(4,-10),(6,-10)); p.ink('#1f4f8a',(-2,-10),(5,-10)); p.ink(s.skin[1],(-3,-9),(-2,-9),(-1,-9),(4,-9),(5,-9)); p.ink('#7a302c',*[(i,-2) for i in range(0,6)],(6,-3))
        p.ink(s.skin[1],(3,-8),(3,-7),(4,-6),(2,-6),(-3,-5),(-4,-4),(7,-4),(-5,-7))
    def torso(s,p,P):
        m=p.part(p.poly((-5,-24),(6,-24),(10,-20),(11.5,-8),(12.5,5),(-11.5,5),(-11,-8),(-9.5,-20)),*s.top[:2],(4,-1),s.top[2],(-3,2)); p.part(p.poly((-2,-24),(7,-24),(5,-14),(3,-8),(0,-14)),'#f4f4f6','#c3c6d2',(2,-1)); q=p.part(p.poly((1,-23),(5,-23),(5.8,-13),(3,-6),(.4,-13)),'#39c42e','#1f8a1c',(1,-1),'#7ef06a',(-1,1)); p.stroke(K,(-3,-24),(2,-5),1,on=m); p.stroke(K,(8,-24),(4,-5),1,on=m); p.stroke(s.top[1],(3,-4),(4,5),1,on=m); p.ink('#2a2d34',(2,-1),(2,2)); p.ink('#e03a3a',(-6,-15)); p.ink('#ffffff',(-5,-15))
    IDLE=[D(a=a,h=-6-a,hd=(b,0),near=(-4,2),far=(5,0),na=(-8+a*3,8),fa=(12+a*3,18)) for a,b in ((0,0),(1,.5),(2,1),(1,.5),(0,0))]
    RUN=half([D(h=-8,near=(14,10),far=(-10,-14),na=(-6,10),fa=(14,26)),D(h=-6,a=2,near=(6,4),far=(-4,-20),na=(-2,14),fa=(10,22)),D(h=-8,near=(-2,0),far=(8,-18),na=(4,20),fa=(4,16)),D(h=-10,a=-1,near=(-8,-8),far=(14,2),na=(10,26),fa=(-2,10))])
    DASH=[D(a=-14,h=4,near=(-20,-40,30),far=(24,10,0),na=(60,130),fa=(-60,-20)),D(a=-24,h=12,near=(10,-30,0),far=(50,40,-10),na=(-90,-160),fa=(90,150)),D(a=-26,h=14,near=(14,-26,0),far=(54,44,-10),na=(-94,-166),fa=(94,156)),D(a=-8,h=2,near=(-6,-10),far=(22,6),na=(-40,20),fa=(40,90))]
    SQUAT=[D(a=6,near=(-20,16),far=(28,-20),na=(0,20),fa=(20,30)),D(a=12,h=-16,near=(-34,26),far=(44,-32),na=(4,30),fa=(26,40))]
    JUMP=[D(near=(-8,-10,20),far=(16,-14,10),na=(-30,10),fa=(40,80),lift=2),D(a=-6,near=(-10,-30,24),far=(36,-20,10),na=(-70,-60),fa=(80,110),lift=8),D(a=-10,near=(-6,-30,20),far=(44,-20,8),na=(-90,-100),fa=(90,130),lift=12),D(a=-10,near=(-6,-26,20),far=(42,-18,8),na=(-94,-110),fa=(94,136),lift=12),D(near=(-8,-14,14),far=(26,-12,6),na=(-60,-30),fa=(60,90),lift=7),D(near=(-8,0),far=(14,-4),na=(-20,20),fa=(30,50),lift=2)]
    DJUMP=[D(spin=0,a=-10+i*4,fxx=1,near=(-60 if i%2 else -10,-90 if i%2 else 0,30),far=(80 if not i%2 else 20,20,0),na=(-100-i*8,-170),fa=(110+i*6,176),lift=6+(3-abs(i-3))*2,h=(-1)**i*8) for i in range(6)]
    AIR=[D(near=(-8,-20,20),far=(28,-20,8),na=(-60,-40),fa=(70,100),lift=1),D(near=(-8,-18,18),far=(28,-18,8),na=(-70,-60),fa=(76,110),lift=1),D(near=(-10,-8,12),far=(24,-10,6),na=(-90,-110),fa=(90,130),lift=1),D(near=(-12,0,8),far=(20,-4,4),na=(-100,-140),fa=(100,150),lift=1)]
    TURN=[D(h=-14,near=(-6,0),far=(8,-4),na=(10,30),fa=(0,20))]
    PUNCH=[D(a=-14,h=2,near=(-10,0),far=(14,0),fa=(-40,60),na=(-20,20)),D(a=12,h=-16,near=(-26,-16),far=(32,0),fa=(80,90),al=(12,13),na=(-30,0),gun=1),D(a=10,h=-14,near=(-24,-14),far=(30,0),fa=(78,90),al=(11,11),na=(-30,0),gun=1),D(a=6,h=-10,near=(-18,-8),far=(24,0),fa=(68,100),na=(-20,10),gun=1),D(near=(-8,0),far=(10,0),fa=(40,70),na=(-10,10))]
    def held(s,o,w,tip,d,P,after):
        if w=='f' and after and P.get('gun'): q=o.at(*tip,90-d[1]); q.part(q.poly((0,-1.4),(7,-1.4),(7,.8),(0,.8)),*s.skin,(0,-1)); q.part(q.poly((-1,-6),(1.4,-6),(1.4,-1),(-1,-1)),*s.skin,(1,0))
    HIT=[D(a=-34,h=-10,near=(-16,4,0),far=(36,26,-20),na=(-70,-100),fa=(80,110),face='pain',lift=2)]; REEL=[D(a=-28,h=-16,near=(-16,-4),far=(18,-4),na=(-30,20),fa=(40,120),face='pain')]
    WIN=[D(a=-20,h=10,hx=-2,near=(-30,20,0),far=(40,10),na=(110,176),fa=(-60,-110)),D(a=6,h=-10,hx=3,near=(-40,-10),far=(30,-20),na=(-60,-110),fa=(110,176)),D(a=-20,h=10,hx=-2,near=(-30,20,0),far=(40,10),na=(110,176),fa=(-60,-110)),D(a=6,h=-10,hx=3,near=(-40,-10),far=(30,-20),na=(60,150),fa=(60,150))]
class Jokez(Fighter):            # a stick insect in a tailcoat: legs half his height, wasp waist, long chin; he prances
    th=16; sh=16; lw=(3.6,3.0,2.5); hw=2.6; ul=11.5; fl=11.5; aw=(3.4,2.9,2.4); sn=(-8,-21); sf=(8,-21); neck=(2,-26); nr=2.2; hr=2.9
    top=('#a07ab0','#6a4a80','#c8a4d6'); leg=('#7b5790','#4d3360','#9c78b0'); skin=('#f3f1ea','#b9b8b4'); shoes=('#1c1a1e','#0b0a0c','#f3f1ea')
    def shoe(s,p): p.part(p.poly((-3,-1.5),(2,-1.5),(7,1.5),(13,1.6),(13,3),(4,4),(-3.5,4),(-3.5,1)),*s.shoes[:2],(2,-1)); p.ink('#f3f1ea',(-1,0),(0,0),(1,1))
    def head(s,p,face):
        w,sd='#f3f1ea','#b9b8b4'; h,hd,hh='#1f6b3a','#0f3d20','#3f9c58'
        if face=='back': p.part(p.poly((-8,-2),(-10,-14),(-12,-20),(-6,-19),(-5,-26),(0,-21),(4,-28),(6,-21),(11,-22),(9,-14),(7,-3)),h,hd,(3,-1),hh,(-2,2)); return
        m=p.part(p.poly((-6,-1),(-7,-14),(-4,-18),(6,-18),(8,-13),(8,-7),(11,-1),(12,4),(8,5),(1,2)),w,sd,(2,-1)); p.part(p.poly((-9,-6),(-11,-14),(-13,-20),(-7,-19),(-6,-26),(-1,-21),(3,-29),(5,-21),(11,-25),(9,-17),(3,-19),(1,-14),(-2,-18),(-5,-14),(-6,-6)),h,hd,(2,-1),hh,(-2,2))
        if face=='pain': p.ink(K,(-3,-12),(-2,-11),(-1,-12),(4,-12),(5,-11),(6,-12)); p.part(p.poly((0,-4),(8,-5),(9,-1),(2,0)),'#5a1420'); p.ink('#d02238',*[(i,-5) for i in range(0,9)])
        else:
            p.stroke(hd,(-4,-15),(0,-13),1); p.stroke(hd,(3,-13),(7,-15),1); p.ink('#e8d84a',(-2,-11),(-1,-11),(4,-11),(5,-11)); p.ink(K,(-1,-11),(5,-11),(-3,-11),(6,-11)); q=p.part(p.poly((-3,-7),(2,-4),(8,-5),(10,-8),(9,-2),(4,0),(0,-2)),'#d02238',line=False); p.stroke('#ffffff',(-1,-4),(4,-2),1.4,on=q); p.stroke('#ffffff',(4,-2),(9,-5),1.4,on=q)
        p.part(p.poly((6,-12),(11,-8),(7,-7)),w,sd,(1,-1))
    def back(s,p,P):
        w=P.get('tail',0); p.part(p.poly((-6,-4),(1,-4),(-3-w*.5,20-abs(w)*.4),(-9-w,22-abs(w)*.5)),*s.top[:2],(2,-1)); p.part(p.poly((-1,-4),(6,-4),(3-w*.7,20-abs(w)*.4),(-2-w,21-abs(w)*.5)),s.top[1],'#4a3060',(2,-1))
    def torso(s,p,P):
        m=p.part(p.poly((-4,-26),(6,-26),(10.5,-22),(7,-9),(6.5,2),(-6.5,2),(-6,-9),(-10.5,-22)),*s.top[:2],(3,-1),s.top[2],(-2,2)); p.part(p.poly((-2,-26),(6,-26),(3,-12)),'#e9872e','#b85e14',(1,-1)); p.part(p.poly((-3,-28),(2,-26),(7,-28),(6.5,-23),(2,-25),(-2.5,-23)),'#2c8a4a','#145a2a',(1,-1)); p.stroke(K,(-3,-25),(2,-8),1,on=m); p.stroke(K,(7,-25),(3,-8),1,on=m); p.ink('#f6d84a',(2,-5),(2,-1)); p.ink('#ffffff',(-6,-18),(-5,-19)); p.ink('#39c46a',(-7,-19),(-5,-17))
    IDLE=[D(a=a,h=-a*.7,hy=abs(a)*.12,near=(-10,2),far=(30,-20,0),na=(20+b,120-b),fa=(40-b,130+b),tail=a*.4) for a,b in ((16,0),(20,10),(25,22),(20,10),(16,0))]
    RUN=half([D(a=-10,h=8,near=(-8,-4),far=(88,-10),na=(70,130),fa=(-60,-20),tail=8,lift=0),D(a=-8,h=6,near=(-22,-20,24),far=(70,20),na=(50,110),fa=(-40,0),tail=11,lift=6),D(a=-8,h=6,near=(-30,-46,40),far=(48,26,-8),na=(10,60),fa=(0,40),tail=12,lift=8),D(a=-10,h=8,near=(-34,-70,40),far=(20,8),na=(-40,0),fa=(50,110),tail=7)])
    DASH=[D(a=30,h=-20,near=(-20,-10),far=(40,10),na=(-90,-60),fa=(60,100),tail=4),D(a=66,h=-50,near=(-70,-80,60),far=(12,8),na=(-110,-120),fa=(96,96),tail=0),D(a=68,h=-52,near=(-74,-84,60),far=(14,10),na=(-114,-124),fa=(98,98),tail=0),D(a=26,h=-16,near=(-20,-10),far=(36,6),na=(-60,-20),fa=(50,100),tail=5)]
    SQUAT=[D(a=14,h=-8,near=(-50,40),far=(60,-46),na=(-60,20),fa=(70,20),tail=2),D(a=20,h=-12,near=(-72,58),far=(82,-66),na=(-80,20),fa=(90,20),tail=4)]
    JUMP=[D(a=4,near=(-10,-10,40),far=(40,-60,30),na=(-60,-90),fa=(80,130),tail=-4,lift=2),D(near=(-50,-100,30),far=(80,10,0),na=(-100,-150),fa=(110,160),tail=6,lift=9),D(near=(-88,-94,60),far=(90,86,-40),na=(-120,-160),fa=(120,164),tail=10,lift=14),D(near=(-84,-90,60),far=(86,82,-40),na=(-124,-166),fa=(124,170),tail=12,lift=14),D(near=(-40,-60,30),far=(60,10,0),na=(-90,-120),fa=(90,130),tail=9,lift=9),D(near=(-16,0),far=(36,-20),na=(-50,-20),fa=(60,100),tail=4,lift=2)]
    DJUMP=[D(spin=i*60,near=(60,-60,0),far=(80,-40,0),na=(50,140),fa=(60,150),tail=6,lift=8+(3-abs(i-3))*2) for i in range(6)]
    AIR=[D(near=(-20,-70,40),far=(60,-30,20),na=(-90,-130),fa=(100,150),tail=8,lift=1),D(near=(-20,-60,36),far=(56,-24,16),na=(-94,-140),fa=(104,156),tail=10,lift=1),D(near=(-16,-30,24),far=(44,-16,10),na=(-80,-110),fa=(90,130),tail=12,lift=1),D(near=(-16,-10,16),far=(36,-10,8),na=(-100,-150),fa=(110,164),tail=14,lift=1)]
    TURN=[D(a=8,h=-10,near=(-10,0),far=(20,-20),na=(30,110),fa=(20,120),tail=-8)]
    PUNCH=[D(a=-16,h=10,near=(-14,-4),far=(34,-10),na=(-60,40),fa=(30,130),tail=2),D(a=10,h=-6,near=(-24,-10),far=(98,94,-60),na=(-80,-40),fa=(60,130),tail=8),D(a=6,h=-4,near=(-20,-8),far=(94,92,-60),na=(-76,-36),fa=(60,130),tail=8),D(a=2,near=(-16,-6),far=(84,60,-30),na=(-60,-10),fa=(50,130),tail=6),D(a=10,near=(-10,0),far=(40,-20),na=(0,90),fa=(40,130),tail=3)]
    HIT=[D(a=-34,h=-20,near=(-20,10,0),far=(60,40,-24),na=(-100,-130),fa=(100,150),face='pain',tail=-6,lift=2)]; REEL=[D(a=-28,h=-26,near=(-20,-6),far=(28,-8),na=(-40,40),fa=(70,150),face='pain',tail=-4)]
    WIN=[D(a=t,h=t*.6,near=(-12,0),far=(20,-10),na=(-100-t,-150),fa=(110+t,160),tail=t*.3) for t in (-20,-26,-20,-14)]
class Dracula(Fighter):          # a bell of black cape with a head stuck out front and a phone at its ear; no legs in sight, he glides
    neck=(5,-31); nr=4; hr=3.4; skin=('#e8b09c','#a96f60'); top=('#17141c','#08070a','#33303c'); aw=(4.2,3.8,3.2); order=()
    def head(s,p,face):
        if face=='back': p.part(p.poly((-9,0),(-10,-14),(-5,-21),(4,-21),(9,-15),(8,-3)),'#1b171c','#0a080a',(3,-1)); return
        m=p.part(p.poly((-8,1),(-9,-9),(-7,-17),(-1,-20),(6,-19),(9,-14),(10,-8),(13,-5),(10,-3),(10,1),(6,4),(-3,4)),s.skin[0],s.skin[1],(3,-1),'#ffd2c0',(-2,2)); p.part(p.poly((-10,-2),(-11,-13),(-7,-20),(0,-22),(7,-20),(4,-13),(0,-18),(-4,-15),(-6,-8),(-7,-2)),'#1b171c','#0a080a',(2,-1),'#453c46',(-2,2))
        for x in (-1.5,6): g=p.part(p.ell(x,-9.5,3.7,3.1),'#121014',None,hi='#5a5560',hs=(-1,2)); p.ink('#d8d4e0',(x-1,-11),(x-2,-11))
        p.stroke('#8a8690',(-9,-10),(-5,-10),1)
        if face=='pain': p.ink('#7a2f2c',*[(i,0) for i in range(3,9)])
        else: p.part(p.ell(7,-.5,2,1.7),'#7a2f34',line=False)
    def figure(s,P,v=None,at=(0,0),k=1.0,fx=1,g=True):
        v=v or Cv(1,1); o=Pen(v).at(*at,0,k,fx); sp=P.get('spin',0)
        if sp: o=o.at(0,-18,sp).at(0,18)
        w,b,lean,flr=P.get('w',0),P.get('b',0),P.get('a',0),P.get('open',0); T=o.at(0,0,lean); hem=[(-19-w*1.3-flr,17),(-12-w,14.5+b),(-6-w*.8,18),(0-w*.6,15-b),(7-w*.5,18),(13-w*.4,15+b),(17+flr*.6-w*.3,17.5)]
        m=T.part(T.poly((-7,-30),(8,-30),(13+flr*.4,-22),(13+flr*.8,-6),*hem[::-1],(-15-w*.5-flr,-6),(-13-flr*.4,-22)),*s.top[:2],(5,-1),s.top[2],(-3,2))
        for x0,x1 in ((-8,-10),(-2,-3),(9,12)): T.stroke('#050406',(x0,-16),(x1-w*.7,13),1.2,on=m)
        T.part(T.poly((6,-28),(12+flr*.4,-21),(12+flr*.8,-4),(15+flr*.6-w*.3,15),(8-w*.4,15),(5,-6)),'#8e1a2c','#5a0e1a',(-2,-1),line=False)
        T.part(T.poly((2,-30),(9,-30),(8,-22),(9,-14),(4,-14),(3,-22)),'#f2ecec','#c2b4b8',(2,-1)); T.ink('#c2b4b8',(5,-26),(6,-23),(5,-20),(7,-17))
        T.part(T.poly((-10,-34),(-3,-30),(-2,-26),(-12,-24)),'#0e0b10','#050406',(2,0),'#8e1a2c',(2,2)); q=T.P(s.neck); H=T.at(s.neck[0]+P.get('hd',(0,0))[0],s.neck[1]+P.get('hd',(0,0))[1],P.get('h',0)-lean*.6); T.part(T.cap((s.neck[0],s.neck[1]+1),(s.neck[0],s.neck[1]-2),4),s.skin[1]); s.head(H,P.get('face','face'))
        if P.get('phone',1): h=H.at(-7,-2); h.part(h.poly((-2,-9),(1.5,-9),(1.5,3),(-2,3)),'#15151a','#050506',(1,0),'#5a5560',(-1,1)); h.part(h.limb(((-8,13),(-7,4),(-2,-1)),(4.2,4,3.4)),*s.top[:2],(2,-1),s.top[2],(-2,1)); h.part(h.ell(-1,-3,3.6,3.8),'#1d1a22','#0a090c',(1,-1)); h.ink(s.skin[0],(1,-6),(2,-5),(2,-4),(2,-3),(1,-2))
        if P.get('fa'): d=P['fa']; a0=T.P((9,-22)); l=P.get('al',(8,8)); e=seg((9,-22),d[0],l[0]); f=seg(e,d[1],l[1]); T.part(T.limb(((9,-22),e,f),(4,3.6,3.2)),*s.top[:2],(2,-1),s.top[2],(-2,1)); t=seg(f,d[1],3); T.part(T.ell(*t,3.2),'#1d1a22','#0a090c',(1,-1)); u=seg(t,d[1],3); T.part(T.ell(*u,1.8),*s.skin,(1,-1))
        if g: v.outer(); ground(v,0,P.get('lift',2))
        return v
    @staticmethod
    def bat(i,lift=16,k=1.0):
        def f(s):
            v=Cv(1,1); o=Pen(v).at(0,0,0,k); u=(-12,-4,8,2,-8,0)[i%6]; W_=lambda d:[(2*d,-3),(10*d,-6+u*.9),(20*d,-4+u*1.5),(26*d,2+u*1.6),(19*d,2+u),(16*d,6+u*.8),(11*d,3+u*.5),(7*d,7+u*.3),(3*d,4)]
            for d in (-1,1): o.part(o.poly(*W_(d)),'#17141c','#8e1a2c',(0,-3)); o.stroke('#33303c',(2*d,-2),(20*d,-3+u*1.5),1)
            o.part(o.ell(0,1,5,6.5),*s.top[:2],(2,-1)); o.part(o.poly((-4,-3),(-5,-11),(-1,-6),(1,-6),(5,-11),(4,-3)),*s.top[:2],(1,-1)); 
            for x in (-2.2,2.2): o.part(o.ell(x,-3,1.9,1.5),'#4a4552',line=False); o.ink('#d8d4e0',(x-1,-4))
            o.ink('#ffffff',(-2,2),(1,2)); v.outer(); return ground(v,0,lift)
        return f
    IDLE=[D(w=w,b=b,h=h,hd=(0,e)) for w,b,h,e in ((0,0,0,0),(1,1,-3,.4),(2,2,-6,.8),(1,1,-4,.4),(0,0,0,0))]
    RUN=[D(a=10,h=-2,w=9+3*math.sin(i*.8),b=2*math.cos(i*1.6),lift=3+(0,1,1,0)[i%4]) for i in range(8)]
    SQUAT=[D(w=-1,b=1,open=3,lift=0),D(w=-2,b=2,open=6,hd=(0,3),lift=0)]
    JUMP=[D(w=0,open=2,lift=3),D(w=-2,b=2,open=8,lift=9,fa=(100,120)),D(w=-3,b=3,open=14,lift=13,fa=(110,130)),D(w=-3,b=-3,open=15,lift=13,fa=(112,134)),D(w=-1,b=1,open=9,lift=8),D(w=0,open=3,lift=3)]
    AIR=[D(open=8,b=2,lift=3),D(open=10,b=-2,lift=3),D(open=14,b=2,lift=3),D(open=16,b=-2,lift=3)]
    TURN=[D(w=-7,b=2,h=-8)]; PUNCH=[D(a=-8,w=-3,h=4),D(a=10,w=8,h=-4,fa=(84,90),al=(12,13)),D(a=9,w=7,h=-4,fa=(82,90),al=(11,11)),D(a=6,w=4,fa=(70,92)),D(a=0,w=1,h=0)]
    HIT=[D(a=-8,w=-6,h=4,b=2)]; REEL=[D(a=-14,w=-5,h=-10,face='pain',phone=0)]       # "This ain't nothing to me man": he barely reacts
    WIN=[D(w=w,h=h,fa=(60+a,150+a)) for w,h,a in ((0,-4,0),(1,-8,6),(2,-4,0),(1,0,-6))]
    def moves(s):
        lie=D(spin=-90,lift=0,face='pain',phone=0); M={'idle':s.IDLE,'run':s.RUN,'walk':[D(a=6,w=6,open=2),s.bat(1,18),s.bat(3,18),D(a=4,w=5,open=2)],'squat':s.SQUAT,'jump':s.JUMP,'doublejump':[s.bat(i,20) for i in range(6)],'air':s.AIR,'turn':s.TURN,'punch':s.PUNCH,'hit':s.HIT,'reel':s.REEL,'win':s.WIN,'fall':[D(spin=-50,open=8,lift=6,face='pain',phone=0)],'kdown':[D(a=-20,open=6,lift=5,face='pain',phone=0),D(spin=-60,open=8,lift=6,face='pain',phone=0),lie],'getup':[lie,dict(lie,phone=1,face='face'),dict(lie,phone=1,face='face',lift=6),D(spin=-40,phone=1,lift=3),s.IDLE[0]],'dead':[D(spin=-50,lift=4,face='pain',phone=0),lie]}; return M
class Claude(Fighter):           # a machine king: spiked pauldrons wider than he is tall in the chest, wire waist, fists at his knees; he hovers on jets
    th=11; sh=12; lw=(6.2,5.2,5.6); hw=6; ul=13; fl=13; aw=(4.8,3.9,5.0); sn=(-17,-23); sf=(16,-23); neck=(1,-28); nr=4.4; hr=4; skin=('#7d818c','#3f424c'); order=('fa','legs','body','head','na')
    top=('#5a4038','#2c1d1a','#8a5a48'); leg=('#5a4038','#2c1d1a','#8a5a48'); ST=('#b4b8c2','#6a6e7a','#e6e9f0'); shoes=('#b4b8c2','#6a6e7a','#4a4d58')
    def fx(s,o,P):
        j=P.get('jet',0)
        s.jet=j
    def shoe(s,p):
        if s.jet:
            for col,r in (('#e2541c',1.2),('#ff9a2e',.85),('#fff0b0',.45)): p.part(p.poly((-4.5*r,4),(5.5*r,4),(.5,4+s.jet*r)),col,line=False)
        p.part(p.poly((-5.5,-4),(4,-4),(10,1),(11,5),(-6,5),(-6.5,1)),*s.ST[:2],(3,-1),s.ST[2],(-2,2)); p.ink('#ff7a1e',(3,0),(4,0),(5,1))
    def legart(s,p,m,h,k,a): q=p.part(p.cap((k[0]*.75+a[0]*.25,k[1]*.75+a[1]*.25),a,5.8,5.6),*s.ST[:2],(3,-1),s.ST[2],(-2,2)); p.part(p.ell(*k,4),*s.ST[:2],(2,-1),s.ST[2],(-1,1)); p.ink('#ff7a1e',(k[0]-1,k[1]),(k[0],k[1]))
    def hand(s,p,w,fo): q=p.at(*w,-fo); [q.part(q.poly((x-1,0),(x+1.2,0),(x*1.5+.4,7),(x*1.5-.4,7)),*s.ST[:2],(1,-1)) for x in (-3,0,3)]; q.part(q.ell(0,0,4.2,3.4),*s.ST[:2],(1,-1)); q.ink('#ff7a1e',(-1,0),(0,0))
    def back(s,p,P): p.part(p.ell(-4,-16,17,15),'#4a4d58','#23252c',(4,-2),'#7d818c',(-3,3)); [p.stroke('#ff7a1e',(-19+i*2,-22+i*7),(-12+i,-21+i*6),1) for i in range(3)]      # the back shell
    def torso(s,p,P):
        g=P.get('gl',0); hot='#ff9a2e' if g>1 else '#ff7a1e'; m=p.part(p.poly((-12,-29),(13,-29),(16,-22),(9,-11),(6,-5),(8,2),(-8,2),(-6,-5),(-9,-11),(-16,-22)),*s.top[:2],(4,-1),s.top[2],(-3,2))
        for y,x in ((-10,7),(-7,5.4),(-4,5.4)): p.stroke(hot,(-x+1,y),(x-1,y),1,on=m)
        p.part(p.poly((-12,-29),(0,-28),(-1,-16),(-6,-13),(-13,-20)),*s.ST[:2],(3,-1),s.ST[2],(-2,2)); p.part(p.poly((2,-28),(13,-29),(14,-20),(8,-13),(3,-16)),*s.ST[:2],(3,-1),s.ST[2],(-2,2)); p.part(p.ell(1,-19,2.4+g*.4,3+g*.4),hot,'#c04a10',(1,-1),'#ffe0a0',(-1,1)); p.part(p.poly((-8,0),(8,0),(5,5),(0,7),(-5,5)),*s.ST[:2],(2,-1))
    def front(s,p,P):
        for d,x in ((1,16.5),(-1,-17)):
            for i,(a,b) in enumerate(((-5,-35),(0,-36.5),(5,-34.5))): p.part(p.poly((x+a-1.8,-30),(x+a+1.8,-30),(x+a+d*1.6,b-1.5)),'#d8c08a','#8e7440',(1,-1))
            p.part(p.poly((x-8,-26),(x-6,-31),(x,-33),(x+6,-31),(x+8.5,-25),(x+7,-19),(x,-17.5),(x-7,-19)),*s.ST[:2],(4,-2),s.ST[2],(-3,3)); p.stroke(s.ST[1],(x-6,-23),(x+6,-23),1)
    def head(s,p,face):
        p.part(p.poly((-6.5,1),(-8,-6),(-7.5,-14),(-3,-19),(4,-19),(8.5,-14),(9,-6),(7,0),(3,3),(-3,3)),*s.ST[:2],(3,-1),s.ST[2],(-2,2)); p.stroke(s.ST[1],(1,-19),(1,-11),1); p.stroke(s.ST[1],(-6,-12),(8,-12),1)
        if face=='back': return
        p.part(p.poly((-5,-11),(8,-11),(7.5,-2),(3,1.5),(-3,1)),'#2c1d1a','#170e0c',(2,-1),line=False); hot='#ff7a1e' if face!='pain' else '#a04010'
        for x in (-2.5,5): p.ink(hot,(x-2,-9),(x,-9),(x+2,-9),(x-1,-8),(x,-8),(x+1,-8),(x,-10),(x-1,-10),(x+1,-10),(x,-7),(x-2,-7),(x+2,-7),(x-2,-11),(x+2,-11)); p.ink('#ffe0a0',(x,-8),(x,-9))
        p.ink(hot,(-2,-4),(-1,-3),(0,-2),(1,-3),(2,-2),(3,-2),(4,-3),(5,-2),(6,-4)); p.ink('#ffe0a0',(1,-2),(3,-3))
    IDLE=[D(hy=b*.4,gl=b,h=-2,near=(-14,4),far=(18,-2),na=(-20,14),fa=(24,34)) for b in (0,1,2,1,0)]
    RUN=[D(a=46+2*math.sin(i*.8),h=-38,near=(-70,-84,70),far=(-56,-78,64),na=(-60-2*(i%4),-74),fa=(70,96+4*(i%2)),jet=(9,14,11,16)[i%4],gl=i%3,lift=9+(0,1,2,1)[i%4]) for i in range(8)]
    DASH=[D(a=20,h=-14,near=(-30,-20),far=(30,0),na=(-40,-10),fa=(40,60),gl=1),D(a=70,h=-60,near=(-86,-92,80),far=(-76,-88,80),na=(100,96),fa=(96,92),jet=22,gl=2,lift=14),D(a=72,h=-62,near=(-86,-92,80),far=(-76,-88,80),na=(104,98),fa=(98,94),jet=26,gl=2,lift=14),D(a=20,h=-12,near=(-24,-6),far=(30,4),na=(-20,10),fa=(40,60),gl=1)]
    SQUAT=[D(near=(-50,16),far=(54,-14),na=(-30,10),fa=(40,20),gl=1),D(a=8,h=-6,near=(-66,24),far=(70,-22),na=(-36,20),fa=(46,10),gl=2)]
    JUMP=[D(near=(-10,-6,10),far=(14,-6,10),na=(-30,-10),fa=(40,20),jet=8,lift=4),D(near=(-8,-10,20),far=(12,-14,20),na=(-40,-20),fa=(50,30),jet=18,gl=1,lift=11),D(near=(-10,-16,24),far=(16,-20,24),na=(-50,-30),fa=(60,40),jet=22,gl=2,lift=16),D(near=(-10,-16,24),far=(16,-20,24),na=(-54,-34),fa=(64,44),jet=19,gl=2,lift=16),D(near=(-10,-10,16),far=(16,-12,14),na=(-40,-14),fa=(50,30),jet=12,gl=1,lift=11),D(near=(-14,0),far=(18,-4),na=(-24,10),fa=(30,30),jet=5,lift=4)]
    AIR=[D(near=(-10,-14,24),far=(16,-18,20),na=(-50,-30),fa=(60,40),jet=12,lift=3),D(near=(-10,-14,24),far=(16,-18,20),na=(-54,-34),fa=(64,44),jet=9,lift=3),D(near=(-12,-6,14),far=(18,-8,10),na=(-60,-50),fa=(70,60),jet=6,lift=2),D(near=(-14,0,10),far=(20,-4,6),na=(-70,-70),fa=(80,80),jet=4,lift=2)]
    TURN=[D(a=4,h=-14,near=(-14,0),far=(20,-8),na=(10,40),fa=(10,30))]
    PUNCH=[D(a=-16,h=8,near=(-26,0),far=(34,0),na=(-96,-40),fa=(40,70),gl=1),D(a=24,h=-16,near=(-50,-24),far=(50,0),na=(82,92),al=(16,17),fa=(-40,0),gl=2),D(a=22,h=-14,near=(-48,-22),far=(48,0),na=(80,90),al=(14,15),fa=(-40,0),gl=2),D(a=16,h=-10,near=(-40,-14),far=(42,0),na=(66,90),fa=(-30,10),gl=1),D(a=4,near=(-20,2),far=(26,-2),na=(0,40),fa=(20,40))]
    HIT=[D(a=-18,h=-14,near=(-24,8,0),far=(44,34,-20),na=(-80,-100),fa=(80,100),face='pain',lift=2)]; REEL=[D(a=-12,h=-20,near=(-24,-4),far=(28,-4),na=(-40,0),fa=(50,110),face='pain')]
    WIN=[D(h=4,gl=g,near=(-14,2),far=(18,-2),na=(-110,-150),fa=(110,150),jet=0) for g in (0,1,2,1)]
class Plankton:                  # a bean with one eye, 30-odd pixels tall; legs are a blur, antennae lag behind everything
    G,GD,GL='#5fae9f','#357568','#93d8c8'; TICKS=Fighter.TICKS
    def figure(s,P,v=None,at=(0,0),k=1.0,fx=1,g=True):
        v=v or Cv(1,1); fresh(v); o=Pen(v).at(*at,0,k,fx); a=P.get('a',0); sq=P.get('sq',1.0); T=o.at(0,P.get('hy',0),a+P.get('spin',0),1,1/math.sqrt(sq),sq); sp=P.get('spin',0)
        if P.get('scurry') is not None:
            i=P['scurry']
            for j in range(4): an=(i*70+j*90); r=math.radians(an); e=(math.cos(r)*6,8+math.sin(r)*3); o.part(o.limb(((0,1),(e[0]*.6,4),e),(1.2,1.1,1.1)),s.G if j%2 else s.GD); o.part(o.ell(e[0]+1,e[1]+.4,2.2,1.4),s.G,s.GD,(1,-1))
        else:
            for x,d in ((3,P.get('far',(8,0))),(-3,P.get('near',(-8,0)))): h=T.P((x,-1)); h=o.L(*h); e=seg(h,d[0],4.6); f=seg(e,d[1],4.6); o.part(o.limb((h,e,f),(1.5,1.1,1.0)),s.G,s.GD,(1,-1)); q=o.at(f[0],f[1],0 if not P.get('lift') else 20); q.part(q.poly((-1.6,-1.4),(1,-1.6),(4.6,.4),(5,1.8),(-1.8,1.8)),s.G,s.GD,(1,-1))
        def arm(x,d,l=(7.4,7.4)): h=o.L(*T.P((x,-10))); e=seg(h,d[0],l[0]); f=seg(e,d[1],l[1]); o.arm(o.limb((h,e,f),(2.2,1.0,.8)),h,s.G,s.GD,(1,-1),r=4,gus=2); o.part(o.ell(*f,2.5),s.G,s.GD,(1,-1),s.GL,(-1,1)); return f
        if P.get('fa') and not P.get('chair'): arm(6,P['fa'])
        lag=P.get('ant',0)
        for x,b,ln in ((-3,-40,15),(2.4,4,21)): b+=lag; p0=(x,-26); r1,r2=math.radians(b),math.radians(b*1.25+lag*.8); p1=(x+math.sin(r1)*ln*.5,-26-math.cos(r1)*ln*.5); p2=(p1[0]+math.sin(r2)*ln*.5,p1[1]-math.cos(r2)*ln*.5); T.stroke(K,p0,p1,2.4); T.stroke(K,p1,p2,2.2); T.stroke('#1f6b4a',p0,p1,1); T.stroke('#1f6b4a',p1,p2,1); [T.stroke(K,(q0[0]+(q1[0]-q0[0])*t-math.cos(r)*1.8,q0[1]+(q1[1]-q0[1])*t-math.sin(r)*1.8),(q0[0]+(q1[0]-q0[0])*t+math.cos(r)*1.8,q0[1]+(q1[1]-q0[1])*t+math.sin(r)*1.8),1) for q0,q1,r,t in ((p0,p1,r1,.5),(p0,p1,r1,1),(p1,p2,r2,.6))]
        torso_on(v,lambda:T.part(T.poly((-3.4,.6),(-5.6,-4),(-7,-12),(-7,-20),(-5,-26),(-.6,-28.8),(4.4,-27.6),(7.4,-23),(7.8,-15),(6.2,-7),(4.4,-1),(0,1.8)),s.G,s.GD,(3,-1),s.GL,(-2,2)),k); f=P.get('face','face')
        E=T.part(T.ell(1.6,-19.6,5.6,5.6),'#f6ec8a','#c9b84a',(1.5,-1),'#fffbd0',(-1,1)); px=P.get('look',0)
        if f=='pain': T.ink(K,(-1,-22),(0,-21),(1,-20),(2,-21),(3,-22),(0,-19),(2,-19),(-1,-18),(3,-18))
        else: T.part(T.ell(2.8+px,-19.4,2.4,2.7),'#d8362a','#8e1a14',(1,-1),line=False); T.ink(K,(2+px,-20),(2+px,-19),(3+px,-20),(3+px,-19))
        T.stroke(K,(-6,-22.6 if f!='yell' else -26.4),(.6,-25 if f!='yell' else -24),2.2); T.stroke(K,(.6,-25 if f!='yell' else -24),(8,-26.4 if f!='yell' else -23),1.8)
        if f in('yell','pain'): q=T.part(T.poly((-5,-12.6),(7,-13.4),(6.2,-7),(3.4,-3.4),(-.6,-3.2),(-3.8,-6.6)),'#5a1a22','#360c12',(1,-1)); T.ink('#ffffff',*[(i,-12) for i in range(-4,7)],*[(i,-11) for i in (-3,-1,1,3,5)]); T.part(T.ell(1.4,-5.2,2.8,1.5),'#e07a7a',line=False)
        else: T.part(T.poly((-4,-10.4),(1,-9.4),(6.8,-12.4),(5.6,-8),(1.6,-6),(-2.4,-7.4)),'#ffffff','#cfd6d4',(1,-1)); T.stroke(K,(-3.4,-8.6),(6,-9.8),1); T.ink(K,(-1,-8),(1,-8),(3,-9),(5,-10))
        if P.get('chair'): 
            x,y,an=P['chair']; q=o.at(x,y,an)
            for c0,c1 in (((-5,-14),(-5,10)),((5,-14),(5,10))): q.part(q.cap(c0,c1,1),'#a9b0ba','#6c7480',(1,0))
            q.part(q.poly((-6,-15),(6,-15),(6,-7),(-6,-7)),'#c9d0da','#838b98',(2,-1),'#eef2f8',(-1,1)); q.part(q.poly((-6,-1),(6,-1),(7,3),(-7,3)),'#c9d0da','#838b98',(2,-1)); hnd=(x,y+6)
            for sx in (-6,6): h=o.L(*T.P((sx,-9))); z=o.L(*q.P((sx*.7,6))); o.part(o.limb((h,z),(1.4,1.2)),s.G,s.GD,(1,-1)); o.part(o.ell(*z,2.3),s.G,s.GD,(1,-1))
        if P.get('na') and not P.get('chair'): arm(-6,P['na'])
        if g: v.outer(); ground(v,0,P.get('lift',0))
        return v
    def moves(s):
        lie=D(spin=-90,near=(80,90),far=(100,90),face='pain',ant=0)
        return {'idle':[D(sq=q,ant=t*.6,na=(-66-z*.3,40+z*.5),fa=(66+z*.6,150+z*.6),near=(-10,0),far=(10,0),look=l) for q,t,z,l in ((1,0,0,0),(1.03,6,14,0),(1.05,10,26,.6),(1.03,4,14,.6),(1,-4,0,0))],'run':[D(a=16,scurry=i,ant=-34+6*(i%2),na=(-70,-100+20*(i%2)),fa=(-60,-110-20*(i%2)),face='yell',hy=(0,-1)[i%2]) for i in range(8)],
         'walk':[D(a=30,scurry=0,ant=-20,na=(-60,-90),fa=(-60,-90)),*[D(spin=70+i*110,near=(20,-60),far=(30,-50),na=(30,120),fa=(-30,-120),ant=-50,lift=2,sq=.85) for i in (0,1)],D(a=8,scurry=3,ant=20,na=(-40,-60),fa=(40,60))],'squat':[D(sq=.8,ant=10,na=(-40,-20),fa=(40,20)),D(sq=.62,ant=20,na=(-60,-20),fa=(60,20))],
         'jump':[D(sq=1.25,ant=-30,na=(-20,-10),fa=(20,10),near=(-4,0),far=(4,0),lift=3),D(sq=1.2,ant=-40,na=(-140,-160),fa=(140,160),near=(-10,-20),far=(10,20),face='yell',lift=14),D(ant=-10,na=(-130,-150),fa=(130,150),near=(-40,-60),far=(40,60),face='yell',lift=20),D(ant=10,na=(-120,-150),fa=(120,150),near=(-44,-64),far=(44,64),face='yell',lift=20),D(sq=1.05,ant=30,na=(-120,-150),fa=(120,150),near=(-14,0),far=(14,0),lift=12),D(ant=36,na=(-100,-130),fa=(100,130),lift=4)],
         'doublejump':[D(spin=i*60,ant=-30,na=(-120,-140),fa=(120,140),near=(-20,-40),far=(20,40),lift=12+(3-abs(i-3))*2,face='yell') for i in range(6)],'air':[D(ant=t,na=(-130,-150),fa=(130,150),near=(-20,-30),far=(20,30),lift=3) for t in (-24,-8,16,34)],'turn':[D(sq=.95,ant=-24,look=-3,na=(20,60),fa=(-20,-60))],
         'punch':[D(a=-16,chair=(-8,-32,-40),face='yell',ant=-10,near=(-16,-6),far=(16,0)),D(a=24,chair=(18,-14,100),face='yell',ant=-40,near=(-30,-20),far=(24,0)),D(a=22,chair=(18,-12,108),face='yell',ant=-20,near=(-28,-20),far=(22,0)),D(a=16,chair=(15,-12,100),ant=10,near=(-20,-10),far=(18,0)),D(a=0,chair=(9,-14,30),ant=16)],
         'hit':[D(a=-28,ant=50,na=(-100,-130),fa=(100,130),near=(20,40),far=(50,60),face='pain',lift=3,sq=.9)],'reel':[D(a=-20,ant=40,na=(-60,-20),fa=(80,150),face='pain')],'fall':[D(spin=-60,ant=30,na=(-100,-130),fa=(100,130),face='pain',lift=6)],'kdown':[D(a=-20,ant=40,na=(-90,-120),fa=(90,120),face='pain',lift=6),D(spin=-60,ant=30,na=(-100,-130),fa=(100,130),face='pain',lift=6),lie],
         'getup':[lie,dict(lie,face='face'),D(sq=.62,ant=30,na=(-50,-20),fa=(50,20)),D(sq=1.15,ant=-20,na=(-130,-150),fa=(130,150),lift=3),D()],'dead':[D(spin=-60,lift=4,face='pain',na=(-100,-130),fa=(100,130)),lie],'win':[D(sq=q,ant=t,na=(-140,-160),fa=(140,160),face='yell',lift=l) for q,t,l in ((.85,20,0),(1.15,-24,4),(1.05,-6,8),(1.0,20,3))]}
    frames=Fighter.frames
class Tung:                      # a log: no neck, no shoulders, no bend. The whole trunk rocks from foot to foot; the bat does the talking
    W0,WD,WL='#c9782e','#8a4a16','#eda85a'; TICKS=Fighter.TICKS
    def figure(s,P,v=None,at=(0,0),k=1.0,fx=1,g=True):
        v=v or Cv(1,1); o=Pen(v).at(*at,0,k,fx); a=P.get('a',0)+P.get('spin',0); T=o.at(P.get('hx',0),P.get('hy',0),a); f=P.get('face','face')
        def leg(x,d): h=o.L(*T.P((x,-1))); l=P.get('l',(10,10)); kn=seg(h,d[0],l[0]); an=seg(kn,d[1],l[1]); q=o.at(*an,d[2] if len(d)>2 else 0); q.part(q.poly((-3,-2),(2,-2),(8,1.4),(8.5,3.6),(-3.6,3.6)),s.W0,s.WD,(2,-1),s.WL,(-1,1)); [q.ink(s.WD,(z,2)) for z in (5,7)]; o.part(o.limb((h,kn,an),(2.9,2.5,2.2)),s.W0,s.WD,(2,-1)); o.part(o.ell(*kn,2.9),s.W0,s.WD,(1,-1))
        def arm(x,d,bat=None):
            h=o.L(*T.P((x,-20))); l=P.get('al',(9,9)); e=seg(h,d[0],l[0]); w=seg(e,d[1],l[1]); 
            if bat is not None:
                q=o.at(*w,bat)
                if P.get('arc'): a0,a1=P['arc']; pts=[(w[0]+math.sin(math.radians(t))*r,w[1]-math.cos(math.radians(t))*r) for r,ts in ((38,range(a0,a1+1,8)),(20,range(a1,a0-1,-8))) for t in ts]; o.part(o.poly(*pts),'#fff0c8','#e8b060',(2,2),line=False)
                q.part(q.limb(((0,4),(0,-8),(0,-24),(0,-34)),(1.6,1.6,3.4,4)),'#a85a20','#6a3410',(2,-1),'#d88a40',(-1,1)); q.part(q.ell(0,5,2.4,1.6),'#a85a20','#6a3410',(1,-1)); q.stroke('#6a3410',(0,-12),(0,-30),1)
            o.part(o.limb((h,e,w),(2.6,2.2,2.0)),s.W0,s.WD,(1,-1),s.WL,(-1,1)); o.part(o.ell(*w,2.9),s.W0,s.WD,(1,-1))
        if P.get('fa'): arm(10,P['fa'],P.get('bat') if P.get('bh','n')=='f' else None)
        leg(5,P.get('far',(4,0))); leg(-5,P.get('near',(-4,0)))
        m=T.part(T.poly((-10,1),(-10.5,-20),(-10,-50),(10,-50),(10.5,-20),(10,1)),s.W0,s.WD,(4,0),s.WL,(-3,0)); T.part(T.ell(0,-50,10.2,3.4),'#f0c080','#c98a48',(3,0)); 
        for r in (6.5,3.4): e=T.ell(0,-50,r,r*.33); inn=T.ell(0,-50,r-1,(r-1)*.33); T.part(e-inn,'#a86a2c',line=False)
        T.part(T.ell(0,1,10,2.6),s.WD,'#6a3410',(3,0),line=False)
        for x,y0,y1 in ((-6,-14,-3),(-2,-18,-6),(4,-16,-2),(7,-22,-10),(-8,-30,-22)): T.stroke(s.WD,(x,y0),(x+.6,y1),1,on=m)
        for x in (-3.4,5): 
            T.part(T.ell(x,-38,4.3,4.8 if f!='shut' else 2),'#ffffff','#cfc6b8',(1,-1)); 
            if f=='pain': T.ink(K,(x-2,-40),(x-1,-39),(x,-38),(x+1,-39),(x+2,-40),(x-2,-36),(x+2,-36),(x-1,-37),(x+1,-37))
            elif f!='shut': T.part(T.ell(x+.6+P.get('look',0),-37.6,2.5,2.8),'#2a1a10',line=False); T.ink('#ffffff',(x+P.get('look',0),-39))
        an=2.2 if f in('angry','yell') else 0; T.stroke(K,(-8,-44-an*.4),(0,-44+an),1.7); T.stroke(K,(2,-44+an),(10,-44-an*.4),1.7); T.part(T.poly((0,-36),(3,-36),(5.5,-29),(-1,-29)),s.WL,s.WD,(2,-1))
        if f=='yell': T.part(T.ell(1.5,-23.5,5,3.6),'#4a1810'); T.ink('#ffffff',*[(i,-26) for i in range(-1,5)])
        elif f=='pain': T.stroke(K,(-3,-23),(6,-25),1.4)
        else: T.stroke('#5a2a10',(-4,-26),(0,-23.5),1.6); T.stroke('#5a2a10',(0,-23.5),(7,-26),1.6); T.ink('#e08a58',(-6,-26),(8,-28))
        if P.get('na'): arm(-10,P['na'],P.get('bat') if P.get('bh','n')=='n' else None)
        if g: v.outer(); ground(v,0,P.get('lift',0))
        return v
    def moves(s):
        lie=D(spin=-90,near=(80,90,-60),far=(96,90,-60),na=(80,90),face='shut',bat=80); B=dict(na=(-10,6),bat=170,fa=(8,4))
        W4=[D(a=11,hy=0,near=(0,0),far=(34,-50,20),na=(-40,-20),bat=-150,fa=(30,40)),D(a=5,hy=-1,near=(-10,-6),far=(30,-10),na=(-30,-10),bat=-154,fa=(20,30)),D(a=-3,near=(-16,-10),far=(16,6),na=(-26,-6),bat=-158,fa=(10,20)),D(a=-8,near=(-14,-26,16),far=(6,2),na=(-30,-10),bat=-154,fa=(0,14))]
        return {'idle':[D(a=a,near=(-4-a*.5,a*.5),far=(4-a*.5,a*.5),look=l,**B) for a,l in ((-2,0),(0,.6),(3,1),(0,.6),(-2,0))],'run':W4+[dict(p,a=-p['a'],near=p['far'],far=p['near']) for p in W4],
         'walk':[D(a=16,near=(-16,-10),far=(20,4),na=(-50,-30),bat=-120,fa=(40,60)),D(a=58,near=(40,50,40),far=(54,60,40),na=(70,80),bat=100,fa=(80,90),face='angry',lift=3),D(a=62,near=(42,52,40),far=(56,62,40),na=(74,84),bat=100,fa=(84,94),face='angry',lift=3),D(a=12,near=(-10,-6),far=(18,4),na=(-20,0),bat=-160,fa=(20,30))],
         'squat':[D(near=(-46,40),far=(50,-40),**B),D(near=(-66,58),far=(70,-58),**B)],'jump':[D(near=(-2,0,20),far=(2,0,20),lift=l,na=(-10-l*5,-l*6),bat=170-l*3,fa=(10+l*6,l*8),face=f) for l,f in ((2,'face'),(9,'yell'),(14,'yell'),(14,'yell'),(8,'face'),(2,'face'))],
         'doublejump':[D(spin=i*60,near=(i*60*-1+0,i*-60),far=(i*-60+6,i*-60),na=(-i*60-60,-i*60-60),fa=(-i*60+60,-i*60+60),bat=i*60-60,lift=10+(3-abs(i-3))*2) for i in range(6)],'air':[D(near=(-3,-4,20),far=(4,-2,20),na=(-60-i*12,-70-i*16),bat=-60-i*10,fa=(60+i*12,70+i*16),lift=2) for i in range(4)],'turn':[D(a=0,look=-3,near=(-6,0),far=(6,0),**B)],
         'punch':[D(a=-14,near=(-12,-2),far=(18,4),na=(-130,-160),bat=-60,fa=(40,120),face='angry'),D(a=16,near=(-28,-16),far=(26,0),na=(60,84),bat=96,arc=(-60,92),fa=(-30,-10),face='yell'),D(a=15,near=(-26,-16),far=(24,0),na=(60,80),bat=108,fa=(-30,-10),face='yell'),D(a=10,near=(-20,-10),far=(20,0),na=(50,70),bat=120,fa=(-20,0),face='angry'),D(a=2,near=(-8,0),far=(8,0),na=(10,30),bat=150,fa=(0,10))],
         'hit':[D(a=-22,near=(4,10,-10),far=(30,36,-20),na=(-80,-100),bat=-80,fa=(80,110),face='pain',lift=3)],'reel':[D(a=-16,near=(-12,0),far=(16,-6),na=(-30,0),bat=170,fa=(70,150),face='pain')],'fall':[D(spin=-60,near=(20,30,-30),far=(40,50,-30),na=(-60,-90),bat=-90,fa=(80,110),face='pain',lift=6)],
         'kdown':[D(a=-24,near=(10,20,-10),far=(40,40,-20),na=(-70,-90),bat=-80,fa=(80,110),face='pain',lift=5),D(spin=-66,near=(40,50,-40),far=(60,70,-40),na=(-30,-60),bat=-100,fa=(80,110),face='pain',lift=7),lie],'getup':[lie,dict(lie,face='face'),dict(lie,face='angry',look=2),D(a=-30,near=(20,30,0),far=(50,40,0),na=(-30,-10),bat=150,fa=(40,60),face='angry'),D(a=0,face='angry',**B)],
         'dead':[D(spin=-50,near=(10,20,-30),far=(30,40,-30),na=(-60,-90),bat=-90,face='pain',lift=5),lie],'win':[D(a=a,near=(-8,0),far=(8,0),na=(-140+a,-160),bat=-10+a*3,fa=(30,120),face='yell') for a in (-6,4,8,2)]}
    frames=Fighter.frames
CAST={'Claude':Claude,'Plankton':Plankton,'BoeJiden':Boe,'TungTungTungSahur':Tung,'LilJokez':Jokez,'DraculaFlow':Dracula}
if __name__=='__main__': import sys; sheet(sys.argv[1],list(CAST),CAST)
