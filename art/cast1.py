from human import *
class Kanye(Fighter):            # short, square and heavy: boxy coat, trousers stacked over enormous boots that light up
    th=6.5; sh=6; lw=(6.6,6.4,6.2); hw=5.4; ul=7.5; fl=7; aw=(5.4,5.0,4.4); sn=(-12.5,-16); sf=(12,-16); neck=(1,-19); nr=5; hr=3.6
    top=('#232733','#10121a','#3d4458'); leg=('#34343d','#1c1c23','#4a4a56'); skin=('#8a5836','#56321c'); shoes=('#c9b48c','#8d7a56','#efe6cf'); head=staticmethod(pixhead('Kanye'))
    def shoe(s,p):
        if s.P.get('jet'): 
            for col,r in (('#ff6a1a',1.3),('#ffd84a',.9),('#fff7d0',.5)): p.part(p.poly((-5*r,6),(6*r,6),(1,6+13*r)),col,line=False)
        p.part(p.poly((-6.5,-5),(5,-5),(6,-1),(12,1),(13,4.5),(12.5,7),(-7.5,7),(-7.5,0)),*s.shoes[:2],(3,-1)); p.part(p.poly((-7.5,5),(13,5),(12.5,7.4),(-7.5,7.4)),'#ff9a2e' if s.P.get('jet') else s.shoes[2],line=False); p.ink(s.shoes[1],(4,-2),(5,-1),(3,0),(6,1))
    def torso(s,p,P):
        m=p.part(p.poly((-12,-20),(11,-20),(15,-16),(15.5,3),(-15.5,3),(-15,-16)),*s.top[:2],(4,-1),s.top[2],(-3,2)); t=p.part(p.poly((-2,-20),(7,-20),(6,-8),(8,2),(-2,2),(-3,-8)),'#b9bdc2','#7f858d',(3,-1)); p.part(p.poly((0,-20),(6,-20),(3,-15)),s.skin[1],line=False)
        p.part(p.poly((1,-13),(7,-13),(7,-10),(1,-10)),'#1a1420',line=False); p.ink('#8f7bd0',(2,-13),(5,-13)); p.stroke('#59637c',(-5,-18),(-6,1),1,on=m); p.stroke('#59637c',(9,-18),(10,1),1,on=m)
    def held(s,o,w,tip,d,P,after):
        if w=='n' and after: q=o.at(*tip,-d[1]+P.get('mic',-150)); q.part(q.cap((0,1),(0,-6),1.4),'#3c3c46'); q.part(q.ell(0,-9,3,3),'#f2c12e','#a8760f',(1,-1)); q.ink('#fff3a8',(0,-11),(1,-10)); s.hand(o,tip,d[1])
    N=[(0,0),(1,3),(2.5,7),(1.5,4),(0,0)]      # the head nod drives everything
    IDLE=[D(hy=a*.6,h=b,hd=(a*.4,a*.5),near=(-14-a*4,8+a*4),far=(16+a*4,-6-a*4),na=(-26,60+a*4),fa=(24-a*3,16),l=(6.5,6)) for a,b in N]
    RUN=half([D(a=-8,h=8,near=(40,10),far=(-26,-60),na=(-40,20),fa=(50,90)),D(a=-6,h=2,near=(18,4),far=(-10,-76),na=(-20,40),fa=(30,70),hy=1),D(a=-8,h=8,near=(-6,-14),far=(34,-40),na=(10,70),fa=(-10,40)),D(a=-10,h=12,near=(-24,-34),far=(60,-6),na=(30,90),fa=(-36,10),lift=2)])
    DASH=[D(a=14,h=-4,near=(-30,-10),far=(40,4),na=(-40,10),fa=(30,60)),D(a=30,h=-20,near=(-40,-64,30),far=(10,-50,30),na=(-60,-40),fa=(-50,-60),jet=1,lift=3),D(a=32,h=-22,near=(-44,-66,30),far=(6,-52,30),na=(-64,-44),fa=(-54,-64),jet=1,lift=3),D(a=8,h=0,near=(-20,-4),far=(34,10),na=(-30,30),fa=(24,50))]
    SQUAT=[D(near=(-50,20),far=(52,-18),na=(-40,40),fa=(40,60),hy=2),D(near=(-62,26),far=(64,-24),na=(-50,40),fa=(50,60),h=6)]
    JUMP=[D(a=4,near=(-10,-20,20),far=(30,-30,20),na=(-60,-10),fa=(60,100),lift=2),D(near=(10,-60,30),far=(50,-40,20),na=(-80,-60),fa=(90,140),lift=9),D(a=-4,near=(30,-50,20),far=(60,-30,10),na=(-90,-100),fa=(100,150),lift=13),D(a=-6,near=(30,-40,14),far=(58,-20,8),na=(-96,-120),fa=(100,150),lift=13),D(near=(4,-20,16),far=(36,-14,8),na=(-70,-60),fa=(80,110),lift=8),D(near=(-12,4),far=(26,-6),na=(-50,10),fa=(50,60),lift=2)]
    DJUMP=[D(a=2,near=(-4,-4,0),far=(8,4,0),na=(-50,-30),fa=(50,30),jet=1,lift=6+i*2,h=-6+i*2) for i in (0,2,4,4,3,1)]
    AIR=[D(near=(-6,-30,20),far=(36,-24,10),na=(-60,-40),fa=(70,110),lift=1),D(near=(4,-30,16),far=(40,-20,8),na=(-64,-60),fa=(70,120),lift=1),D(near=(-4,-10,10),far=(34,-10,4),na=(-80,-100),fa=(80,130),lift=1),D(near=(-14,4,10),far=(30,-4,4),na=(-90,-130),fa=(90,150),lift=1)]
    TURN=[D(a=8,h=-6,near=(-20,0),far=(24,-10),na=(20,60),fa=(-20,30))]
    PUNCH=[D(a=-12,h=4,near=(-24,-4),far=(26,0),na=(-70,30),fa=(30,90)),D(a=16,h=-8,near=(-44,-20),far=(44,-4),na=(80,92),al=(11,12),mic=180,fa=(-40,20)),D(a=14,h=-6,near=(-42,-18),far=(42,-4),na=(78,92),al=(9,10),mic=180,fa=(-40,20)),D(a=10,h=-4,near=(-36,-12),far=(36,-4),na=(64,96),mic=180,fa=(-30,20)),D(a=2,near=(-20,0),far=(24,-4),na=(0,70),fa=(10,40))]
    HIT=[D(a=-22,h=-18,near=(-30,10,0),far=(54,40,-24),na=(-90,-120),fa=(80,60),face='pain',lift=2,pr=False)]; REEL=[D(a=-16,h=-26,near=(-26,-4),far=(30,-6),na=(-40,30),fa=(50,150),face='pain',pr=False)]
    WIN=[D(h=-6,near=(-16,4),far=(18,-4),na=(100,160),fa=(-100,-150),mic=180) ,D(h=-9,hy=1,near=(-20,6),far=(22,-6),na=(104,166),fa=(-104,-156),mic=180),D(h=-6,near=(-16,4),far=(18,-4),na=(100,160),fa=(-100,-150),mic=180),D(h=-2,hy=1,near=(-20,6),far=(22,-6),na=(96,150),fa=(-96,-146),mic=180)]
