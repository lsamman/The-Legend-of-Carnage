"""Flowery: his real Deltarune sprites, 1:1 and unrecoloured. Only 'walk' is new, and it keeps his real upper body.
Every frame is {(x,y):rgb} with x=0 between the feet and y=0 on the bottom row (up is negative)."""
import json, math, os, sys
import pngio
from px import cap, poly
HERE=os.path.dirname(os.path.abspath(__file__)); PX=os.path.join(HERE,'ref','flowery_px')
K,Y,y_,B,O,G,V,W=(0,0,0),(254,229,2),(255,240,111),(113,88,68),(223,115,50),(111,166,38),(115,106,60),(255,255,255)
def load(n,flip=False):
    w,h,b=pngio.read(os.path.join(PX,n+'.png')); p={(x,y):tuple(b[(y*w+x)*4:(y*w+x)*4+3]) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]}
    return {(-x,y):c for (x,y),c in p.items()} if flip else p
def anchor(p,cx=None,lift=0,rows=4):
    """stand it on y=0; x=0 is the middle of what touches the ground unless cx is given"""
    b=max(y for _,y in p)
    if cx is None: f=[x for x,y in p if y>b-rows]; cx=(min(f)+max(f))/2
    cx=round(cx); return {(x-cx,y-b-lift):c for (x,y),c in p.items()}
def mid(p): xs=[x for x,_ in p]; return (min(xs)+max(xs))/2
def turn(p,q=1):
    for _ in range(q): p={(-y,x):c for (x,y),c in p.items()}      # exact quarter turns only: no pixel is resampled
    return p
