"""Kanye West - ULTRALIGHT BEAM. Light from above: startup, flash, charge + lift, close-up, column, win pose."""
import math, os, sys, json
from fighters import *
from supers import star
import heads
N='Kanye'; J=F[N]; W0,H0,TOP=300,178,-104          # canvas; TOP is the highest row drawn
AMB,GLD,PAL,WHT,DIM=c('#b4620a'),c('#ffc02e'),c('#fff0a0'),c('#ffffff'),c('#3a1c06')
EYES=set()
def khead(v,dx,dy,glow):
    rows,p=getattr(heads,'KANYE'); p=dict(p)
    v.part(poly((CX-5+dx,28+dy),(CX+5+dx,28+dy),(CX+6+dx,32+dy),(CX-6+dx,32+dy)),c(J['skinS']),None)
    v.art(CX-10+dx,8+dy,rows,p)
    if glow: v.dots([(CX-10+dx+i,8+dy+11+j) for i in (5,6,7,8,12,13,14,15) for j in (0,)]+[(CX-10+dx+i,8+dy+12) for i in (6,7,13,14)],WHT); v.dots([(CX-10+dx+i,8+dy+12) for i in (5,8,12,15)],GLD)
def micro(v,x,y,up=False):
    s=-1 if up else 1
    v.part(cap((x,y),(x-3,y+6*s),1.4),c('#3c3c46'),None); v.part(ell(x-4,y+9*s,3,3),c('#f2c12e'),c('#a8760f'),(1,-1)); v.dots([(x-5,y+9*s-2)],c('#fff3a8'))
def body(v,L,R,lift=0,glow=False,hd=0,mic=True,spread=0,dangle=False):
    """L/R = (elbow, hand) of the near and far arm; lift raises the whole figure off the ground"""
    t=Cv(W,H); sl=(CX-12,36); sr=(CX+10,36)
    sleeve(t,sr,R[0],R[1],J); fist(t,R[1][0],R[1][1],J)
    if dangle:     # legs hang while he floats: knees soft, toes down
        for x0,k,x1,far in ((CX+4,(CX+8,58),CX+6,1),(CX-5,(CX-6,59),CX-9,0)):
            t.part(poly((x1-3,68),(x1+3,67),(x1+7,74),(x1+3,77),(x1-2,73)),c(J['shoe']),c(J['shoeS']),(2,-1)); t.part(cap((x0,52),k,5.2,4.4)|cap(k,(x1,67),4.2,3.4),c(J['leg']),c(J['legS']),(3,-1))
    else: legs(t,J,N,spread)
    torso(t,J,N,0); khead(t,0,hd,glow); sleeve(t,sl,L[0],L[1],J)
    if mic: micro(t,L[1][0],L[1][1]+1)
    fist(t,L[1][0],L[1][1],J); t.outer()
    for (x,y),p in t.p.items(): v.p[(x,y-lift)]=p
def gold(v):
    for q,p in list(v.p.items()):
        if p==K or p in (WHT,GLD,PAL,AMB): continue
        l=(p[0]*3+p[1]*6+p[2])/10; v.p[q]=AMB if l<48 else GLD if l<120 else PAL
def shaft(v,x,w,bot=71,under=True,cols=(AMB,GLD,PAL)):
    """flat banded light shaft from the top of the screen; drawn behind whatever is there already"""
    for i in range(-w,w+1):
        d=abs(i)/(w or 1); col=cols[0] if d>.72 and w>1 else cols[1] if d>.4 and w>0 else cols[2]
        for y in range(TOP,bot+1):
            if not under or (x+i,y) not in v.p: v.p[(x+i,y)]=col
def motes(v,i,n,x0=CX-30,x1=CX+34):
    for k in range(n):
        x=x0+(k*37+11)%(x1-x0); y=70-((k*23+i*9)%120); s=1+(k%3==0)
        v.dots([(x+a,y+b) for a in range(s) for b in range(s) if (x+a,y+b) not in v.p or v.p[(x+a,y+b)] in (AMB,DIM)],WHT if k%2 else GLD)
