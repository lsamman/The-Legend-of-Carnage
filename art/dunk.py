"""Chris's ultimate: SLAM DUNK. Pixel-anime: cut-ins, speed lines, impact frames, held poses. 300x178, floor on row FL."""
import math, random, json, os, sys
from body import *; import chris as X; from chris import D,ball,figure
W,H,FL=300,178,150; HERE=os.path.dirname(os.path.abspath(__file__))
SKY=['#0d0b26','#17123a','#261a52','#3d2368','#5e2c74','#8a3a6f','#b84f5f','#e0704e']; HOT=['#fff7d0','#ffd84a','#ff9a24','#ee4a1c','#8e1c1c']
def fill(v,col,x0=0,y0=0,x1=W,y1=H): col=c(col); v.p.update({(x,y):col for y in range(max(0,y0),min(H,y1)) for x in range(max(0,x0),min(W,x1))})
def dither(v,col,y,h,x0=0,x1=W): col=c(col); v.p.update({(x,j):col for j in range(y,y+h) for x in range(x0,x1) if (x+j)%2==0})
def court(v,cam=0,horizon=112,moon=(214,58,40),floor=True):
    b=[0,16,32,48,62,76,90,101]
    for i,s in enumerate(SKY): fill(v,s,0,b[i],W,b[i+1] if i<7 else horizon+2); i and dither(v,SKY[i-1],b[i],3)
    r=random.Random(4)
    for _ in range(46): x,y=(r.randrange(W*2)-int(cam*.05))%W,r.randrange(64); v.p[(x,y)]=c('#fff6d8' if r.random()<.5 else '#9c86c8')
    if moon:
        o=Pen(v); mx,my,R=moon[0]-cam*.08,moon[1],moon[2]; o.part(o.ell(mx,my,R+5),'#ffb765',line=False); m=o.part(o.ell(mx,my,R),'#fff0b8','#ffd987',(5,-4),line=False)
        for a,b_,q in ((-14,-8,7),(10,12,9),(16,-14,4),(-6,18,5)): o.part(o.ell(mx+a*R/40,my+b_*R/40,q*R/40)&m,'#ffdf95',line=False)
    r=random.Random(9); x=-int(cam*.2)%22-44
    while x<W:
        w,h=r.randrange(14,30),r.randrange(16,46); fill(v,'#120d2a',x,horizon-h,x+w,horizon+2)
        for i in range(x+2,x+w-2,4):
            for j in range(horizon-h+3,horizon-2,5):
                if r.random()<.35 and 0<=i<W: v.p[(i,j)]=v.p[(i+1,j)]=c('#ffcf5a')
        x+=w+r.randrange(0,5)
    for x in range(-int(cam*.45)%48-48,W,48): fill(v,'#2a1d4a',x,horizon-22,x+2,horizon+2)
    for y in range(horizon-20,horizon):
        for x in range(W):
            if (x+int(cam*.45)+y)%8==0 or (x+int(cam*.45)-y)%8==0: v.p[(x,y)]=c('#3a2a62')
    if floor:
        fill(v,'#7d3a34',0,horizon,W,H); fill(v,'#b4573a',0,horizon+8,W,H); fill(v,'#c96b40',0,horizon+22,W,H); fill(v,'#241238',0,horizon,W,horizon+1)
        for k in range(-14,22): v_=Pen(v); x=(k*40-cam)%840-280; v_.stroke('#8e4230',(150+(x-150)*.55,horizon+2),(150+(x-150)*1.35,H),1)
        fill(v,'#f3dfc0',0,FL+12,W,FL+14); fill(v,'#e6b98a',0,horizon+10,W,horizon+11)
def hoop(v,x,y,k=1.0,bend=0,net=0,board=True,hot=False):
    o=Pen(v).at(x,y,0,k); o.part(o.poly((22,-6),(27,-6),(27,(FL-y)/k),(22,(FL-y)/k)),'#4b5068','#2a2d40'); o.part(o.poly((14,-10),(24,-14),(24,-8),(14,-4)),'#4b5068','#2a2d40')
    if board: b=o.part(o.poly((9,-34),(14,-38),(14,6),(9,8)),'#dfe8f5','#93a4c8',(2,-1)); o.stroke('#e8482a',(10,-20),(13,-22),1); o.stroke('#e8482a',(10,-6),(13,-7),1)
    r=o.at(9,0,bend); r.part(r.poly((-20,-1.4),(0,-1.4),(0,1.4),(-20,1.4)),'#ff6a2a' if not hot else '#ffd84a','#b83a14')
    for i in range(6):
        a=-19+i*3.6; s=math.sin(net*1.3+i*.6)*2.2*min(1,net); r.stroke('#f2ede2',(a,2),(-9.5+(a+9.5)*.55+s,15),1); r.stroke('#f2ede2',(a+3,2),(-9.5+(a-4+9.5)*.55+s,15),1)