class Jobs(Fighter):             # tall, thin, all neck and legs; paces like he is on stage, rides a giant iPhone 3G
    th=13; sh=13; lw=(4.0,3.6,3.2); hw=2.6; ul=10; fl=10; aw=(3.4,3.0,2.6); sn=(-7,-19); sf=(6.5,-19); neck=(1,-26); nr=3; hr=2.7
    top=('#232329','#111114','#3d3d47'); leg=('#4c74b0','#2c4878','#6a90c8'); skin=('#efb891','#a87355'); shoes=('#9a9a9e','#66666c','#f0f0f0'); head=staticmethod(pixhead('Steve Jobs'))
    def fx(s,o,P):
        if P.get('ride') is not None:
            q=o.at(2,P['ride'],P.get('tilt',0)); q.part(q.poly((-26,0),(26,0),(29,3),(26,7),(-26,7),(-29,3)),'#17171c','#0a0a0c',(0,-2),'#a9afbb',(0,2)); q.part(q.poly((-20,1.4),(19,1.4),(19,3.4),(-20,3.4)),'#7fe3ff','#3aa7d8',(4,0),line=False); q.ink('#ffffff',(-18,1),(-10,1),(-2,1),(6,1),(14,1)); q.ink('#c9cdd6',(23,2),(24,2),(23,3),(24,3))
            for i in range(3): q.stroke('#bff4ff',(-34-i*7,2+i*2),(-44-i*9,2+i*2),1)
    def torso(s,p,P):
        m=p.part(p.poly((-4,-25),(5,-25),(8.5,-21),(6.5,-8),(6.5,1),(-6.5,1),(-6.5,-8),(-9,-21)),*s.top[:2],(3,-1),s.top[2],(-2,2)); p.part(p.poly((-4.5,-29),(5.5,-29),(5.5,-23.5),(-4.5,-23.5)),'#2d2d34','#121215',(3,-1),'#4a4a56',(0,2)); p.stroke('#0a0a0c',(-3,-6),(1,-4),1,on=m); p.stroke('#0a0a0c',(5,-14),(3,-9),1,on=m)
        p.part(p.poly((-6.5,-1.5),(6.5,-1.5),(6.5,2),(-6.5,2)),*s.leg[:2],(3,0),line=False)
    def held(s,o,w,tip,d,P,after):
        if w=='f' and not after: q=o.at(*tip,P.get('ph',8)); q.part(q.poly((-3.5,-13),(3.5,-13),(3.5,0),(-3.5,0)),'#1a1a1f',None,hi='#8d939e',hs=(-6,0)); q.part(q.poly((-2.4,-11),(2.4,-11),(2.4,-3.6),(-2.4,-3.6)),'#7fe3ff',line=False); q.ink('#ffffff',(-2,-10),(0,-10),(-2,-8),(0,-8),(-2,-6),(0,-6))
    G=[(0,(74,150)),(1,(78,140)),(1.5,(84,128)),(1,(78,138)),(0,(74,150))]
    IDLE=[D(a=1,h=-2+a*2,hy=a*.4,near=(-5,0),far=(8,0),na=(-14,60+a*22),fa=f) for a,f in G]
    RUN=half([D(a=3,h=-2,near=(28,6),far=(-18,-26),na=(-20,40),fa=(70,150)),D(a=2,h=-2,hy=1,near=(12,2),far=(4,-54),na=(-8,60),fa=(72,146)),D(a=3,h=-2,near=(-6,-10),far=(28,-30),na=(10,80),fa=(70,140)),D(a=4,h=-3,near=(-22,-30),far=(36,14),na=(22,96),fa=(66,136),hy=1)])
    DASH=[D(a=4,near=(-10,-30,0),far=(30,-10,0),na=(-30,30),fa=(60,140),ride=26,lift=1,tilt=-4),D(a=10,h=-8,near=(-16,20,0),far=(28,-10,0),na=(-60,-40),fa=(80,100),ride=26,lift=2,tilt=-7),D(a=12,h=-10,near=(-18,22,0),far=(30,-10,0),na=(-64,-46),fa=(84,96),ride=26,lift=2,tilt=-7),D(a=4,near=(-10,10,0),far=(20,-6,0),na=(-30,20),fa=(70,130),ride=27,lift=1,tilt=0)]
    SQUAT=[D(a=6,near=(-26,16),far=(36,-18),na=(-30,40),fa=(60,140)),D(a=12,h=-6,near=(-44,30),far=(56,-34),na=(-40,40),fa=(60,130))]
    JUMP=[D(a=4,near=(-6,-12,30),far=(20,-20,20),na=(-30,40),fa=(80,160),lift=2),D(near=(-4,-14,34),far=(40,-30,24),na=(-50,0),fa=(100,170),lift=9),D(a=-2,near=(6,-20,30),far=(52,-24,20),na=(-60,-20),fa=(110,176),lift=13),D(a=-2,near=(6,-16,26),far=(50,-20,16),na=(-62,-24),fa=(110,176),lift=13),D(near=(-4,-8,20),far=(34,-14,10),na=(-50,0),fa=(90,160),lift=8),D(near=(-8,2),far=(18,-4),na=(-30,30),fa=(80,150),lift=2)]
    DJUMP=[D(a=t,h=-t,near=(-14,18,0),far=(26,-12,0),na=(-70,-60),fa=(90,150),ride=25,lift=5+i*2,tilt=t) for i,t in ((0,-16),(2,-12),(4,-4),(4,2),(3,8),(1,4))]
    AIR=[D(near=(-4,-12,26),far=(36,-24,16),na=(-40,20),fa=(90,160),lift=1),D(near=(0,-14,24),far=(40,-20,14),na=(-46,10),fa=(90,164),lift=1),D(near=(-6,-6,16),far=(30,-12,8),na=(-60,-30),fa=(100,168),lift=1),D(near=(-10,0,10),far=(24,-6,6),na=(-80,-90),fa=(110,170),lift=1)]
    TURN=[D(a=4,h=-6,near=(-12,0),far=(14,-6),na=(20,80),fa=(40,120))]
    PUNCH=[D(a=-8,near=(-12,-2),far=(16,0),na=(-30,60),fa=(20,120)),D(a=14,h=-8,near=(-30,-16),far=(34,-2),fa=(84,92),al=(14,14),ph=90,na=(-40,-10)),D(a=12,h=-6,near=(-28,-14),far=(32,-2),fa=(82,90),al=(12,12),ph=90,na=(-40,-10)),D(a=8,h=-4,near=(-22,-10),far=(26,-2),fa=(74,96),ph=60,na=(-30,0)),D(a=2,near=(-10,0),far=(12,0),fa=(70,130),na=(-14,50))]
    HIT=[D(a=-26,h=-20,near=(-20,4,0),far=(46,30,-24),na=(-80,-110),fa=(80,120),face='pain',lift=2,ph=40)]; REEL=[D(a=-20,h=-28,near=(-18,-4),far=(24,-6),na=(-30,40),fa=(60,150),face='pain',pr=False)]
    WIN=[D(h=-3,near=(-5,0),far=(8,0),na=(90,120),fa=(90,166)),D(h=-5,near=(-5,0),far=(8,0),na=(94,110),fa=(94,170)),D(h=-3,near=(-5,0),far=(8,0),na=(90,120),fa=(90,166)),D(h=0,near=(-5,0),far=(8,0),na=(86,130),fa=(86,160))]