TX=CX+118                                            # where the column lands
def column(v,i,h=1.0):
    w=round(25*h); g=71
    for x in range(TX-w,TX+w+1):
        d=abs(x-TX)
        col=AMB if d>w-max(1,round(4*h)) else GLD if d>w-max(2,round(10*h)) else PAL if d>w-max(3,round(14*h)) else WHT
        for y in range(TOP,g+1): v.p[(x,y)]=col
    for k in range(-1,3):                               # lighter pulses fall down the column
        y0=TOP+((i*22+k*58)%176); 
        for x in range(TX-w+max(2,round(10*h)),TX+w-max(2,round(10*h))+1):
            for y in range(y0,y0+5):
                if TOP<=y<=g: v.p[(x,y)]=PAL if (y-y0) in(0,4) else GLD
    for s in (-1,1):                                    # splash, redrawn every drawing
        for j in range(5):
            L=(42-j*6)*h+((i*7+j*5)%7); a=math.radians(8+j*15+((i+j)%3)*5); bx=TX+s*(w-3-j*3)
            v.dots(poly((bx-4*s,g+1),(bx+s*L*math.cos(a),g-L*math.sin(a)*.8),(bx+5*s,g+1)) if s>0 else poly((bx-5,g+1),(bx-L*math.cos(a),g-L*math.sin(a)*.8),(bx+4,g+1)),(AMB,GLD,PAL)[j%3])
    v.dots([q for q in ell(TX,g+1,w+9*h,7*h+1) if q[1]<=g+1],PAL); v.dots([q for q in ell(TX,g+1,w+2*h,4*h+1) if q[1]<=g+1],WHT)
def closeup(v,i):
    """full-screen art: four flat colours, rays turning behind his head, eyes lighting up"""
    ox,oy=150-37,-16; X0,X1=37-150,37+150
    for y in range(TOP,TOP+H0):
        for x in range(X0,X1):
            a=math.atan2(y-oy,x-37); r=math.hypot(x-37,y-oy); k=(a+i*.09)/(2*math.pi)*16
            f=k-math.floor(k); v.p[(x,y)]=(PAL if f<.16 else GLD if f<.42 else AMB if f<.6 else DIM) if r>64+3*(i%2) else (WHT if r<58 else PAL)
    push=1+i*.012; P=lambda x,y:(37+x*push,oy+y*push); E=lambda x,y,rx,ry:ell(*P(x,y),rx*push,ry*push)
    sh=poly(P(-96,96),P(-84,66),P(-34,50),P(-17,36),P(19,36),P(36,50),P(88,66),P(102,96)); hd=E(0,-4,33,40)|E(3,18,25,25)|E(-32,4,6,10); sil=sh|hd|poly(P(-18,20),P(20,20),P(22,50),P(-20,50))
    for q in sil:
        if TOP<=q[1]<TOP+H0: v.p[q]=K
    for d,col in ((3,AMB),(1,GLD)):                       # rim light on the silhouette's edge
        for (x,y) in sil:
            if (x,y-d) not in sil or (x+d,y) not in sil or (x-d,y) not in sil:
                if TOP<=y<TOP+H0 and y<oy+60*push: v.p[(x,y)]=col
    face=E(5,2,24,30)&hd
    v.dots([q for q in face if q[1]>oy-14*push and q not in E(-3,0,24,33)],DIM)                          # light catching one cheek
    v.dots([q for q in E(4,30,13,8)-E(4,28,9,4) if q in sil],DIM)                                          # goatee
    v.dots(poly(P(-3,33),P(13,33),P(11,36),P(-1,36)),AMB)
    o=min(1,max(0,(i-2)/3))
    for ex in (-9,17):
        v.dots(poly(P(ex-10,-7),P(ex+9,-5),P(ex+9,-2),P(ex-10,-4)),DIM)
        if o: v.dots(poly(P(ex-8,1),P(ex+7,1),P(ex+6,1+6*o),P(ex-7,1+5*o)),WHT)
        if o==1: v.dots([q for q in poly(P(ex-26-i,3),P(ex,2),P(ex+26+i,3),P(ex,5))],WHT); v.dots([q for q in poly(P(ex-1,3),P(ex,-12-i),P(ex+1,3),P(ex,17+i))],WHT)