from slot import foe,fill_slots,mono as _mono,ops as _ops
def streaks(v,seed,cols,n=26,y0=0,y1=H,l=(40,150),w=(1,3),dy=0):
    r=random.Random(seed)
    for _ in range(n): x,y,L,q=r.randrange(-60,W),r.randrange(y0,y1),r.randrange(*l),r.randrange(*w); Pen(v).stroke(r.choice(cols),(x,y),(x+L,y+dy*L),q)
def radial(v,cx,cy,r0,seed,cols,n=40,on=None):
    r=random.Random(seed); o=Pen(v)
    for i in range(n):
        a=(i+r.random()*.8)/n*2*math.pi; q=r0*(1+r.random()*.5); w=.012+r.random()*.035; pt=lambda R,t:(cx+R*math.cos(t),cy+R*.75*math.sin(t)); m=o.poly(pt(q,a),pt(420,a-w),pt(420,a+w)); o.part({z for z in m if 0<=z[0]<W and 0<=z[1]<H},r.choice(cols),line=False)
def flame(v,x,y,r,t,up=(0,-1),n=9,tail=2.4):
    o=Pen(v); s=random.Random(t)
    for lay,(col,q) in enumerate(((HOT[3],1.45),(HOT[2],1.18),(HOT[1],.95))):
        m=set()
        for i in range(n): a=(i/n-.5)*2.3; d=r*q*(.55+tail*s.random()*math.cos(a)*.8); px,py=-up[1],up[0]; bx,by=x+px*math.sin(a)*r*q*.9,y+py*math.sin(a)*r*q*.9; m|=o.poly((bx-px*r*.35,by-py*r*.35),(bx+px*r*.35,by+py*r*.35),(bx+up[0]*d+px*math.sin(t*1.7+i)*2,by+up[1]*d+py*math.sin(t*1.7+i)*2))
        o.part(m|o.ell(x,y,r*q),col,line=False)
def ghost(v,P,at,k,col,fx=1):
    t=Cv(1,1); figure(P,t,at,k,fx,g=False); q=c(col)
    for z in t.p: v.p[z]=q
def dust(v,x,y,t,n=7,s=1.0,cols=('#f6d9b0','#c99a72')):
    o=Pen(v); r=random.Random(5)
    for i in range(n):
        a=math.pi*(i+.5)/n; d=(5+t*5)*s*(.7+.6*r.random()); R=max(0,(5.5-t*.8)*s*(.6+.7*r.random()))
        if R>.8: o.part(o.ell(x+math.cos(a)*d*1.7,y-math.sin(a)*d*.55-R*.4,R),cols[0],cols[1],(1.5,-1.5),line=False)
def bars(v,h=16): fill(v,'#000000',0,0,W,h); fill(v,'#000000',0,H-h,W,H)
def clip(v): v.p={q:p for q,p in v.p.items() if 0<=q[0]<W and 0<=q[1]<H}
mono=_mono
# ---- shots -------------------------------------------------------------------------------------------------------
CX=70; SH=[]
def shot(t,f): SH.append((f,t))
def s_drop(i):          # over the real stage: he does not even look
    y=[-10,40,92,FL-6,118,104,112,FL-34][i]; sq=[1.15,1.2,1.2,.7,1.1,1,1,1][i]
    def f(v):
        v.see=1; P=dict(X.IDLE[i%5]); 
        if i>=5: P=D(a=-5,h=4,near=(-4,0),far=(8,0),fa=[(30,120),(40,125),(36,110)][i-5],al=(8,9))
        figure(P,v,(CX,FL-19),1,g=False); bx=CX+31
        if i<3: [Pen(v).stroke('#ffe0b0',(bx+d,y-26+abs(d)*2),(bx+d,y-8),1) for d in (-3,0,3)]
        ball(Pen(v),bx if i<6 else CX+24,y if i<6 else FL-40,5.2,i*40,sq); 
        if i==3: dust(v,bx,FL,0,5,.6)
        v.outer()
    return f