class RFK(Fighter):              # a wedge: shoulders twice his waist, no neck, bursting out of the suit; fights low with both hands on the blade
    th=9; sh=9.5; lw=(6.4,5.0,4.0); hw=5; ul=8.5; fl=8.5; aw=(6.6,5.2,4.0); sn=(-15,-19); sf=(14,-19); neck=(2,-23); nr=6.4; hr=3.5; two=True; order=('legs','body','head','fa','na')
    top=('#1f2c52','#111a35','#3a4d85'); leg=('#1f2c52','#111a35','#33457a'); skin=('#d98f63','#94553a'); shoes=('#3b2417','#20120b','#20120b'); head=staticmethod(pixhead('RFK'))
    def legart(s,p,m,h,k,a): [p.stroke('#41568f',(h[0]+x,h[1]),(k[0]+x*.8,k[1]),.6,on=m) for x in (-2,2)]
    def torso(s,p,P):
        b=P.get('br',0); m=p.part(p.poly((-9,-24),(11,-24),(17+b,-21),(18+b,-15),(12+b,-7),(7,2),(-7,2),(-12-b,-7),(-19-b,-15),(-18-b,-21)),*s.top[:2],(4,-1),s.top[2],(-3,2))
        for x in (-13,-9,10,14): p.stroke('#41568f',(x,-20),(x*.55,0),.6,on=m)
        p.part(p.poly((-5,-24),(8,-24),(6,-14),(2,-6),(-3,-14)),'#f4f4f6','#b9bccb',(2,-1)); p.part(p.poly((0,-23),(4,-23),(4.6,-12),(2,-7),(-.4,-12)),'#2f3c78','#1a234a',(1,-1)); p.stroke(K,(-7,-24),(1,-5),1,on=m); p.stroke(K,(9,-24),(3,-5),1,on=m); p.stroke('#111a35',(-14,-12),(-6,-9),1,on=m); p.stroke('#111a35',(13,-12),(7,-9),1,on=m); p.ink('#c8a24a',(2,-3))
    def held(s,o,w,tip,d,P,after):
        if w=='f' and not after:
            a=P.get('blade',20); q=o.at(*tip,a); L=P.get('len',30); q.part(q.cap((0,-7),(0,-7-L),2.4),'#17c44a',line=False); q.part(q.cap((0,-7),(0,-7-L),1.2),'#d9ffe0',line=False); q.part(q.cap((0,4),(0,-6),1.7),'#b7bcc6','#6d7280',(1,0)); q.ink('#e03030',(0,-2))
            if P.get('arc'): a0,a1=P['arc']; pts=[q.L(*o.P((tip[0]+math.sin(math.radians(t))*r,tip[1]-math.cos(math.radians(t))*r))) for r,ts in ((37,range(a0,a1+1,8)),(24,range(a1,a0-1,-8))) for t in ts]; q.part(q.poly(*pts),'#17c44a','#0b7a2c',(2,2),'#d9ffe0',(-3,-3),line=False)
    IDLE=[D(a=6,h=-4,br=b,hy=b*.3,near=(-38,-2),far=(42,2),na=(38,96),fa=(-16,84),blade=24+b*2) for b in (0,.6,1.4,.8,0)]
    RUN=half([D(a=32,h=-22,near=(-52,-56),far=(66,20),na=(-30,-70),fa=(-46,-84),blade=-110),D(a=32,h=-22,hy=1,near=(-24,-90),far=(44,2),na=(-34,-74),fa=(-50,-88),blade=-112),D(a=34,h=-24,near=(24,-84),far=(16,-14),na=(-30,-70),fa=(-46,-84),blade=-114),D(a=34,h=-24,near=(62,-30),far=(-20,-40),na=(-26,-66),fa=(-42,-80),blade=-112,lift=2)])
    DASH=[D(a=24,h=-16,near=(-50,-20),far=(60,0),na=(20,60),fa=(-20,40),blade=-60),D(a=48,h=-34,near=(-70,-80),far=(70,10),na=(-40,-80),fa=(-56,-92),blade=-100),D(a=50,h=-36,near=(-72,-82),far=(72,12),na=(-42,-82),fa=(-58,-94),blade=-100),D(a=20,h=-12,near=(-46,-14),far=(50,0),na=(30,80),fa=(-10,60),blade=0)]
    SQUAT=[D(a=14,h=-8,near=(-54,10),far=(58,-6),na=(38,90),fa=(-10,80),blade=30),D(a=20,h=-12,near=(-66,16),far=(70,-14),na=(38,90),fa=(-10,80),blade=36)]
    JUMP=[D(a=10,h=-8,near=(-20,-40,30),far=(50,-40,20),na=(60,130),fa=(40,130),blade=10,lift=2),D(a=4,near=(10,-80,30),far=(70,-50,20),na=(120,170),fa=(110,176),blade=-10,lift=9),lambda s:s.figure(D(spin=100,near=(40,-60,20),far=(80,-20,10),na=(60,100),fa=(40,100),blade=60,lift=12,face='back')),lambda s:s.figure(D(spin=220,near=(40,-60,20),far=(80,-20,10),na=(60,100),fa=(40,100),blade=60,lift=12,face='back')),D(a=0,near=(10,-50,20),far=(56,-30,10),na=(100,150),fa=(90,150),blade=-20,lift=8),D(a=8,near=(-20,-6),far=(40,-10),na=(60,110),fa=(30,110),blade=10,lift=2)]
    AIR=[D(near=(-4,-50,24),far=(56,-40,10),na=(90,150),fa=(80,150),blade=-20,lift=1),D(near=(0,-46,20),far=(54,-34,8),na=(80,140),fa=(70,140),blade=-10,lift=1),D(near=(-10,-20,14),far=(46,-20,6),na=(60,120),fa=(50,120),blade=20,lift=1),D(near=(-18,-4,10),far=(40,-10,4),na=(40,100),fa=(20,90),blade=50,lift=1)]
    TURN=[D(a=10,h=-14,near=(-30,0),far=(30,-6),na=(60,120),fa=(40,110),blade=-30)]
    PUNCH=[D(a=-10,h=8,near=(-34,-4),far=(36,0),na=(100,170),fa=(80,170),blade=-60),D(a=24,h=-16,near=(-60,-30),far=(60,0),na=(70,84),fa=(60,86),blade=100,arc=(-40,96)),D(a=24,h=-16,near=(-60,-30),far=(60,0),na=(66,82),fa=(56,84),blade=108),D(a=20,h=-12,near=(-54,-24),far=(54,0),na=(56,80),fa=(46,82),blade=112),D(a=10,h=-6,near=(-42,-6),far=(46,2),na=(40,90),fa=(0,84),blade=50)]
    HIT=[D(a=-20,h=-20,near=(-36,10,0),far=(56,40,-20),na=(-80,-120),fa=(90,130),face='pain',lift=2,blade=40)]; REEL=[D(a=-14,h=-24,near=(-34,-4),far=(38,-6),na=(-40,10),fa=(60,140),face='pain',pr=False)]
    WIN=[D(a=0,h=2,br=b,near=(-26,0),far=(28,0),na=(-30,40),fa=(120,176),blade=0,len=34) for b in (0,1,1.6,1)]