def jarona(i,flip,arm=0):
    """his own pixels out of the Jarona animation, without the tree and the blue after-images"""
    w,h,b=pngio.read(os.path.join(HERE,'ref','flowery_frames',f'battle_Jarona_{i:02d}.png')); his={Y,y_,B,O,G,V,(175,239,253)}
    p={(x,y):tuple(b[(y*w+x)*4:(y*w+x)*4+3]) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]}
    ox,oy=max((sum(1 for (x,y),c in p.items() if c in his and (x-a)%2==0 and (y-d)%2==0 and p.get((x+1,y+1))==c),a,d) for a in (0,1) for d in (0,1))[1:]
    p={((x-ox)//2,(y-oy)//2):c for (x,y),c in p.items() if (x-ox)%2==0 and (y-oy)%2==0 and c in his|{K,W}}
    seed=max((q for q,c in p.items() if c==Y),key=lambda q:-q[1]); s=[seed]; g={seed}      # everything joined to his hair
    while s:
        x,y=s.pop()
        for a in (-1,0,1):
            for d in (-1,0,1):
                q=(x+a,y+d)
                if q in p and q not in g: g.add(q); s.append(q)
    p={q:p[q] for q in g}; return {(-x,y):c for (x,y),c in p.items()} if flip else p
# ---- the one new animation -----------------------------------------------------------------------------------
CUT=37; HIP=(15.2,38)
def leg(hip,th,sh,ft):
    """one trouser leg + shoe in his style: 3 px of brown, black line, black shoe with an olive rim"""
    s=lambda p,a,l:(p[0]+l*math.sin(math.radians(a)),p[1]+l*math.cos(math.radians(a)))
    kn=s(hip,th,8.4); an=s(kn,sh,8.2); br=cap(hip,kn,2.5,2.1)|cap(kn,an,2.1,1.7); r=math.radians(ft)
    P=[(an[0]+a*math.cos(r)-b*math.sin(r),an[1]+a*math.sin(r)+b*math.cos(r)) for a,b in ((-2,-.5),(2,-.5),(3,1.2),(7.4,2.6),(7.4,4.4),(-2,4.4))]
    return br,poly(*P)
N4=((1,0),(-1,0),(0,1),(0,-1))
def put(o,br,sh):
    for x,y in sh:
        for a,b in N4:
            if (x+a,y+b) not in sh: o[(x+a,y+b)]=V
    for x,y in br:
        for a,b in N4:
            if (x+a,y+b) not in br: o[(x+a,y+b)]=K
    for q in sh: o[q]=K
    for q in br: o[q]=B
    for q in [q for q in br if (q[0]-1,q[1]) not in br]: o[q]=B
# (thigh, shin, foot) for the leading leg over half a stride; the other leg is half a cycle later. A saunter, not a march.
CYC=[(24,18,-16),(20,2,0),(8,-3,0),(-4,-10,0),(-15,-22,8),(-20,-42,34),(-2,-46,28),(18,-14,-4)]
def walk(i):
    up=load(f'battle_standing_idle_{(i//2)%5:02d}',True); x0=min(x for x,_ in up); up={(x-x0,y):c for (x,y),c in up.items()}
    bob=(0,1,0,-1)[i%4]; o={}
    cape={q:c for q,c in up.items() if q[1]>=36 and c in (K,V) and q[1]<46 and (q[0]<=9 or q[0]>=18)}
    for (x,y),c in cape.items(): o[(x,y+bob)]=c
    far,near=leg((HIP[0]+1.2,HIP[1]+bob),*CYC[(i+4)%8]),leg((HIP[0]-1,HIP[1]+bob),*CYC[i])
    put(o,*far); put(o,*near)
    for (x,y),c in up.items():
        if y<CUT or (y==CUT and c in (y_,V,W)): o[(x,y+bob)]=c
    for x in range(12,19): o[(x,CUT+bob)]=B
    o[(11,CUT+bob)]=K; o[(19,CUT+bob)]=K
    low=57; return {(x-15,y-low):c for (x,y),c in o.items() if y<=low}
# ---- which real sprite plays for which move ---------------------------------------------------------------------
A=anchor
def frames():
    I=[A(load(f'battle_idle_{i:02d}',True)) for i in range(5)]; run=[load(f'overworld_running_{i:02d}') for i in range(8)]
    pu=[load(f'overworld_powering_up_{i:02d}') for i in range(13)]; sk=[load(f'overworld_skateboarding_{i:02d}') for i in range(13)]
    co=[A(load(f'overworld_condescend_{i:02d}')) for i in range(7)]; ki=[load(f'battle_kiss_{i:02d}',True) for i in range(4)]
    hurt,fl,wo=load('battle_hurt_00',True),load('overworld_float_00',True),load('overworld_wounded_00'); kick,fist=jarona(1,False),jarona(14,True)
    lie=lambda p:A(turn(p,3),mid(turn(p,3))); bot=max(y for q in run for _,y in q)
    rn=[{(x-26,y-bot):c for (x,y),c in p.items()} for p in run]; board=[{(x-20,y-65):c for (x,y),c in p.items()} for p in sk]
    pc=[A(p,mid(p) if i<8 else 43) for i,p in enumerate(pu)]
    return {'idle':(I,[12]*5),'walk':([walk(i) for i in range(8)],[6]*8),'run':(rn,[4]*8),'dash':([board[i] for i in (0,2,4,6)],[2,4,6,10]),
     'squat':([pc[1],pc[0]],[1,2]),'jump':([pc[i] for i in (0,2,3,4,5,6)],[3,4,9,3,4,3]),'doublejump':([board[i] for i in (7,8,9,10,11,12)],[3,4,9,3,4,3]),
     'air':([A(pu[3],mid(pu[3])),A(pu[5],mid(pu[5])),A(ki[3],mid(ki[3])),A(fl,mid(fl))],[2]*4),'turn':([co[3]],[1]),
     'punch':([co[2],co[4],co[5],co[6],co[3]],[5,2,2,2,10]),'kick':([A(kick,18,6)],[8]),'flyingpunch':([A(fist,mid(fist),6)],[8]),'cape':([pc[i] for i in (7,8,9,10,11)],[4]*5),
     'hit':([A(hurt,mid(hurt),1)],[10]),'reel':([A(hurt,mid(hurt),1)],[10]),'fall':([A(turn(hurt,3),mid(turn(hurt,3)),4)],[4]),'kdown':([A(hurt,mid(hurt),4),A(turn(hurt,3),mid(turn(hurt,3)),4),lie(fl)],[3,3,20]),
     'getup':([lie(fl),A(wo,mid(wo)),co[0]],[20,16,10]),'dead':([A(wo,mid(wo)),lie(fl)],[3,60]),'taunt':([A(p,mid(p),2) for p in ki],[12,12,12,36]),'win':(co,[60,6,6,8,8,6,45])}
if __name__=='__main__':
    out=os.path.join(HERE,'out','Flowery'); os.makedirs(out,exist_ok=True); S=frames(); man={}; allp=[]
    for k,(fr,t) in S.items():
        man[k]=[]
        for i,p in enumerate(fr):
            half=max(max(abs(x) for x,_ in p)+1,32); h=1-min(y for _,y in p); b=bytearray(half*2*h*4)
            for (x,y),c in p.items(): q=((y+h-1)*half*2+x+half)*4; b[q:q+4]=bytes((*c,255))
            pngio.write(f'{out}/{k}_{i}.png',half*2,h,b); man[k].append([f'{k}_{i}.png',t[i]]); allp.append((half*2,h,b))
    json.dump(man,open(out+'/moves.json','w'),indent=1); print(sum(len(f) for f,_ in S.values()),'frames',{k:len(f) for k,(f,_) in S.items()})
    used={c for f,_ in S.values() for p in f for c in p.values()}; print(len(used),'colours in all; walk uses only his colours:',{c for p in S['walk'][0] for c in p.values()}<={K,Y,y_,B,O,G,V,W})
    if len(sys.argv)>1:
        pngio.montage(sys.argv[1]+'/v/fw.png',allp[5:13],8,192,186,(150,150,160)); 
        def cell(p):
            b=bytearray(100*84*4)
            for (x,y),c in p.items():
                if -50<=x<50 and -82<=y<2: q=((y+82)*100+x+50)*4; b[q:q+4]=bytes((*c,255))
            return 100,84,b
        pngio.montage(sys.argv[1]+'/v/fa.png',[cell(p) for f,_ in S.values() for p in f],14,100,84,(150,150,160))