def s_star(i):
    def f(v):
        s_drop(6)(v); a=i*.35; R=26-abs(i-3)*4; o=Pen(v); x,y=CX+14,FL-54
        for q,col in ((R,'#ff9a24'),(R*.6,'#fff7d0')): o.part(o.poly(*[(x+(q if j%2==0 else q*.22)*math.cos(a+j*math.pi/4),y+(q if j%2==0 else q*.22)*math.sin(a+j*math.pi/4)) for j in range(8)]),col,line=False)
    return f
def s_eyes(i):
    def f(v):
        op=min(1,(i+1)/3); h=int(44*op); mid=88; fill(v,'#1a1030'); streaks(v,i*7,['#ff9a24','#ffd84a','#ee4a1c'],30,mid-h,mid+h,(80,220),(1,4)) if i>3 else streaks(v,i*7,['#3a2a62','#4d3a86'],22,mid-h,mid+h,(60,160),(1,3))
        sh=(0,0) if i<5 else ((-1)**i*(1 if i<9 else 0),0); o=Pen(v).at(118+sh[0]-i*.8,172,-3,6.2); X.head(o,'chill' if i<4 else 'shut' if i==4 else 'sharp',0,(i%3-1)*3)
        if i in(6,7,8): 
            for ex in (-3.5,5): q=o.at(ex,-13.4,i*12); R=(5.5,8,4)[i-6]; q.part(q.poly((-R,-.35),(R,-.35),(R,.35),(-R,.35)),'#ffffff',line=False); q.part(q.poly((-.35,-R*.7),(.35,-R*.7),(.35,R*.7),(-.35,R*.7)),'#ffffff',line=False)
        fill(v,'#000000',0,0,W,mid-h); fill(v,'#000000',0,mid+h,W,H)
    return f
def s_wide(i):
    def f(v):
        court(v,0); hoop(v,262,92,1.0); foe(v,214,FL+6,.8,'guard'); b=[(20,-14),(22,-4),(20,-14),(19,-20)][i]
        figure(D(a=6,h=-4,near=(-16,-6),far=(24,4),fa=[(26,60),(34,40),(28,58),(24,72)][i],al=(8,9),ear=[0,.2,.4,.2][i],face='sharp'),v,(44,FL-13),1.0,g=False); y=[FL-14,FL-5,FL-14,FL-22][i]; ball(Pen(v),66,y,5.2,i*50,.75 if i==1 else 1); i==1 and dust(v,66,FL,0,5,.6); bars(v)
    return f
DR=[D(a=26,h=-18,near=(-34,-60),far=(56,10),ear=.9,face='sharp',l=(7.5,7.5)),D(a=28,h=-20,near=(-10,-70),far=(34,-6),ear=1.0,face='sharp',l=(7.5,7.5)),D(a=28,h=-20,near=(28,-40),far=(4,-22),ear=1.1,face='sharp',l=(7.5,7.5)),D(a=26,h=-18,near=(54,6),far=(-30,-44),ear=1.0,face='sharp',l=(7.5,7.5))]
def s_run(i):
    def f(v):
        court(v,i*46,moon=None if i%6 else None); streaks(v,i*3,['#ffd84a','#ffb765','#fff0b8'],16,10,FL+4,(70,200),(1,3)); streaks(v,i*5+1,['#5e2c74','#3d2368'],10,20,110,(90,240),(2,5)); k=2.3; P=dict(DR[i%4]); 
        if i%8>=4: P['near'],P['far']=P['far'],P['near']
        ph=i%4; by=[FL-34,FL-14,FL-30,FL-46][ph]; P['fa']=[(40,62),(34,40),(40,58),(48,80)][ph]; P['al']=(9,10); P['na']=[(-60,-10),(-40,10),(-60,-10),(-76,-20)][ph]; bob=[0,3,1,-2][ph]
        for g,col in ((26,'#8e1c1c'),(14,'#ee4a1c')): ghost(v,P,(118-g,FL-34+bob),k,col)
        figure(P,v,(118,FL-34+bob),k,g=False); bx=190
        for q in range(1,4): Pen(v).part(Pen(v).ell(bx-q*11,by+(q*4 if ph in(1,2) else -q*3),11-q*2.6),['#ff9a24','#ee4a1c','#8e1c1c'][q-1],line=False)
        ball(Pen(v).at(bx,by,0,k),0,0,5.2,i*55,.68 if ph==1 else 1.0); ph==1 and dust(v,bx,FL,0,7,1.2); bars(v)
    return f