def ultralight():
    """list of (draw function, ticks); nothing is drawn until a function is called"""
    fr=[]
    def add(t,fn): fr.append((fn,t))
    idleL,idleR=((CX-17,43),(CX-14,51)),((CX+16,44),(CX+15,50)); openL,openR=((CX-20,42),(CX-27,33)),((CX+18,42),(CX+26,33)); upL,upR=((CX-19,38),(CX-22,22)),((CX+17,38),(CX+21,22)); call=((CX-1,33),(CX+16,21))
    add(4,lambda v:body(v,idleL,idleR)); add(4,lambda v:body(v,((CX-18,45),(CX-20,51)),((CX+16,45),(CX+20,50)),hd=1,mic=False)); add(16,lambda v:body(v,openL,openR,hd=-1,mic=False))
    for r,rot,cols in ((27,0,(GLD,)),(25,.25,(AMB,WHT)),(18,.7,(GLD,WHT,AMB)),(11,1.2,(WHT,GLD)),(5,1.8,(WHT,))):
        def fl(v,r=r,rot=rot,cols=cols): body(v,openL,openR,hd=-1,mic=False); [star(v,CX,20,r-3*k,rot-.3*k,q,r<8) for k,q in enumerate(cols)]
        add(3,fl)
    beams=[(CX-2,2),(CX+22,1),(CX-26,1),(CX+10,3),(CX-14,2),(CX+34,2)]
    for i in range(10):
        def ch(v,i=i):
            L=min(15,i*2); body(v,openL if i<4 else upL,openR if i<4 else upR,lift=L,glow=i>=3,hd=-1,mic=False,dangle=i>=2)
            if i%2 and i>2: gold(v)
            if i>5: shaft(v,CX,12+(i-6)*4)
            for x,w in beams[:1+i*6//10]: shaft(v,x,w)
            motes(v,i,4+i*2)
        add(6,ch)
    for i in range(10): add(9,lambda v,i=i:closeup(v,i))
    cast=lambda v,i=0:(body(v,call,upR if i%2 else ((CX+18,42),(CX+24,30)),lift=12,glow=True,hd=0,mic=False,dangle=True))
    for w in (1,5,14): add(2,lambda v,w=w:(cast(v),shaft(v,TX,w,under=False)))
    for i in range(14): add(4,lambda v,i=i:(cast(v),shaft(v,CX,9+(i%2)*2),motes(v,i,9),column(v,i)))
    for i,h in enumerate((.6,.32,.12)): add(3,lambda v,i=i,h=h:(cast(v),shaft(v,CX,5-2*i),column(v,i,h)))
    add(6,lambda v:body(v,openL,openR,lift=5,glow=True,dangle=True,mic=False)); add(4,lambda v:body(v,((CX-18,45),(CX-20,51)),((CX+16,45),(CX+20,50)),hd=1,mic=False))
    for i in range(6): add(9,lambda v,i=i:(body(v,((CX-15,26),(CX-13,8)),idleR,hd=-1,glow=i<2,mic=False),motes(v,i,8-i)))
    return fr
def render(a):
    i,path=a; v=Cv(W0,H0); ultralight()[i][0](v); from export import save,png
    for q in [q for q in v.p if not(TOP<=q[1]<=71)]: del v.p[q]
    png(path,W0,H0-2,lambda x,y:((*q,255) if (q:=v.p.get((x+37-W0//2,y+TOP))) else (0,0,0,0)))
    k=2; BGc=(70,74,88); out=[]
    for Y in range(H0-2):
        r=[]
        for X in range(W0): r+=[v.p.get((X+37-W0//2,Y+TOP)) or BGc]*k
        out+=r*k
    return out
if __name__=='__main__':
    from multiprocessing import Pool; from export import gif; from px import png
    HERE=os.path.dirname(os.path.abspath(__file__)); d=os.path.join(HERE,'out','Kanye'); T=[t for _,t in ultralight()]
    with Pool(4) as P: pics=P.map(render,[(i,os.path.join(d,f'ultralight_{i:02}.png')) for i in range(len(T))],2)
    json.dump({'ultralight':[[f'ultralight_{i:02}.png',t] for i,t in enumerate(T)]},open(os.path.join(d,'ultralight.json'),'w'),indent=1)
    gif(os.path.join(HERE,'out','ultralight_beam.gif'),W0*2,(H0-2)*2,list(zip(pics,T)))
    pick=[2,4,9,13,17,20,24,27,30,34,43,49]; w,h=W0*2,(H0-2)*2; per=4
    png(os.path.join(HERE,'out','ultralight_sheet.png'),w*per//2,h*3//2,lambda x,y:(*pics[pick[(y*2//h)*per+x*2//w]][(y*2%h)*w+(x*2%w)],255)); print(len(T),'drawings',sum(T),'ticks')
