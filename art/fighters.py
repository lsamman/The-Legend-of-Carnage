import math, base64, json, sys, os
from px import *; import heads
W,H,G=84,74,70      # canvas and ground line; the sprite pivot is bottom centre, like the game's
CX=36
# idle: 5 drawings x 9 ticks (as Obama/Biden). (head dy, torso dy, hand dy)
IDLE=[(0,0,0),(0,0,-1),(-1,-1,-1),(-1,-1,0),(0,0,1)]; IDLE_T=[9]*5
PUNCH_T=[5,2,2,2,10]   # wind-up, smear (hit), hold, hold, recovery: the game's basic punch
def c(s): return rgb(s)
F={
 'Kanye':dict(head='KANYE',top='#20242e',topS='#0f1118',topH='#3a4152',leg='#33333b',legS='#1b1b21',shoe='#c9b48c',shoeS='#8d7a56',sole='#efe6cf',skin='#8a5836',skinS='#56321c'),
 'Steve Jobs':dict(head='JOBS',top='#24242a',topS='#121215',topH='#3e3e48',leg='#4c74b0',legS='#2c4878',shoe='#9a9a9e',shoeS='#66666c',sole='#f0f0f0',skin='#efb891',skinS='#a87355'),
 'RFK':dict(head='RFK',top='#1f2c52',topS='#111a35',topH='#3a4d85',leg='#1f2c52',legS='#111a35',shoe='#3b2417',shoeS='#20120b',sole='#20120b',skin='#d98f63',skinS='#94553a'),
 'Hank Hill':dict(head='HANK',top='#f2f2ee',topS='#b4b6bd',topH=None,leg='#5673ab',legS='#374c78',shoe='#a4692f',shoeS='#6b4019',sole='#3a220d',skin='#f0b48c',skinS='#b0714f'),
 'FS Martin Genius':dict(head='MARTIN',top='#1d1b22',topS='#0d0c10',topH='#34313d',leg='#2b2b33',legS='#17171c',shoe='#26262b',shoeS='#121215',sole='#8a8a92',skin='#e39a72',skinS='#99543c'),
 'Chris':dict(head='CHRIS',top='#a9acb3',topS='#6f727b',topH='#cfd2d8',leg='#7fc4b4',legS='#4c8a80',shoe='#c23b34',shoeS='#7d1f1c',sole='#f4efe2',skin='#b8803f',skinS='#7a4f22'),
}
def fist(v,x,y,f,r=3.1):
    m=ell(x,y,r,r); v.part(m,c(f['skin']),c(f['skinS']),(1,-1)); v.dots([(int(x)+1,int(y)-1),(int(x)+1,int(y)+1)],c(f['skinS']))
def sleeve(v,sh,el,ha,f,short=False,w=3.6):
    up=cap(sh,el,w+.5,w-.2); lo=cap(el,ha,w-.4,w-1.0)
    if short:
        v.part(lo|cap(sh,el,w-.5,w-.8),c(f['skin']),c(f['skinS']),(1,-1)); mid=(sh[0]+(el[0]-sh[0])*.62,sh[1]+(el[1]-sh[1])*.62)
        v.part(cap(sh,mid,w+.6,w+.5),c(f['top']),c(f['topS']),(1,-1))
    else:
        v.part(up|lo,c(f['top']),c(f['topS']),(2,-1),c(f['topH']) if f['topH'] else None,(-3,2))
        ex,ey=int(el[0]),int(el[1]); v.dots([(ex-1,ey-1),(ex,ey)],K)
def shoe(v,x,y,f,n=15):
    m=poly((x,y),(x+7,y),(x+n,y+3),(x+n,y+5),(x-1,y+5),(x-1,y+2)); v.part(m,c(f['shoe']),c(f['shoeS']),(3,-1))
    v.dots([(i,y+4) for i in range(int(x)-1,int(x)+n) if (i,y+4) in m],c(f['sole']))