def s_cross(i):         # low angle: the ball goes through his legs and back
    def f(v):
        fill(v,'#261a52'); radial(v,150,120,70,i,['#3d2368','#5e2c74','#8a3a6f'],36); fill(v,'#c96b40',0,146,W,H); fill(v,'#b4573a',0,146,W,152); fill(v,'#f3dfc0',0,164,W,167); o=Pen(v).at(150,72,0,5.4); s=math.sin(i/8*2*math.pi); t=(i%8)/8
        x=-17+34*(t*2 if t<.5 else 2-t*2); y=13.5-abs(math.cos(t*2*math.pi))*9; front=t>=.5
        if not front: trail(v,o,x,y,1); ball(o,x,y,4.6,i*60,.8 if y>12 else 1)
        X.leg(o,(9+s,-3),38+s*8,6,l=(9,9)); X.leg(o,(-9+s,-3),-40+s*8,-4,l=(9,9)); T=o.at(s,-3,s*5); X.torso(T); a,b=((40,30),(-50,-24)) if x>0 else ((60,60),(-36,-30)); X.arm(o,(9+s,-13),*a,l=(8,8)); X.arm(o,(-9+s,-13),*b,l=(8,8))
        if front: trail(v,o,x,y,-1); ball(o,x,y,4.6,i*60,.8 if y>12 else 1)
        bars(v,14)
    return f
def trail(v,o,x,y,d):
    for q in range(1,5): m=o.ell(x-d*q*4.2,y-abs(q)*.9,4.3-q*.85); o.part(m,['#ffd84a','#ff9a24','#ee4a1c','#8e1c1c'][q-1],line=False)
def s_spin(i):          # ankle breaker: he spins past the opponent
    def f(v):
        court(v,560+i*14,moon=(60,52,30)); streaks(v,i,['#ffd84a','#fff0b8'],12,60,FL,(60,160),(1,3)); x=66+i*22; foe(v,176-i*2,FL+4,1.25,'fall' if i>2 else 'guard',[0,-4,-10,-22,-36,-52][i]); fx=1 if i%2==0 else -1
        for g in (3,2,1): ghost(v,D(a=14*fx,near=(-40,-20),far=(44,6)),(x-g*17,FL-26),1.7,['#ffd84a','#ff9a24','#8e1c1c'][g-1],fx if g%2==0 else -fx)
        figure(D(a=16,h=-10,near=(-46,-30),far=(50,6),fa=(70,60),al=(9,9),na=(-60,-80),ear=1.2,face='sharp'),v,(x,FL-26),1.7,fx,g=False); a=i*1.25; ball(Pen(v).at(x+math.cos(a)*36,FL-38+math.sin(a)*10,0,1.7),0,0,5.2,i*70); dust(v,x,FL,i%3,6,1.0); bars(v)
    return f
def s_plant(i):         # sneaker cut-in
    def f(v):
        fill(v,'#ffd84a' if i==2 else '#5e2c74'); radial(v,150,136,50 if i>1 else 110,i,['#fff7d0','#ff9a24'] if i>=2 else ['#8a3a6f','#b84f5f'],44); fill(v,'#c96b40',0,136,W,H); fill(v,'#8e4230',0,136,W,139); y=[-40,4,20,20,20][i]; r=random.Random(3)
        if i>=2:
            for q in range(11): a=math.pi*(q+.3)/11; x0,y0=150,140; L=(46+r.random()*70)*(1+.25*(i-2)); m=(x0+math.cos(a)*L*.5+r.randrange(-6,7),y0+math.sin(a)*L*.14); e=(x0+math.cos(a)*L,y0+math.sin(a)*L*.3); Pen(v).stroke('#3a1420',(x0,y0),m,4); Pen(v).stroke('#3a1420',m,e,2)
        o=Pen(v).at(136,y+44,0,8.6,1,.92 if i==2 else 1); X.leg(o,(-2,-7),6,-4,0,(7,7)); i>=2 and dust(v,150,140,i-2,10,2.6); bars(v,14)
    return f