class Hank(Fighter):             # a plank with a belly: tiny sloping shoulders, flat back, long straight legs, never bends more than he has to
    th=13; sh=12.5; lw=(4.4,4.0,3.7); hw=3.4; ul=8.5; fl=8; aw=(3.9,3.3,2.7); sn=(-9,-19); sf=(8,-19); neck=(0,-25); nr=3.6; short=True; hr=2.9
    top=('#f2f2ee','#b4b6bd',None); leg=('#5673ab','#374c78','#7490c4'); skin=('#f0b48c','#b0714f'); shoes=('#a4692f','#6b4019','#3a220d'); head=staticmethod(pixhead('Hank Hill'))
    def torso(s,p,P):
        m=p.part(p.poly((-5,-25),(6,-25),(10,-21),(10.5,-14),(13,-7),(12,-1),(8.5,1.5),(-8,1.5),(-8.5,-10),(-10,-21)),*s.top[:2],(3,-1)); p.stroke('#8f929c',(-2,-24),(1,-22),1,on=m); p.stroke('#8f929c',(1,-22),(4,-24),1,on=m); p.stroke('#8f929c',(-5,-5),(6,-2),1,on=m); p.stroke('#c9cbd2',(4,-10),(11,-6),1,on=m)
        p.part(p.poly((-8,.4),(9,.4),(9,3.4),(-8,3.4)),'#6b4019',line=True); p.part(p.poly((2,.2),(6,.2),(6,3.4),(2,3.4)),'#e2c25a',line=False)
    def held(s,o,w,tip,d,P,after):
        if w=='n' and not after: q=o.at(*tip,P.get('can',0)); q.part(q.poly((-3.4,-9),(3.4,-9),(3.4,2),(-3.4,2)),'#e6d44a','#a08a1c',(2,0)); q.ink('#4a2a6a',*[(i,-5) for i in range(-3,3)],*[(i,-4) for i in range(-3,3)]); q.ink('#e8e8ec',*[(i,-9) for i in range(-2,2)])
        if w=='f' and after: q=o.at(*seg(tip,d[1],-3.4),-d[1]); q.ink('#2a2a30',(-3,0),(-2,0),(-1,0),(0,0),(1,0),(2,0))
    IDLE=[D(near=(-3,0),far=(4,0),na=(16,96),fa=(6,4)),D(near=(-3,0),far=(4,0),na=(24,126),fa=(6,4)),D(near=(-3,0),far=(4,0),h=-7,na=(40,158),fa=(6,4),can=40),D(near=(-3,0),far=(4,0),h=-7,na=(40,158),fa=(6,4),can=48),D(near=(-3,0),far=(4,0),na=(24,126),fa=(6,4))]
    RUN=half([D(a=-3,near=(20,2),far=(-16,-24),na=(-30,60),fa=(30,110)),D(a=-3,hy=.6,near=(8,0),far=(-4,-40),na=(-14,76),fa=(14,96)),D(a=-3,near=(-4,-6),far=(12,-26),na=(6,92),fa=(-6,80)),D(a=-3,near=(-14,-18),far=(22,0),na=(24,106),fa=(-26,64),hy=.6)])
    DASH=[D(a=10,near=(-10,-10),far=(16,6),na=(20,90),fa=(-20,10)),D(a=20,h=-14,near=(-20,-24),far=(26,14),na=(40,96),fa=(-50,-30)),D(a=20,h=-14,near=(-22,-26),far=(28,16),na=(40,96),fa=(-54,-34)),D(a=6,near=(-8,-4),far=(12,4),na=(20,90),fa=(-10,10))]
    SQUAT=[D(near=(-16,8),far=(20,-10),na=(20,100),fa=(10,10)),D(near=(-24,14),far=(30,-18),na=(20,100),fa=(16,20))]
    JUMP=[D(near=(-2,-2,20),far=(4,0,20),na=(16,96),fa=(10,10),lift=2+0),D(near=(-2,-4,26),far=(6,-2,24),na=(-20,60),fa=(30,20),lift=9),D(a=2,near=(-3,-6,28),far=(8,-4,26),na=(-60,-20),fa=(70,50),lift=13),D(a=3,near=(-3,-6,28),far=(8,-4,26),na=(-66,-30),fa=(76,60),lift=13),D(near=(-2,-2,14),far=(6,0,12),na=(-30,40),fa=(40,30),lift=8),D(near=(-4,0),far=(8,-2),na=(10,90),fa=(14,10),lift=2)]
    AIR=[D(near=(-2,-4,22),far=(6,-2,20),na=(-20,60),fa=(30,20),lift=1),D(near=(-2,-4,20),far=(7,-2,18),na=(-40,20),fa=(50,40),lift=1),D(near=(-3,-2,14),far=(6,0,12),na=(-70,-50),fa=(76,60),lift=1),D(near=(-4,0,8),far=(6,0,8),na=(-90,-100),fa=(96,100),lift=1)]
    TURN=[D(h=-6,near=(-4,0),far=(5,0),na=(20,90),fa=(0,20))]
    PUNCH=[D(a=-6,near=(-6,0),far=(8,0),na=(-10,60),fa=(-50,40)),D(a=8,h=-4,near=(-14,-6),far=(18,0),fa=(82,90),al=(12,13),na=(10,96)),D(a=7,h=-4,near=(-13,-6),far=(17,0),fa=(80,90),al=(11,11),na=(10,96)),D(a=4,near=(-10,-4),far=(13,0),fa=(70,92),na=(10,96)),D(near=(-4,0),far=(6,0),fa=(30,50),na=(16,96))]
    HIT=[D(a=-18,h=-14,near=(-10,4,0),far=(24,16,-20),na=(-60,-90),fa=(70,90),face='pain',lift=2,can=-60)]; REEL=[D(a=-14,h=-20,near=(-10,-2),far=(12,-2),na=(-20,60),fa=(40,130),face='pain',pr=False)]
    WIN=[D(near=(-3,0),far=(4,0),h=a,na=(50,b),fa=(-34,46),can=c_) for a,b,c_ in ((0,110,0),(-6,140,20),(-9,160,48),(-6,140,20))]