STANCE={'Kanye':0,'Steve Jobs':-3,'RFK':4,'Hank Hill':-1,'FS Martin Genius':2,'Chris':-4}
def legs(v,f,name,spread=None):
    # knees slack, feet planted; each fighter has their own stance width
    s=STANCE[name] if spread is None else spread; kb=min(3,max(0,s)); F0=G-4
    b=poly((CX-9,50),(CX+2,50),(CX+1-kb//2,58),(CX-3-s,F0),(CX-14-s,F0),(CX-11-kb,57)); a=poly((CX-1,50),(CX+10,50),(CX+12+kb,57),(CX+16+s,F0),(CX+5+s,F0),(CX+1+kb//2,58))
    shoe(v,CX+5+s,G-5,f); v.part(a,c(f['leg']),c(f['legS']),(3,-1)); shoe(v,CX-15-s,G-5,f); v.part(b,c(f['leg']),c(f['legS']),(3,-1))
    v.dots([(CX-6-kb,57),(CX-5-kb,58),(CX-4-kb,58),(CX+6+kb,57),(CX+7+kb,58),(CX+8+kb,58)],c(f['legS']))
    if name=='RFK':
        for x0,x1 in ((CX-7,CX-10-s),(CX-3,CX-6-s),(CX+3,CX+9+s),(CX+7,CX+13+s)): v.dots([q for i,q in enumerate(line((x0,52),(x1,F0-1))) if q in a|b and i%3 and v.p[q]!=K],c('#41568f'))
    if name=='Chris':
        for x in (CX-14-s,CX+5+s): v.part(poly((x-1,F0-5),(x+12,F0-5),(x+12,F0-1),(x-1,F0-1)),c('#c9ebdf'),c('#8cc0b4'),(2,-1))
        v.dots(line((CX-8,55),(CX-5,54))+line((CX+5,56),(CX+9,55)),c('#d3f1e8'))
    if name=='FS Martin Genius': # wallet chain
        v.dots([(CX-9,53),(CX-10,55),(CX-9,57),(CX-7,58),(CX-5,57),(CX-4,55)],c('#c8c8d2'))
def torso(v,f,name,dy,lean=0):
    t=poly((CX-10+lean,31+dy),(CX+8+lean,31+dy),(CX+12+lean,35+dy),(CX+10,52),(CX-9,52),(CX-13+lean,35+dy)); X=CX+lean
    if name=='Chris': t=poly((CX-7+lean,31+dy),(CX+7+lean,31+dy),(CX+11+lean,37+dy),(CX+11,52),(CX-11,52),(CX-11+lean,37+dy))
    v.part(t,c(f['top']),c(f['topS']),(4,-1),c(f['topH']) if f['topH'] else None,(-3,2)); on=lambda pts:[q for q in pts if q in t]
    if name=='Kanye':
        tee=poly((X-2,31+dy),(X+7,31+dy),(X+6,42+dy),(X+7,51),(X-1,51),(X-3,40+dy)); v.part(tee&t,c('#b9bdc2'),c('#7f858d'),(3,-1))
        v.dots([q for y in range(5) for q in on([(x,31+dy+y) for x in range(X+y//2,X+6-y//2)])],c(f['skinS']))
        v.part(poly((X+1,38+dy),(X+7,38+dy),(X+7,41+dy),(X+1,41+dy)),c('#1a1420'),None); v.dots([(X+2,38+dy),(X+5,38+dy)],c('#8f7bd0'))   # shades hooked on the V
        v.dots(on(line((X-4,33+dy),(X-6,40+dy))+line((X-6,40+dy),(X-4,42+dy))),c('#59637c'))
    elif name=='Steve Jobs':
        v.part(poly((X-6,28+dy),(X+7,28+dy),(X+7,32+dy),(X-6,32+dy)),c('#2d2d34'),c('#121215'),(3,-1),c('#4a4a56'),(0,2)); v.dots(on(line((X-4,46+dy),(X+1,47+dy))+line((X+6,38+dy),(X+4,43+dy))),c('#0a0a0c'))
        v.dots(on([(x,51) for x in range(CX-9,CX+10)]),c('#15151a'))
    elif name=='RFK':
        for x in (X-10,X-7,X+8): v.dots([(x,y+dy) for y in range(33,51) if (x,y+dy) in t and y%4 and v.p[(x,y+dy)] in (c(f['top']),c(f['topS']),c(f['topH']))],c('#41568f'))
        sh=poly((X-5,30+dy),(X+7,30+dy),(X+5,36+dy),(X+2,45+dy),(X,45+dy),(X-3,37+dy)); v.part(sh,c('#f4f4f6'),c('#b9bccb'),(2,-1))      # shirt V
        tie=poly((X-1,31+dy),(X+3,31+dy),(X+3,34+dy),(X+4,41+dy),(X+1,45+dy),(X-1,41+dy),(X-0,34+dy)); v.part(tie,c('#2f3c78'),c('#1a234a'),(1,-1)); v.dots([(X+1,38+dy),(X+2,39+dy)],c('#e8932c'))
        v.dots(line((X-6,31+dy),(X-7,37+dy))+line((X-7,37+dy),(X-1,46+dy))+line((X+8,32+dy),(X+8,37+dy))+line((X+8,37+dy),(X+3,46+dy)),K); v.dots([(X+1,48+dy)],c('#c8a24a')); v.dots([(X-9,38+dy),(X-8,38+dy),(X-9,37+dy)],c('#f4f4f6'))
    elif name=='Hank Hill':
        v.dots(on([(x,50) for x in range(CX-9,CX+11)]+[(x,51) for x in range(CX-9,CX+11)]),c('#6b4019')); v.dots([(CX+2,50),(CX+3,50),(CX+2,51),(CX+3,51)],c('#e2c25a')); v.dots(on([(x,49) for x in range(CX-9,CX+11)]),K)
        v.dots(on(line((X-3,31+dy),(X+1,33+dy))+line((X+1,33+dy),(X+5,31+dy))),c('#8f929c')); v.dots(on(line((CX-5,46+dy),(CX-1,48))+line((CX+6,45+dy),(CX+8,47))),c('#8f929c'))
    elif name=='FS Martin Genius':
        ink=c('#b9b6c6'); v.dots(on([(X-5,37+dy),(X-5,38+dy),(X-4,39+dy),(X-3,38+dy),(X-3,37+dy),(X-2,40+dy),(X-1,39+dy),(X,38+dy),(X+1,39+dy),(X+1,40+dy),(X+3,37+dy),(X+3,38+dy),(X+4,39+dy),(X+5,38+dy),(X+6,37+dy),(X+6,38+dy),(X-6,36+dy),(X+7,36+dy)]),ink)
        for i,h in enumerate((3,5,2,6,4,3,5,2)): v.dots(on([(X-5+i+(i//3),47+dy-k) for k in range(h)]),c('#77738a'))
    elif name=='Chris':
        v.part(poly((X-7,30+dy),(X+7,30+dy),(X+7,33+dy),(X-7,33+dy)),c('#c3c6cd'),c('#7d8089'),(2,-1)); v.dots([(x,31+dy) for x in range(X-6,X+7,2)],c('#7d8089')); v.dots(on([(x,51) for x in range(CX-10,CX+11,2)]+[(x,50) for x in range(CX-10,CX+11,2)]),c('#6f727b')); v.dots(on([(x,49) for x in range(CX-11,CX+12)]),K)
def prop(v,name,x,y,f,k=0):
    x,y=int(x),int(y)
    if name=='Kanye':       # gold microphone
        v.part(cap((x,y),(x+3,y-5),1.4),c('#3c3c46'),None); v.part(ell(x+4.5,y-8,3,3),c('#f2c12e'),c('#a8760f'),(1,-1)); v.dots([(x+5,y-10),(x+6,y-9)],c('#fff3a8'))
    elif name=='Steve Jobs': # iPhone 3G, screen lit
        v.part(poly((x-3,y-13),(x+4,y-13),(x+4,y-1),(x-3,y-1)),c('#1a1a1f'),None,hi=c('#8d939e'),hs=(-6,0)); v.dots([(i,j) for i in range(x-2,x+3) for j in range(y-11,y-4)],c('#7fe3ff')); v.dots([(x-1,y-10),(x+1,y-10),(x-1,y-8),(x+1,y-8),(x-1,y-6),(x+1,y-6)],c('#ffffff')); v.dots([(x,y-3)],c('#c9cdd6'))
    elif name=='RFK':       # lightsaber
        a=(x+1,y-4); b=(x+9,y-31+k); v.dots([],K); v.part(cap(a,b,2.3),c('#17c44a'),None,line=False); v.dots([q for q in cap(a,b,1.1)],c('#d9ffe0')); v.part(cap((x-1,y+2),(x+1,y-4),1.6),c('#b7bcc6'),c('#6d7280'),(1,0)); v.dots([(x,y)],c('#e03030'))
    elif name=='Hank Hill':  # beer can
        v.part(poly((x-2,y-8),(x+4,y-8),(x+4,y+1),(x-2,y+1)),c('#e6d44a'),c('#a08a1c'),(1,0)); v.dots([(i,y-4) for i in range(x-2,x+4)]+[(i,y-3) for i in range(x-2,x+4)],c('#4a2a6a')); v.dots([(i,y-8) for i in range(x-1,x+3)],c('#e8e8ec'))
    elif name=='FS Martin Genius': # Zuck Tears USB stick
        v.part(poly((x-2,y-8),(x+3,y-8),(x+3,y-1),(x-2,y-1)),c('#2a2a33'),c('#15151a'),(1,0)); v.part(poly((x-1,y-12),(x+2,y-12),(x+2,y-8),(x-1,y-8)),c('#d6dae2'),c('#8c93a0'),(1,0)); v.dots([(x,y-11)],K); v.dots([(x,y-5),(x,y-4)],c('#49c8ff'))
def head(v,f,name,dx,dy):
    rows,p=getattr(heads,f['head']); x=CX-10+dx; 
    if name=='Chris': x=CX-10+dx
    if name not in('Steve Jobs','Chris'): v.part(poly((CX-5+dx,28+dy),(CX+5+dx,28+dy),(CX+6+dx,32+dy),(CX-6+dx,32+dy)),c(f['skinS']),None)
    v.art(x,8+dy,rows,p)
def draw(name,pose='idle',i=0):
    f=F[name]; v=Cv(W,H); short=name in('Hank Hill','FS Martin Genius')
    if pose=='idle':
        hd,td,ha=IDLE[i]; L=(CX-12,36+td); R=(CX+10,36+td)
        if name=='Chris':   # hands in pockets, unbothered
            sleeve(v,R,(CX+15,43+td),(CX+11,49),f); legs(v,f,name); torso(v,f,name,td); head(v,f,name,0,hd); sleeve(v,L,(CX-16,43+td),(CX-9,50),f)
            v.dots(line((CX-10,52),(CX-5,53)),K); v.dots(line((CX+7,53),(CX+12,52)),K)
        elif name=='Steve Jobs':
            legs(v,f,name); torso(v,f,name,td); h=(CX+21,36+ha); sleeve(v,R,(CX+15,44+td),h,f); prop(v,name,h[0]+1,h[1]-1,f); fist(v,h[0],h[1],f); head(v,f,name,0,hd); sleeve(v,L,(CX-16,43+td),(CX-14,50+ha),f); fist(v,CX-13,53+ha,f)
        elif name=='RFK':
            legs(v,f,name); torso(v,f,name,td); h=(CX+20,42+ha); sleeve(v,R,(CX+14,44+td),h,f); prop(v,name,h[0],h[1],f); fist(v,h[0],h[1],f); head(v,f,name,0,hd); sleeve(v,L,(CX-17,43+td),(CX-13,49+ha),f); fist(v,CX-11,51+ha,f)
        elif name=='Kanye':   # mic held low so the shades on his collar stay visible
            sleeve(v,R,(CX+16,44+td),(CX+15,50+ha),f); fist(v,CX+16,53+ha,f); legs(v,f,name); torso(v,f,name,td); head(v,f,name,0,hd); h=(CX-14,51+ha); sleeve(v,L,(CX-17,43+td),h,f)
            x,y=h[0],h[1]+2; v.part(cap((x,y),(x-4,y+6),1.4),c('#3c3c46'),None); v.part(ell(x-5,y+9,3,3),c('#f2c12e'),c('#a8760f'),(1,-1)); v.dots([(x-6,y+7),(x-7,y+8)],c('#fff3a8')); fist(v,x,y,f)
        elif name=='Hank Hill':
            sleeve(v,R,(CX+15,44+td),(CX+15,51+ha),f,True); fist(v,CX+15,54+ha,f); v.dots([(CX+13,50+ha),(CX+14,50+ha),(CX+15,50+ha),(CX+16,50+ha)],c('#2a2a30')); legs(v,f,name); torso(v,f,name,td); head(v,f,name,0,hd); h=(CX-2,43+ha); sleeve(v,L,(CX-14,46+td),h,f,True); prop(v,name,h[0]+1,h[1]+1,f); fist(v,h[0],h[1]+1,f)
        else:
            legs(v,f,name); torso(v,f,name,td); h=(CX+20,33+ha); sleeve(v,R,(CX+16,43+td),h,f,True); prop(v,name,h[0]+1,h[1]-1,f); fist(v,h[0],h[1],f); head(v,f,name,0,hd); sleeve(v,L,(CX-16,44+td),(CX-14,51+ha),f,True); fist(v,CX-13,54+ha,f)
    else:
        lean=[-2,4,4,3,1][i]; hd=[1,2,2,1,0][i]; td=[1,1,1,1,0][i]; R=(CX+10+lean,37+td); L=(CX-11+lean,37+td); legs(v,f,name,max(3,STANCE[name]+2))
        guard=(CX+15+lean,41+td); sleeve(v,R,(CX+13+lean,45+td),guard,f,short); fist(v,guard[0],guard[1]-1,f); torso(v,f,name,td,lean); head(v,f,name,lean,hd)
        if i==0: sleeve(v,L,(CX-19,42),(CX-13,45),f,short); fist(v,CX-11,45,f,3.6)
        elif i==1: # smear: the arm becomes one stretched flat shape, the hitbox is live on this drawing
            sm=poly((L[0]-1,36),(CX+30,35),(CX+38,38),(CX+30,43),(L[0]+2,43)); v.part(sm,c(f['skin'] if short else f['top']) if name!='Steve Jobs' else c('#3e3e48'),None); v.part(ell(CX+35,39,5,4),c(f['skin']),c(f['skinS']),(1,-1))
        elif i in(2,3): e=(CX+18-2*(i-2),40); h=(CX+31-3*(i-2),39); sleeve(v,L,e,h,f,short); fist(v,h[0]+3,h[1],f,3.7)
        else: sleeve(v,L,(CX-10,47),(CX+2,45),f,short); fist(v,CX+5,44,f,3.4)
    if name=='RFK' and pose=='idle':
        glow=[q for q in v.p if v.p[q]==c('#17c44a')]; v.outer(); 
        for (x,y) in glow:      # energy blades glow instead of taking a black outline
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(x+d[0],y+d[1])
                if v.p.get(q)==K and q not in [] and y<36: v.p[q]=c('#0b7a2c')
    else: v.outer()
    return v