UP=D(a=4,h=-14,near=(-30,-88),far=(52,-46),na=(-60,-86),fa=(150,166),al=(9,10),ear=1.1,face='sharp',l=(7.5,7.5)); HANG=D(a=-10,h=-6,near=(-48,-104),far=(66,-24),na=(-70,-100),fa=(172,196),al=(9,11),ear=.7,face='sharp',l=(7.5,7.5))
def s_leap(i):
    def f(v):
        t=i/9; R=int(52+t*30); court(v,700,horizon=112+int(t*66),moon=(152,int(92-t*8),R),floor=t<.8); P=UP if i<4 else HANG; y=FL-20-(1-(1-t)**2)*30; x=104+t*40; k=1.0+t*.9
        if i<9: foe(v,206,FL+10+int(t*60),.9,'awe')
        for g in (3,2,1): ghost(v,P,(x-g*8,y+g*13*(1-t*.7)),k,['#ff9a24','#ee4a1c','#8e1c1c'][g-1])
        figure(P,v,(x,y),k,g=False); h=v.hands['f']; flame(v,h[0]+3*k,h[1]-7*k,6*k,i,(-.5,.85) if i<5 else (-.2,1),tail=.8+t*1.4) if i>3 else None; ball(Pen(v).at(h[0]+3*k,h[1]-6*k,0,k),0,0,5.4,i*18,fire=i>5)
        if i>=6: streaks(v,i,['#fff7d0'],5,4,60,(20,60),(1,2))
        bars(v,14)
    return f
def s_fear(i):          # what the opponent sees
    def f(v):
        fill(v,'#140e26'); d=min(1,(i+1)/3); e=[(92,88),(208,88)]; o=Pen(v)
        for x,y in e:
            m=o.part(o.ell(x,y,46,15+22*d),'#ffffff','#c8c4e0',(4,-6),lw=3); q=o.part(o.ell(x,y+2,(20-9*d),(20-9*d))&m,'#2a1d4a',line=False); 
            if i>=1: o.part(o.ell(x,y+2,(9-3*d)+i)&m,'#ff9a24',line=False); o.part(o.ell(x,y+2,(5-2*d)+i*.8)&m,'#fff0a0',line=False)
            o.stroke('#8a6ad0',(x-46,y-34-14*d),(x+40,y-46-10*d) if x<150 else (x+46,y-34-14*d),5) if x<150 else o.stroke('#8a6ad0',(x-40,y-56),(x+46,y-34-14*d),5)
        for j in range(3): o.part(o.ell(248+j*9,40+j*18+i*4,3,5),'#9fdcff','#5aa6e0',line=False)
        bars(v,24)
    return f
def s_grip(i):          # the ball catches fire in his paw
    def f(v):
        fill(v,'#4a1024' if i<3 else '#8e1c1c'); radial(v,150,84,74,i*3,['#8e1c1c','#b4301c'] if i<3 else ['#ee4a1c','#ff9a24'],40); j=((-1)**i)*2 if i>2 else 0
        if i>1: flame(v,150+j,88,46+i*2,i,(0,-1),13,1.5)
        o=Pen(v).at(150+j,88,0,8.6); o.part(o.limb(((16,18),(9,8)),(5,4.4)),X.SW,X.SD,(2,-1),X.SL); ball(o,0,0,5.6,-14,fire=i>2)
        for a in (6,36,66,-26): p1=(math.cos(math.radians(a))*6.6,math.sin(math.radians(a))*6.6); p2=(math.cos(math.radians(a-10))*(2.6-.3*min(i,3)),math.sin(math.radians(a-10))*(2.6-.3*min(i,3))); o.part(o.cap(p1,p2,1.9,1.5),X.FUR,X.FD,(.6,-.5),X.FL,(-.5,.5))
        bars(v,14)
    return f
SM=[D(a=-26,h=10,near=(-60,-110),far=(40,-40),na=(-80,-120),fa=(196,226),al=(9,11),ear=.6,face='yell',l=(7.5,7.5)),D(a=14,h=-8,near=(-54,-96),far=(30,-60),na=(-70,-110),fa=(140,120),al=(9,12),ear=1,face='yell',l=(7.5,7.5)),D(a=40,h=-20,near=(-40,-80),far=(10,-70),na=(-70,-110),fa=(80,50),al=(9,12),ear=1.4,face='yell',l=(7.5,7.5))]
def s_slam(i):
    def f(v):
        fill(v,'#5e1a2a'); radial(v,206,112,30,i,['#ee4a1c','#ff9a24','#ffd84a','#8e1c1c'],54); foe(v,200,214-i*3,1.8,'awe',rim='#ffb765'); hoop(v,214,112,1.9,0); x,y=[(112,88),(138,88),(160,88)][i]
        if i: [ghost(v,SM[i],(x-g*16,y-g*9),2.5,['#ffd84a','#ee4a1c'][g-1]) for g in (2,1)]
        figure(SM[i],v,(x,y),2.5,g=False); h=v.hands['f']; flame(v,h[0]+6,h[1]+(-10 if i==0 else 6),15,i*3,(-.8,-.6),9,2.2); ball(Pen(v).at(h[0]+8,h[1]+(-10 if i==0 else 8),0,2.5),0,0,5.6,i*30,fire=True)
    return f