class Martin(Fighter):           # hunched raver: round back, gut, head hanging forward over skinny black jeans; everything bounces to a beat
    th=9.5; sh=9.5; lw=(3.9,3.5,3.1); hw=3.8; ul=9; fl=9; aw=(4.4,3.6,2.9); sn=(-8,-17); sf=(9,-15); neck=(6,-20); nr=3.8; short=True; hr=3.3; stoop=12; order=('fa','legs','body','head','na')
    top=('#1d1b22','#0d0c10','#34313d'); leg=('#2b2b33','#17171c','#3d3d48'); skin=('#e39a72','#99543c'); shoes=('#26262b','#121215','#8a8a92'); head=staticmethod(pixhead('FS Martin Genius'))
    def torso(s,p,P):
        m=p.part(p.poly((-2,-23),(8,-21),(12,-16),(14,-8),(13,-1),(8,2),(-8,2),(-11,-6),(-13,-15),(-9,-21)),*s.top[:2],(4,-1),s.top[2],(-3,2)); p.ink('#b9b6c6',(0,-14),(0,-13),(1,-12),(2,-13),(2,-14),(3,-11),(4,-12),(5,-13),(6,-12),(6,-11),(8,-14),(8,-13),(9,-12),(-1,-15),(10,-15),(4,-15),(5,-15),on=m)
        for i,h in enumerate((3,5,2,6,4,3,5,2)): p.ink('#77738a',*[(i,-3-k) for k in range(h)],on=m)
        p.stroke('#c8c8d2',(-8,2),(-9,6),1); p.stroke('#c8c8d2',(-9,6),(-4,7),1)
    def held(s,o,w,tip,d,P,after):
        if w=='f' and not after: q=o.at(*tip,P.get('usb',6)); q.part(q.poly((-2.6,-7),(2.6,-7),(2.6,0),(-2.6,0)),'#2a2a33','#15151a',(1,0)); q.part(q.poly((-1.7,-11),(1.7,-11),(1.7,-7),(-1.7,-7)),'#d6dae2','#8c93a0',(1,0)); q.ink('#49c8ff',(0,-4),(0,-3))
    def back(s,p,P):
        if P.get('glow'): 
            for i,cl in enumerate(('#ff4fd8','#49f0ff','#b6ff3a')): p.stroke(cl,(-20-i*6,-22+i*9),(-32-i*7,-22+i*9),1)
    IDLE=[D(hy=b,h=-10+b*3,near=(-14-b*8,10+b*8),far=(18+b*8,-12-b*8),na=(-20,70+b*16),fa=(66,140-b*14)) for b in (0,1.2,2.2,1.2,0)]
    RUN=half([D(h=-14,near=(56,-30),far=(-10,-24),na=(-50,40),fa=(60,130),glow=1),D(h=-10,hy=1.4,near=(34,2),far=(-24,-50),na=(-20,70),fa=(30,110)),D(h=-14,near=(4,0),far=(20,-66),na=(20,100),fa=(-10,80),glow=1),D(h=-10,hy=1.4,near=(-16,-20),far=(54,-50),na=(50,130),fa=(-40,50))])
    @staticmethod
    def glitch(P,seed):          # two-fingered teleport: he breaks into strips
        def f(s):
            import random; v=s.figure(P); r=random.Random(seed); sh={}; q={}
            for (x,y),cl in v.p.items():
                b=y//5; sh.setdefault(b,(r.randrange(-14,15) if r.random()<.75 else 0,r.random())); d,z=sh[b]
                if z<.16: continue
                q[(x+d,y)]=cl
                if d and (x+y)%2==0: q.setdefault((x+d-(4 if d>0 else -4),y),c('#49f0ff' if d>0 else '#ff4fd8'))
            v.p=q; return v
        return f
    TW=D(h=-4,near=(-10,4),far=(14,-6),na=(100,176),fa=(20,40))
    SQUAT=[D(near=(-40,24),far=(46,-30),na=(-20,60),fa=(50,130)),D(near=(-54,34),far=(62,-40),na=(-20,60),fa=(50,130))]
    JUMP=[D(near=(-10,-40,20),far=(40,-50,20),na=(-60,20),fa=(90,150),lift=2),D(a=-8,near=(-30,-90,40),far=(70,-60,20),na=(-110,-150),fa=(120,170),lift=9),D(a=-14,near=(-40,-100,40),far=(90,20,0),na=(-120,-160),fa=(130,176),lift=13,glow=1),D(a=-14,near=(-36,-96,40),far=(86,24,0),na=(-120,-160),fa=(130,176),lift=13),D(a=-6,near=(-14,-50,20),far=(56,-20,10),na=(-80,-60),fa=(100,150),lift=8),D(near=(-16,0),far=(26,-10),na=(-40,40),fa=(70,130),lift=2)]
    AIR=[D(near=(-20,-70,30),far=(60,-50,10),na=(-90,-120),fa=(110,160),lift=1),D(near=(-20,-66,30),far=(60,-40,10),na=(-90,-120),fa=(110,164),lift=1),D(near=(-14,-30,16),far=(46,-26,8),na=(-70,-60),fa=(90,150),lift=1),D(near=(-16,-6,10),far=(36,-14,6),na=(-90,-130),fa=(100,160),lift=1)]
    TURN=[D(h=-20,near=(-20,0),far=(20,-10),na=(30,90),fa=(10,90))]
    PUNCH=[D(a=-16,near=(-20,0),far=(24,-6),na=(-20,70),fa=(-60,60)),D(a=8,h=-16,near=(-36,-20),far=(40,-6),fa=(78,90),al=(13,13),usb=90,na=(-60,-20)),D(a=8,h=-16,near=(-34,-18),far=(38,-6),fa=(76,90),al=(11,11),usb=90,na=(-60,-20)),D(a=4,h=-12,near=(-28,-10),far=(32,-6),fa=(66,96),usb=70,na=(-40,20)),D(near=(-16,8),far=(20,-12),fa=(60,130),na=(-20,60))]
    HIT=[D(a=-40,h=-14,near=(-24,6,0),far=(50,34,-20),na=(-90,-120),fa=(90,130),face='pain',lift=2)]; REEL=[D(a=-30,h=-20,near=(-22,-4),far=(28,-6),na=(-40,30),fa=(60,150),face='pain',pr=False)]
    WIN=[D(hy=b,h=-8,near=(-16-b*8,10+b*8),far=(20+b*8,-12-b*8),na=(-100-i,-150-i),fa=(110-i,166-i),glow=i%2) for i,b in enumerate((0,2,0,2))]
Martin.DASH=[Martin.glitch(Martin.TW,1),Martin.glitch(Martin.TW,7),Martin.glitch(D(Martin.TW,na=(20,60)) if False else dict(Martin.TW,na=(20,60)),12),dict(Martin.TW,na=(10,70))]
CAST={'Kanye':Kanye,'SteveJobs':Jobs,'RFK':RFK,'HankHill':Hank,'FSMartinGenius':Martin}
if __name__=='__main__': import sys; sheet(sys.argv[1],list(CAST),CAST)
