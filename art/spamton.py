"""Spamton: only his real Deltarune sprites, 1:1 and unrecoloured. Nothing here is drawn by us:
sprites are mirrored to face right, moved, or given an exact quarter turn when he is knocked down."""
import json, os, sys
import pngio, flowery as fl
from flowery import anchor as A, mid, turn
HERE=os.path.dirname(os.path.abspath(__file__)); fl_px=os.path.join(HERE,'ref','spamton_px')
def load(n,i=0,flip=True):
    w,h,b=pngio.read(os.path.join(fl_px,f'{n}_{i:02d}.png')); p={(x,y):tuple(b[(y*w+x)*4:(y*w+x)*4+3]) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]>127}
    return {(-x,y):c for (x,y),c in p.items()} if flip else p
def neo(kind,i):   # Spamton NEO's parts move on half pixels, so he is kept at his full stored size
    w,h,b=pngio.read(os.path.join(HERE,'ref','spamton_frames',f'NEO_battle_{kind}_{i:02d}.png'))
    return {(-(x-w//2),y-h):tuple(b[(y*w+x)*4:(y*w+x)*4+3]) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]>127}
def frames():
    d=lambda i,l=0:A(load('overworld_dance',i),None,l); st=lambda i=0,l=0:A(load('battle_static'),None,l); big=lambda i:A(load('battle_head_enlarge',i),None,0,3); lie=lambda q=1,l=0:A(turn(load('battle_static'),4-q),mid(turn(load('battle_static'),4-q)),l)
    J=lambda i,l=0:A(load('battle_jumping',i),None,l,3); gl=lambda i:A(load('overworld_glitched_laugh',i),None,0,2); la=lambda i:A(load('battle_laugh',i),None,0,3); ch=lambda i:A(load('battle_cherub',i),mid(load('battle_cherub',i)),3)
    sp=load('battle_spared'); SP=lambda l=0:A(sp,None,l,3); ol=lambda i:A(load('overworld_laughing',i),None,0,3)
    return {'idle':([d(i) for i in (0,1,2,3,4)],[9]*5),'walk':([d(i) for i in (15,16,17,18)],[2,4,6,10]),'run':([d(i,(0,1,2,1)[k%4]) for k,i in enumerate((20,21,22,23,24,25,26,27))],[4,6,6,4,4,6,6,4]),
     'turn':([d(8)],[1]),'squat':([d(20),d(21)],[1,2]),'jump':([J(0),J(0,2),J(1,3),J(1,3),J(0,3),J(0,1)],[3,4,9,3,4,3]),'doublejump':([d(i,3) for i in (7,8,9,10,12,14)],[3,4,9,3,4,3]),
     'air':([J(1,2),J(1,2),J(0,2),J(0,2)],[2]*4),'punch':([big(1),big(4),big(4),big(3),big(1)],[5,2,2,2,10]),'fly':([ch(2),ch(3),ch(4)],[4]*3),
     'hit':([gl(9)],[10]),'reel':([SP(1)],[10]),'fall':([lie(1,4)],[4]),'kdown':([SP(3),lie(1,5),lie(1)],[3,3,20]),'getup':([lie(1),A(load('overworld_foam'),None),d(20)],[20,16,10]),'dead':([SP(1),lie(1)],[3,60]),
     'win':([la(i) for i in (0,3,5,7,9,10,8)],[6]*7),'taunt':([ol(0),ol(1)],[8,8]),'glitch':([gl(i) for i in range(10)],[4]*10),'grow':([big(i) for i in range(5)],[4]*5),'sinister':([A(load('overworld_sinister'),None)],[30]),
     'neo':([neo('idle',i) for i in range(0,96,6)],[4]*16),'neo_angry':([neo('angry',i) for i in range(0,48,6)],[4]*8)}
def export(name,S,extra_map=None):
    out=os.path.join(HERE,'out',name); os.makedirs(out,exist_ok=True); man={}
    for k,(fr,t) in S.items():
        man[k]=[]
        for i,p in enumerate(fr):
            half=max(max(abs(x) for x,_ in p)+1,32); h=1-min(y for _,y in p); b=bytearray(half*2*h*4)
            for (x,y),c in p.items(): q=((y+h-1)*half*2+x+half)*4; b[q:q+4]=bytes((*c,255))
            pngio.write(f'{out}/{k}_{i}.png',half*2,h,b); man[k].append([f'{k}_{i}.png',t[i]])
    json.dump(man,open(out+'/moves.json','w'),indent=1); f=lambda k,ix=None:[man[k][min(i,len(man[k])-1)][0] for i in (ix if ix is not None else range(len(man[k])))]
    M={'Idle':f('idle'),'Run':f('run'),'Dash':f('walk',(0,1,2,3)),'Reverse Dash':f('walk',(3,2,1,0)),'TurnAround':f('turn'),'JumpSquat':f('squat'),'Grounding':f('squat',(1,0)),'Jump':f('jump'),'DoubleJump':f('doublejump'),
     'AirIdleUp':f('air',(0,)),'IdleSlowUp':f('air',(1,)),'AirIdleSlowDown':f('air',(2,)),'AirIdleDown':f('air',(3,)),'Punch':f('punch'),'Hit':f('hit'),'Tumble (1)':f('reel'),'SuperTumble':f('reel'),'Grabbed (1)':f('reel'),'GetShot':f('reel'),
     'Fall':f('fall'),'Dead':f('dead'),'JFK L':f('kdown'),'NonLethalAnim (no automatic enemy win pose)':f('kdown'),'SuperGrounded':f('getup',(0,)),'JFK L Grounded':f('getup',(0,0,0,0,1,1,2,2)),'NonLethalGrounded':f('getup',(0,0,0,0,1,1,2,2)),'Win':f('win',(0,2,4,6)),**(extra_map(f) if extra_map else {})}
    open(out+'/map.txt','w').write(''.join(f"{k}|{','.join(v)}\n" for k,v in M.items())); return sum(len(f) for f,_ in S.values())
def cell(p,W=100,H=84,g=2):
    b=bytearray(W*H*4)
    for (x,y),c in p.items():
        if -W//2<=x<W//2 and g-H<=y<g: q=((y+H-g)*W+x+W//2)*4; b[q:q+4]=bytes((*c,255))
    return W,H,b
if __name__=='__main__':
    S=frames(); print(export('Spamton',S),'frames')
    if len(sys.argv)>1:
        pngio.montage(sys.argv[1]+'/v/sa.png',[cell(p,64,80) for k,(f,_) in S.items() if not k.startswith('neo') for p in f],16,96,120,(150,150,160)); pngio.montage(sys.argv[1]+'/v/sneo.png',[cell(p,200,262) for k in ('neo','neo_angry') for p in S[k][0][::2]]+[cell(S['idle'][0][0],200,262)],7,200,262,(150,150,160))