def s_hit(i):
    def f(v):
        fill(v,'#ffffff'); radial(v,196,104,26,i,['#000000'],50); hoop(v,214,112,1.9,18,2); foe(v,186,196,1.8,'awe',rim='#ffffff',body='#000000'); figure(SM[2],v,(160,86),2.5,g=False); ball(Pen(v).at(194,120,0,2.8),0,0,5.6,60,.8)
        if i<3: mono(v,*[('#ffffff','#000000'),('#000000','#ffffff'),('#ffd84a','#b4141c')][i])
        else: v.p={q:c('#ffffff') for q in v.p}
    return f
def boom(v,x,y,t,s=1.0):
    o=Pen(v); r=random.Random(2)
    for col,q in ((HOT[4],1.18),(HOT[3],1.0),(HOT[2],.78),(HOT[1],.55),(HOT[0],.32)):
        m=set(); R=(20+t*13)*s*q
        for i in range(15): a=i/15*2*math.pi+r.random()*.3; d=R*(.8+.45*r.random()); m|=o.ell(x+math.cos(a)*d*1.15,y+math.sin(a)*d*.62,R*.42)
        o.part({z for z in m|o.ell(x,y,R,R*.7) if z[1]<FL+16},col,line=False)
def glass(v,x,y,t):
    r=random.Random(8); o=Pen(v)
    for i in range(34): a=r.random()*2*math.pi; d=(6+t*r.randrange(9,26)); px,py=x+math.cos(a)*d*1.3,y+math.sin(a)*d*.8+t*t*1.3; s=r.randrange(2,6); q=o.at(px,py,r.randrange(360)+t*40); q.part(q.poly((-s,-s*.5),(s,0),(-s*.3,s)),'#eef5ff' if i%3 else '#93a4c8',line=False)
def s_boom(i):
    def f(v):
        sh=(-1)**i*max(0,5-i); court(v,700+sh,moon=(80,50,34)); hoop(v,232,58+sh,1.35,20-i,3-i*.3,board=False,hot=i<4)
        if i<6: o=Pen(v); w=max(2,15-i*2.4); [o.part(o.poly((220-w*q,60),(220+w*q,60),(216+w*q*1.5,FL+4),(216-w*q*1.5,FL+4)),col,line=False) for col,q in ((HOT[3],1.5),(HOT[2],1.1),(HOT[0],.6))]
        boom(v,214,FL+2,i if i<5 else 5,1.0 if i<5 else 1.0-.16*(i-4)); glass(v,246,40,i); R=30+i*26; [Pen(v).part({z for z in Pen(v).ell(206,FL+4,R,R*.26)-Pen(v).ell(206,FL+4,R-5,R*.26-3) if z[1]<H},'#fff7d0',line=False)]
        k=1.35; figure(D(a=-14+i*3,h=-6,near=(-30+i*5,-60+i*3),far=(26+i*2,-30+i*3),na=(-70,-60),fa=(172,186),al=(15,17),ear=.8,face='sharp',l=(7.5,7.5),order=('legs','body','head','fa','na')),v,(204,122+sh),k,g=False); bars(v,14)
    return f
