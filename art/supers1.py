"""Kanye, Steve Jobs, RFK, Hank Hill"""
from cine import *
G=['#3a1c06','#b4620a','#ffc02e','#fff0a0']
def kanye():
    n='Kanye'; m=MV[n]; S=Scene(); up=dict(m['win'][0],h=26,na=(-26,20),fa=(24,16),mic=0); arms=D(h=24,near=(-6,-14,20),far=(10,-8,20),na=(-120,-150),fa=(120,150),jet=1,mic=180); cast=D(h=6,near=(-6,-14,20),far=(10,-8,20),na=(-100,-120),fa=(84,96),jet=1,mic=180)
    def hall(v,i,w=0,x=150):
        grad(v,['#07060d','#0c0a16','#120e20','#181228']); 
        for p in (18,66,234,282): fill(v,'#1c1530',p-7,0,p+7,FL); fill(v,'#2a2044',p-7,0,p-4,FL)
        for a in (42,258): Pen(v).part(Pen(v).ell(a,64,13,20)|Pen(v).poly((a-13,64),(a+13,64),(a+13,FL-20),(a-13,FL-20)),'#241a3c',line=False)
        floor(v,'#0f0b1a','#2a2044')
        if w:
            for q,col in ((1.7,'#241607'),(1.25,G[0]),(1,G[1]),(.72,G[2]),(.42,G[3])): Pen(v).part({z for z in Pen(v).poly((x-w*q*.55,0),(x+w*q*.55,0),(x+w*q,FL+8),(x-w*q,FL+8))},col,line=False)
            disc(v,x,FL+8,w*1.9,G[1],w*.42); disc(v,x,FL+8,w*1.4,G[2],w*.28)
        for k in range(4+w): px=(k*53+17)%int(max(8,w*2.2))-w*1.1; v.p[(int(x+px),int((k*37-i*6)%FL))]=c('#ffffff' if k%3 else G[3])
    S.run(8,5,lambda v,i:(hall(v,i,0 if i<2 else 2+(i-2)*1),put(v,n,m['idle'][i%5] if i<4 else up,150,FL+10,1.7,col='#0a0812' if i<2 else None)))
    def eyes(v,i):
        rays(v,150,20,18,i*.05,G if i>4 else ['#07060d','#120e20'],0); head(v,n,D(h=8-min(i,4)*2,face='face'),150,96+(5-i if i<5 else 0),7,fn=lambda t:tint(t,'#0a0812',G[2],(0,-1),4) if i<5 else None); 
        if i>=5:
            for ex in (-20,34): o=Pen(v).at(150+ex,88,i*9); R=8+(i%3)*5; o.part(o.poly((-R*2,-1),(R*2,-1),(R*2,1),(-R*2,1)),'#ffffff',line=False); o.part(o.poly((-1,-R),(1,-R),(1,R),(-1,R)),'#ffffff',line=False); disc(v,150+ex,88,6,'#ffffff')
        cutin(v,min(66,18+i*12))
    S.run(10,5,eyes)
    def rise(v,i): 
        hall(v,i,8+i*3); y=FL+4-i*i*.9; [streaks(v,i*3+7,[G[2]],0)]; put(v,n,arms,150,y,1.6,fn=(lambda t:t.p.update({q:(G and c(G[3]) if sum(p)>330 else c(G[2]) if sum(p)>150 else c(G[1]) if sum(p)>30 else p) for q,p in t.p.items()})) if i%2 and i>4 else None); i<3 and dust(v,150,FL+4,i,7,1.2); bars(v,10)
    S.run(11,4,rise)
    def fear(v,i): fill(v,'#07060d'); w=1+i*i*1.2; pillar(v,150,0,H,w,i,[G[1],G[2],G[3],'#ffffff'],0); foe(v,150,H+34,2.4,'awe',rim=G[2] if i<4 else '#ffffff',body='#0a0812'); [ring(v,150,H-14,30+i*9+q*20,3,G[1]) for q in range(2)]; bars(v,14)
    S.run(6,[5,5,4,4,3,3],fear)
    S.one(3,lambda v:white(v)); S.one(3,lambda v:(white(v,'#000000'),pillar(v,150,0,H,60,0,['#ffffff']*4,0),foe(v,150,H-6,1.6,'fall',eyes=False,body='#000000',rim='#000000')))
    def slam(v,i):
        sh=(-1)**i*max(0,6-i//2); fill(v,'#1c0e04'); rays(v,206,FL,22,i*.07,['#1c0e04','#2c1606','#3a1c06'],0); floor(v,'#5a2c08','#b4620a'); pillar(v,206,0,FL+8,52+6*math.sin(i*1.7),i,[G[1],G[2],G[3],'#ffffff'],4)
        for q in range(3): ring(v,206,FL+6,60+((i*11+q*34)%104),5,[G[2],G[3],G[1]][q])
        r=random.Random(i); [disc(v,206+r.randrange(-90,90),FL-r.randrange(0,70),r.randrange(1,4),['#ffffff',G[3],G[2]][q%3]) for q in range(22)]
        foe(v,206,FL+4-i*3,1.35,'fall',i*9,False,G[3],mix=(G[3],min(.8,.2+i*.05)),dis=max(0,i-2))
        put(v,n,cast,66,122+math.sin(i*.8)*3,1.5); shake(v,sh,0); bars(v,10)
    S.run(16,4,slam)
    S.run(4,[3,3,3,4],lambda v,i:(white(v,[G[3],'#ffffff','#ffffff',G[3]][i]),put(v,n,arms,150,128,1.6+i*.2,col=[G[2],G[2],G[2],G[1]][i])))
    def end(v,i): hall(v,i,max(4,26-i*3)); y=min(FL+6,96+i*14); put(v,n,arms if y<FL else m['win'][i%4],150,y,1.7); y>=FL and i<8 and dust(v,150,FL+6,i-4 if i>4 else 0,7,1.2); word(v,'ULTRALIGHT BEAM',150,12,2,G[2],G[1],0,G[3]) if i>3 else None; bars(v,10)
    S.run(12,[4,4,4,4,5,6,6,6,6,6,6,16],end); return S
def phone(v,x,y,ang,k,on=0,i=0):
    o=Pen(v).at(x,y,ang,k); o.part(o.poly((-13,-24),(-10,-27),(10,-27),(13,-24),(13,24),(10,27),(-10,27),(-13,24)),'#1a1a1f','#0a0a0c',(2,-1),'#c9ced8',(-1,1)); scr=o.part(o.poly((-11,-19),(11,-19),(11,17),(-11,17)),'#0b2233' if not on else '#7fe3ff',line=False)
    if on: 
        for a in range(4):
            for b in range(5): o.part(o.poly((-9.6+a*5,-17+b*6),(-5.8+a*5,-17+b*6),(-5.8+a*5,-13.2+b*6),(-9.6+a*5,-13.2+b*6)),['#ff6a5a','#ffd84a','#6ae06a','#ffffff','#5a7aff','#ff9a2e'][(a*3+b*5+i)%6],line=False)
    o.part(o.ell(0,22,2.8),'#3a3a44','#1a1a1f',(1,-1),line=False); o.stroke('#4a4a56',(-3,-23),(3,-23),1)
def jobs():
    n='SteveJobs'; m=MV[n]; S=Scene(); C_=['#0a4a7a','#2a9ae0','#7fe3ff','#ffffff']; aim=dict(m['punch'][1]); show=m['win'][0]
    def stage(v,txt=None,i=0,col='#e8edf5'):
        grad(v,['#050507','#0a0a10','#101018']); fill(v,'#16161f',60,16,240,96); fill(v,'#20202c',63,19,237,93)
        if txt: [word(v,t,150,34+j*26,3,col,'#20202c',0,d=0) for j,t in enumerate(txt)]
        Pen(v).part(Pen(v).poly((150,0),(158,0),(215,FL+10),(95,FL+10)),'#1c1c28',line=False) if not txt else None; floor(v,'#0c0c12','#2a2a38'); disc(v,150,FL+10,70,'#26263a',10)
        r=random.Random(2); [disc(v,q*15+r.randrange(6),H+2,7+r.randrange(3),'#000000') for q in range(21)]
    S.run(8,5,lambda v,i:(stage(v),put(v,n,m['run'][i],118-i*10,FL+8,1.7,-1)))
    S.run(7,[6,6,6,6,6,6,10],lambda v,i:(stage(v,['ONE MORE','THING...'] if i>1 else ['','']),put(v,n,m['idle'][i%5],19,FL+8,1.7)))
    def ph(v,i): rays(v,150,88,14,i*.06,['#0a0a12','#10202e'] if i<4 else ['#0a4a7a','#0d3a5c','#10202e']); phone(v,150,150-min(i,4)*15,-12+min(i,4)*3,2.6,i>3,i); 
    def ph2(v,i): ph(v,i); i>5 and [disc(v,150,44,r+(i%2)*3,cl) for r,cl in ((8+(i-5)*5,C_[1]),(5+(i-5)*4,C_[2]),(2+(i-5)*3,C_[3]))]; bars(v,12)
    S.run(12,[3,3,3,3,5,5,4,4,4,4,4,4],ph2)
    def face(v,i): fill(v,'#0b1626'); streaks(v,i*7,[C_[1],C_[0]],26,20,160,(80,220),(1,4)); head(v,n,m['idle'][0],112,92,6.2); i>2 and [disc(v,95+q*28,88,3+i%2,C_[3]) for q in (0,1)]; cutin(v,min(50,14+i*14))
    S.run(7,[3,3,3,4,4,4,8],face)
    def wall(v,cut=None,i=0):      # a brick wall behind the opponent
        grad(v,['#241a34','#2e2142','#3a2850']); floor(v,'#1a1428','#4a3a60'); o=Pen(v)
        for half in (0,1):
            dx,dy,an=(0,0,0) if cut is None or half else (cut*1.6,-cut*.15,cut*.5); w=o.at(238+dx,84+dy,an); a,b=(-62,-4) if not half else (0,66); w.part(w.poly((-30,a),(34,a),(34,b),(-30,b)),'#8a4a3a','#5a2c26',(3,0))
            for r in range(a,b,9): w.stroke('#5a2c26',(-29,r),(33,r),1); [w.stroke('#5a2c26',(-24+q*13+(r//9%2)*6,r),(-24+q*13+(r//9%2)*6,r+8),1) for q in range(4)]
        if cut is not None: o.stroke('#fff0a0' if i<5 else '#ff9a24',(208,82),(272,80),3)
    S.run(3,[4,4,6],lambda v,i:(wall(v),foe(v,222,FL+6,1.3,'guard'),put(v,n,m['punch'][0] if i<1 else aim,64,FL+6,1.95),i>1 and disc(v,152,72,6,C_[3])))
    def ib(v,i):
        wall(v); h=[3,16,30,34,38,36,40,36,34,38,30,20][i]; put(v,n,aim,64-min(i,5)*2,FL+6,1.95); foe(v,226+i*1.5,FL+6,1.3,'fall' if i>1 else 'awe',0 if i<2 else -i*3,False,C_[3],'#0a2a44'); beam(v,154,W,76,h*1.15,i,C_,3); [disc(v,154,73,R*h/34,cl) for R,cl in ((34,C_[1]),(26,C_[2]),(18,C_[3]))]
        r=random.Random(i); [Pen(v).stroke(C_[2],(x:=r.randrange(150,W),y:=76+r.choice((-1,1))*r.randrange(int(h),int(h)+16)),(x+r.randrange(8,26),y+r.randrange(-3,4)),1) for _ in range(12)]; shake(v,(-1)**i*3,(i%3)-1)
    S.run(12,[4]+[4]*11,ib); S.one(3,lambda v:white(v)); S.one(3,lambda v:(ib(v,5),mono(v,'#ffffff','#0a2a44')))
    def after(v,i): wall(v,[0,0,2,5,9,14,20,27,35,44][min(i,9)],i); put(v,n,m['punch'][3] if i<4 else m['idle'][i%5],50,FL+6,1.95); foe(v,190,FL+10,1.1,'fall',-84,False); i>4 and debris(v,240,FL-10,i-4,14,('#8a4a3a','#5a2c26','#a86050')); [disc(v,212+q*14,70-((i*4+q*9)%34),3-(q%2),'#6a5a80') for q in range(4)]
    S.run(10,[6,6,4,4,4,4,4,4,4,8],after)
    S.run(5,[6,6,6,6,22],lambda v,i:(stage(v,['IBEAM'] if i else [''],col='#7fe3ff'),put(v,n,show,38,FL+8,1.7))); return S
def rfk():
    n='RFK'; m=MV[n]; S=Scene(); GR=['#0b5a22','#17c44a','#8affa8','#e8ffee']; idle=m['idle'][0]
    def dark(v,i,g=0): grad(v,['#04060a','#070c12','#0a1218']); floor(v,'#0a1014','#123020' if g else '#141c22'); g and disc(v,96,FL+8,g,'#0d2a18',g*.16)
    def ign(v,i): L=[0,0,6,16,26,34,34,34][i]; dark(v,i,L*2); put(v,n,dict(idle,len=max(1,L),h=2),110,FL+8,1.74,col='#05080a' if i<2 else None); 
    S.run(8,[8,6,3,3,3,3,5,8],ign)
    def face(v,i): fill(v,'#05080a'); head(v,n,D(h=2,face='face'),150,92,6.6,fn=(lambda t:tint(t,'#05080a',GR[1],(1,0),5)) if i<2 else None); x=214-max(0,i-1)*2; pillar(v,x,0,H,7+(i%2),i,[GR[0],GR[1],GR[2],GR[3]],.6) if i else None; cutin(v,60)
    S.run(8,[4,4,5,5,5,5,5,8],face)
    def dash(v,i): fill(v,'#0a1a12'); streaks(v,i*5,[GR[0],'#0f3a1e',GR[1]],34,0,H,(100,260),(1,4)); [put(v,n,m['run'][i%8],150-g*22,FL+6,2.05,col=[GR[1],GR[0]][g-1]) for g in (2,1)]; put(v,n,m['run'][i%8],150,FL+6,2.05); streaks(v,i*9+2,[GR[2]],8,20,160,(60,180),(1,2)); bars(v)
    S.run(8,3,dash)
    CUT=[((20,20),(280,150)),((290,40),(10,130)),((150,-5),(120,185)),((0,96),(300,70)),((40,178),(250,0)),((300,160),(30,40)),((90,0),(200,178))]
    def slash(v,i):
        fill(v,'#000000'); foe(v,150,H-6,2.2,'guard' if i<2 else 'fall',(-1)**i*8 if i>1 else 0,i<2,GR[0],'#020604')
        for j,(a,b) in enumerate(CUT[:i+1]): w=[7,3,1.4][min(i-j,2)]; Pen(v).stroke(GR[1],a,b,w+3) if i-j<2 else None; Pen(v).stroke(GR[3] if i-j<2 else GR[1],a,b,w)
        a,b=CUT[i]; t=.62; put(v,n,m['punch'][1] if i%2 else m['punch'][2],a[0]+(b[0]-a[0])*t,min(H,max(70,a[1]+(b[1]-a[1])*t+30)),1.3,1 if b[0]>a[0] else -1,col=GR[0])
    S.run(7,3,slash)
    S.run(3,[14,4,14],lambda v,i:(dark(v,i,50),foe(v,212,FL+6,1.4,'guard',rim='#3a5a48'),put(v,n,dict(idle,blade=100) if i!=1 else dict(idle,blade=100,len=1),78,FL+8,1.9,-1),i==1 and Pen(v).stroke('#ffffff',(0,96),(W,92),2)))
    def tear(v,i):       # the picture itself comes apart along the cuts, with space behind it
        base=Cv(1,1); dark(base,i,50); foe(base,212,FL+6,1.4,'awe' if i<4 else 'fall',rim=GR[1]); put(base,n,dict(idle,blade=100,len=1),78,FL+8,1.9,-1); fill(v,'#12082a'); 
        for q,(x,y,R,cl) in enumerate(((70,50,60,'#2a1250'),(230,120,80,'#1c1a5a'),(180,40,46,'#4a1a6a'))): disc(v,x,y,R,cl)
        stars(v,5,140,H,('#ffffff','#8affa8')); push(base,('tear',v.p,[1,3,7,12,18,26,36,48][i],CUT[:5],GR[3])); v.p={}; over(v,base); return
        d=[1,3,7,12,18,26,36,48][i]
        for (x,y),p in base.p.items():
            if not(0<=x<W and 0<=y<H): continue
            k=0; dx=dy=0
            for (a,b) in CUT[:5]:
                s=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))>0; L=math.hypot(b[0]-a[0],b[1]-a[1]); nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; dx+=nx*(1 if s else -1)*d*.35; dy+=ny*(1 if s else -1)*d*.35; k|=abs(((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/L)<1.2
            v.p[(round(x+dx),round(y+dy))]=c(GR[3]) if k else p
    S.run(8,[8,5,4,4,4,4,4,6],tear)
    S.run(4,[3,3,3,3],lambda v,i:(white(v,['#ffffff',GR[2],'#000000','#ffffff'][i]),disc(v,212,100,[150,110,60,10][i],['#e8ffee','#ffffff','#17c44a','#ffffff'][i])))
    def end(v,i): dark(v,i,60); crater(v,212,FL+8,44,'#04060a','#1c3a28'); foe(v,212,FL+10,1.1,'fall',-84,False,rim='#3a5a48'); [disc(v,190+q*12,FL-((i*5+q*13)%60),2.4-(q%2),'#1c3a28') for q in range(5)]; put(v,n,m['win'][i%4],96,FL+8,1.6); bars(v)
    S.run(6,[6,6,6,6,6,18],end); return S
def tank(v,x,y,ang,k=1.0,hot=0):
    o=Pen(v).at(x,y,ang,k); o.part(o.poly((-9,-22),(9,-22),(9,-17),(-9,-17)),'#c9ced6','#8a909c',(2,0)); m=o.part(o.ell(0,-9,15,9)|o.poly((-15,-9),(15,-9),(15,10),(-15,10))|o.ell(0,10,15,8),'#f1f1ed' if hot<1 else '#ffb060' if hot<2 else '#ff6a2a','#b3b5bc' if hot<1 else '#d8582a',(4,-1),'#ffffff',(-3,2)); o.part(o.poly((-15,-3),(15,-3),(15,5),(-15,5)),'#d83a2a','#9a1f1a',(4,0),line=False); o.part(o.cap((0,-24),(0,-21),3),'#e2c25a','#a88a2a',(1,0)); o.part(o.poly((-10,17),(10,17),(12,21),(-12,21)),'#8a909c','#5a606c',(2,0))
    if k>1.7: [o.ink('#ffffff',(a,b)) for a in range(-9,10,3) for b in (-1,1,3)]
def hank():
    n='HankHill'; m=MV[n]; S=Scene(); I=m['idle']
    def yard(v,cam=0,dusk=0): grad(v,['#5a9ad0','#7ab4dc','#9ccbe6','#c4e0ea'] if not dusk else ['#3a1420','#6a2020','#a83a20','#e0702a'],0,112); fill(v,'#b4886a' if not dusk else '#5a2a20',0,84,W,116); [fill(v,'#8a6248' if not dusk else '#3a1a18',x,84,x+1,116) for x in range(-int(cam)%12-12,W,12)]; fill(v,'#8a6248' if not dusk else '#3a1a18',0,90,W,92); fill(v,'#5aa04a' if not dusk else '#5a3a1a',0,116,W,H); fill(v,'#4a8a3e' if not dusk else '#4a2a14',0,150,W,H); r=random.Random(3); [Pen(v).stroke('#7ac062' if not dusk else '#8a5a24',(x,y),(x+1,y-3),1) for x,y in ((r.randrange(W),r.randrange(120,H)) for _ in range(60))]
    S.run(7,[7,7,7,12,6,6,6],lambda v,i:(yard(v),put(v,n,[I[0],I[1],I[2],I[3],I[4],I[0],I[0]][i],90,FL+8,1.8),i>4 and foe(v,300-(i-4)*24,FL+6,1.3,'guard')))
    def gl(v,i):
        fill(v,'#2a1a16'); i>4 and rays(v,150,90,20,i*.08,['#5a1a10','#8e2c12','#b4441a']); head(v,n,D(h=-3 if i<3 else 0),150,92,8); s=8
        if i>3:     # fire climbs in both lenses
            for ex in (130,194):
                disc(v,ex,77,18,'#3a0e08',14)
                for q,cl in enumerate(('#e0441a','#ff9a24','#ffe07a')):
                    for j in range(-3,4): h=(15-q*4)*(.6+.4*math.sin(i*1.9+j*2.1+ex)); x=ex+j*4; Pen(v).part({z for z in Pen(v).poly((x-3,91),(x+3,91),(x,91-h*1.5)) if ((z[0]-ex)/18)**2+((z[1]-77)/14)**2<1},cl,line=False)
        cutin(v,min(66,20+i*14))
    S.run(12,[3,3,4,8,4,4,4,4,4,4,4,6],gl)
    def roll(v,i): yard(v,i*14,1); x=100+i*17; tank(v,x,FL-14,i*48,1.7); i%2 and dust(v,x-14,FL+4,1,4,.8,('#c99a72','#8a6248')); put(v,n,m['punch'][1] if i<3 else m['punch'][3],66-i*3,FL+8,1.8); foe(v,264,FL+6,1.3,'guard' if i<5 else 'awe',rim='#ffb060'); bars(v,12)
    S.run(8,4,roll)
    def valve(v,i): fill(v,'#3a1420'); radial(v,150,90,60,i,['#5a1a20','#8a2a1c'],30); sh=(-1)**i*(i>3)*2; tank(v,150+sh,128,0,4.4,0 if i<5 else 1 if i<8 else 2); [disc(v,150+q*(9+i*2)+math.sin(i+q)*4,26-(i*5+q*q*7)%30,6+q%3*2,'#e8edf5') for q in range(-3,4)] if i>1 else None; bars(v,12)
    S.run(10,[4]*9+[8],valve)
    def light(v,i): fill(v,'#1a0c10'); o=Pen(v).at(150,150,-8+i,5); o.part(o.poly((-4,-6),(4,-6),(4,12),(-4,12)),'#d83a2a','#9a1f1a',(2,0)); o.part(o.poly((-3,-10),(3,-10),(3,-6),(-3,-6)),'#c9ced6','#8a909c',(1,0)); o.part(o.limb(((-20,20),(-8,10),(-1,-1)),(6,5,3.4)),A[n].skin[0],A[n].skin[1],(1,-1)); 
    def light2(v,i): light(v,i); (flame(v,150,84,9+i%2*2,i*3,(0,-1),7,1.8),disc(v,150,86,3,'#ffffff')) if i>2 else None; i==2 and [Pen(v).stroke('#fff0a0',(150,96),(150+math.cos(a)*26,96+math.sin(a)*22),2) for a in (3.6,4.3,5,5.7)]; bars(v,12)
    S.run(9,[4,4,3,4,4,4,4,4,8],light2)
    S.one(3,lambda v:white(v,'#fff0a0')); S.one(3,lambda v:(tank(v,150,100,0,3,2),mono(v,'#ffffff','#b4141c'))); S.one(3,lambda v:white(v))
    def big(v,i): sh=(-1)**i*max(0,7-i//2); yard(v,0,1); [ring(v,196,FL+4,40+i*24+q*30,7,['#fff0a0','#ff9a24'][q]) for q in (0,1)]; boom(v,196,FL-20,min(i,7),1.0+i*.05); f=Cv(1,1); foe(f,196+i*9,FL-20-i*13+i*i*.5,1.2,'fall',i*28,False,'#ffd84a','#2a0e08'); over(v,f); debris(v,196,FL-10,i,18,('#f1f1ed','#d83a2a','#8a909c'),1.2); put(v,n,I[0],56,FL+8,1.8,col='#1a0c10' if i<4 else None,rim='#ffb060',rd=(1,0)); shake(v,sh,sh//2)
    S.run(14,4,big)
    def walk(v,i): fill(v,'#e0702a'); boom(v,150,120,6+i%3,1.25); fill(v,'#2a100c',0,FL+8,W,H); p=m['walk'][0] if i%2 else m['idle'][0]; put(v,n,m['run'][i%8],150,FL+14,1.38,col=None,fn=lambda t:tint(t,'#1a0a0c','#ffb060',(0,-1),2) if i<6 else None); word(v,'P-P-PROPAIN!',150,16+(i%2),3,'#ffd84a','#8e1c1c',-.12,'#fff0a0') if i>3 else None; bars(v,8)
    S.run(12,[5]*11+[16],walk); return S
ALL={'Kanye':kanye,'SteveJobs':jobs,'RFK':rfk,'HankHill':hank}
if __name__=='__main__': main(ALL)
