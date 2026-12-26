"""Steve Jobs - IBEAM. A full super built with the timing recipe measured from the game:
startup -> flash -> charge -> ball / blob / stretch (2t each) -> beam (4t frames) -> thin out -> recover."""
import math
from fighters import *
N='Steve Jobs'; J=F[N]; OUT,MID,CORE=c('#0a5fd0'),c('#8fe4ff'),c('#ffffff')
RAIN=[c(x) for x in ('#5fc34a','#ffd42e','#ff9a2a','#ef4444','#a24fc4','#2f9be8')]
def body(v,front,rear=None,lean=0,hd=0,td=0,spread=2,phone=None,over=True):
    """front/rear = (elbow, hand)"""
    L=(CX-11+lean,37+td); R=(CX+10+lean,37+td); legs(v,J,N,spread)
    if rear: sleeve(v,R,rear[0],rear[1],J); fist(v,*rear[1],J)
    torso(v,J,N,td,lean); head(v,J,N,lean,hd)
    sleeve(v,L,front[0],front[1],J)
    if phone: prop(v,N,front[1][0]+1,front[1][1]-1,J)
    fist(v,*front[1],J)
def tint(v,ramp):
    for q,p in list(v.p.items()):
        if p==K: continue
        l=(p[0]*3+p[1]*6+p[2])/10; v.p[q]=ramp[0] if l<60 else ramp[1] if l<150 else ramp[2]
def ring(v,cx,cy,r,col,w=1.0):
    v.dots([(x,y) for x in range(int(cx-r)-2,int(cx+r)+3) for y in range(int(cy-r)-2,int(cy+r)+3) if abs(math.hypot(x+.5-cx,y+.5-cy)-r)<=w/2+.2],col)
def star(v,cx,cy,r,rot,col,fill=False):
    p=[(cx+(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5-math.pi/2),cy+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5-math.pi/2)) for i in range(10)]
    if fill: v.dots(poly(*p),col)
    else:
        for a,b in zip(p,p[1:]+p[:1]): v.dots([(x+i,y+j) for x,y in line(a,b) for i in(0,1) for j in(0,1)],col)
def ball(v,cx,cy,r,ry=None):
    ry=ry or r
    for k,col in ((1,OUT),(.78,MID),(.52,CORE)): v.dots(ell(cx,cy,r*k,ry*k),col)
    v.dots([q for q in ell(cx,cy,r*.4,ry*.4)],RAIN[5])
HX,HY=CX+27,41
def beam(v,i,h=1.0,end=345):
    x0=HX+5; n=round(17*h)
    for x in range(x0,end):
        for y in range(HY-n,HY+n+1):
            d=abs(y-HY); 
            if d>n-max(1,round(3*h)): col=OUT
            elif d>n-max(2,round(6*h)): col=MID
            else:
                k=n-max(2,round(6*h)); col=RAIN[min(5,int((y-(HY-k))*6/(2*k+1)))] if k>=3 else CORE
            v.p[(x,y)]=col
    # splash crown at the muzzle: same three flat colours, redrawn every frame so it flickers
    for s in (-1,1):
        for j in range(4):
            L=(30-j*6)*h+((i*7+j*5)%6); a=math.radians(28+j*17+((i+j)%3)*4); tip=(x0+L*math.cos(a)*.9,HY+s*(n*.75+L*math.sin(a)*.75)); base=(x0+2,HY+s*(n*.2+j*2))
            v.dots(poly((base[0]-5,base[1]-3*s),tip,(base[0]+5,base[1]+4*s)),OUT if j%2==0 else MID)
    v.dots(ell(x0+3,HY,6*h+2,n+3),OUT); v.dots(ell(x0+4,HY,5*h+1.5,n+1),MID); v.dots(ell(x0+6,HY,5*h+1,max(2,n-3)),CORE)
def ibeam():
    fr=[]
    def add(t,fn,outer=True,after=None):
        v=Cv(300,100); fn(v)
        if outer: v.outer()
        if after: after(v)
        fr.append((v,t))
    down=((CX-16,43),(CX-10,50)); g=((CX+15,45),(CX+16,40)); up=((CX-4,30),(CX+21,16)); aim=((CX+8,43),(HX-3,HY+2)); aimR=((CX+20,46),(HX-4,HY+5))
    add(4,lambda v:body(v,down,g,-2,1,1)); add(4,lambda v:body(v,((CX-18,45),(CX-9,51)),g,-3,2,1))
    def sm(v): body(v,((CX+2,40),(CX+15,28)),None,1); m=poly((CX-9,48),(CX+9,41),(CX+20,17),(CX+27,20),(CX+17,44),(CX-6,55)); v.part(m,c('#3e3e48'),None)
    add(2,sm); add(15,lambda v:body(v,up,((CX+15,46),(CX+9,51)),0,0,0,phone=True))
    P=(CX+22,7)
    for i,(r,rot,cols) in enumerate([(26,0,(RAIN[5],)),(24,.25,(RAIN[3],CORE)),(18,.7,(RAIN[1],CORE,RAIN[5])),(11,1.2,(CORE,RAIN[5])),(5,1.8,(RAIN[5],))]):
        add(3,lambda v:body(v,up,((CX+15,46),(CX+9,51)),0,0,0,phone=True),after=lambda v:[star(v,P[0],P[1],r-3*k,rot-.3*k,col,r<8) for k,col in enumerate(cols)])
    for i in range(6):   # charge: body goes to a three-tone energy ramp, rings collapse into the phone
        def ch(v,i=i): body(v,aim,aimR,2,1,1,3,phone=True); tint(v,(c('#07305f'),c('#1f8fe6'),c('#c4f3ff'))) if i%2 else None
        def fx(v,i=i): [ring(v,HX+1,HY-5,r-(i%3)*5,col) for r,col in ((26,OUT),(18,MID))]; ball(v,HX+1,HY-5,3+i)
        add(4,ch,after=fx)
    lunge=lambda v:body(v,aim,aimR,5,2,2,4)
    add(2,lunge,after=lambda v:ball(v,HX+8,HY-2,17)); add(2,lunge,after=lambda v:ball(v,HX+17,HY,27,17)); add(2,lunge,after=lambda v:ball(v,HX+45,HY,52,17))
    for i in range(10): add(4,lunge,after=lambda v,i=i:beam(v,i))
    for i,h in enumerate((.65,.35,.14)): add(3,lunge,after=lambda v,i=i,h=h:beam(v,i,h))
    add(10,lunge); add(8,lambda v:body(v,down,g,1,0,0))
    return fr