KO={'K':((0,0),(9,0),(9,14),(19,0),(31,0),(18,18),(32,40),(20,40),(9,24),(9,40),(0,40)),'.':((0,31),(9,31),(9,40),(0,40))}
def ko(v,x,y,k,col='#ffd84a'):
    for d,cl,sh in ((4,'#8e1c1c',None),(0,col,'#ff9a24')):
        o=Pen(v,(k,-.18*k,0,k,x+d*k*.6,y+d*k*.6),k); o.part(o.poly(*KO['K']),cl,sh,(2,-2),lw=2); q=Pen(v,(k,-.18*k,0,k,x+(34+d*.6)*k,y+d*k*.6),k); q.part(q.poly(*KO['.']),cl,sh,(2,-2),lw=2)
        w=Pen(v,(k,-.18*k,0,k,x+(47+d*.6)*k,y+d*k*.6),k); oo=w.poly((8,0),(24,0),(31,8),(31,32),(24,40),(8,40),(1,32),(1,8))-w.poly((12,9),(20,9),(22,12),(22,28),(20,31),(12,31),(10,28),(10,12)); w.part(oo,cl,sh,(2,-2),lw=2); q=Pen(v,(k,-.18*k,0,k,x+(82+d*.6)*k,y+d*k*.6),k); q.part(q.poly(*KO['.']),cl,sh,(2,-2),lw=2)
def s_ko(i):
    def f(v):
        court(v,700,moon=(80,50,34)); o=Pen(v); o.part(o.ell(188,FL+7,48,9),'#4a1a24','#2a0e18',(0,3)); r=random.Random(6)
        for q in range(12): a=math.pi*2*q/12; o.stroke('#4a1a24',(188+math.cos(a)*44,FL+7+math.sin(a)*8),(188+math.cos(a)*(60+r.randrange(20)),FL+7+math.sin(a)*(12+r.randrange(6))),1.6)
        foe(v,196,FL+12,.9,'fall',-84,eyes=False); s=math.sin(i*.9)*(10-i*.8) if i<11 else 0; hoop(v,232,58,1.35,12+s*.4 if i<9 else 5,2.2 if i<10 else .6,board=False)
        for q in range(5): t=(i*3+q*13)%40; o.part(o.ell(188+q*9+math.sin(t*.3+q)*3,FL-t*1.2,max(.8,4-t*.09)),'#6a5470' if q%2 else '#8a7088',line=False)
        P=D(a=s*1.2,h=-s*.6-4,near=(-6-s,-14-s),far=(12-s,-6-s),fa=(174-s*.4,184-s*.3),al=(15,17),ear=.2,face='smirk',wig=s,order=('legs','body','head','fa','na')) 
        if i<9: figure(P,v,(204+s*.8,122),1.35,g=False)
        else: y=[132,FL-15,FL-19][min(i-9,2)]; figure(X.SQUAT[1] if i==10 else X.IDLE[i%5],v,(190,y+5),1.35,g=False); i==10 and dust(v,190,FL+8,0,7,1.0)
        by=[60,96,130,FL-4,122,104,100,108,128,FL-4,132,124,130,FL-4,142,FL-4][min(i,15)]; ball(Pen(v).at(150-min(i,13)*8,by+6,0,1.35),0,0,5.2,-i*35,.75 if by==FL-4 else 1)
        if i>1: z=[3.4,1.9,1.45,1.6][min(i-2,3)] if i<6 else 1.6; ko(v,18-(z-1.6)*30,52-(z-1.6)*22,z,'#ffffff' if i in(2,3) else '#ffd84a')
        bars(v,14)
    return f
for t,i in ((4,0),(3,1),(2,2),(3,3),(4,4),(4,5),(6,6)): shot(t,s_drop(i))
for i in range(6): shot(3,s_star(i))
for i,t in enumerate((3,3,3,10,3,3,3,3,4,14)): shot(t,s_eyes(i))
for i in range(4): shot(5,s_wide(i))
for i in range(16): shot(3,s_run(i))
for i in range(16): shot(2,s_cross(i%8))
for i in range(6): shot(4,s_spin(i))
for i,t in enumerate((3,2,3,4,5)): shot(t,s_plant(i))
for i,t in enumerate((3,3,3,3,4,5,6,8,10,12)): shot(t,s_leap(i))
for i,t in enumerate((3,4,8)): shot(t,s_fear(i))
for i in range(8): shot(3,s_grip(i))
for i,t in enumerate((6,2,2)): shot(t,s_slam(i))
for i,t in enumerate((3,3,3,4)): shot(t,s_hit(i))
for i in range(9): shot(3,s_boom(i))
for i,t in enumerate((4,4,3,3,4,5,5,5,5,4,4,6,6,6,6,20)): shot(t,s_ko(i))
def scene(): return [(f,t) for f,t in SH]
if __name__=='__main__': import cine; cine.main({'Chris':lambda:cine.wrap(scene())})
