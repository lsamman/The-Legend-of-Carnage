import json, os, sys, moves as m, fighters as f
from px import png
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); AX=37; BOT=72; BG=(70,74,88); LINE=(90,96,112)
def one(a):
    n,k,i,write=a; v=m.draw(n,k,i); xs=[x for x,_ in v.p]; ys=[y for _,y in v.p]
    if write:
        half=max(48,AX-min(xs),max(xs)-AX+1); top=min(-6,min(ys))
        png(os.path.join(HERE,'out',n.replace(' ',''),f'{k}_{i}.png'),half*2,BOT-top,lambda x,y:((*q,255) if (q:=v.p.get((x+AX-half,y+top))) else (0,0,0,0)))
    return (n,k,i),v.p,(min(xs),max(xs),min(ys),max(ys))
def sheet(path,got,names,keys,k,cw=100,ch=98):
    W,H=cw*len(keys),ch*len(names); px=[[BG]*W for _ in range(H)]
    for r,n in enumerate(names):
        for x in range(W): px[r*ch+90][x]=LINE
        for q,(key,i) in enumerate(keys):
            for (x,y),p in got[(n,key,i)].items():
                X,Y=q*cw+cw//2+x-AX,r*ch+y+18
                if 0<=X<W and 0<=Y<H: px[Y][X]=p
    png(path,W*k,H*k,lambda x,y:(*px[y//k][x//k],255)); return W*k,H*k
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'export'
    if mode=='look':   # look out.png scale names keys
        names=sys.argv[4].split(',') if sys.argv[4]!='all' else list(f.F); keys=[(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[5].split(',')]
        with Pool(4) as P: got={a:p for a,p,_ in P.map(one,[(n,k,i,False) for n in names for k,i in keys])}
        print(sheet(sys.argv[2],got,names,keys,int(sys.argv[3]))); sys.exit()
    for n in f.F: os.makedirs(os.path.join(HERE,'out',n.replace(' ','')),exist_ok=True)
    with Pool(4) as P: res=P.map(one,[(n,k,i,True) for n in f.F for k,i in m.DRAW],8)
    json.dump({n:{mv:[[f'{k}_{i}.png',t] for k,i,t in fr] for mv,fr in m.MOVES.items()} for n in f.F},open(os.path.join(HERE,'out','frames_moves.json'),'w'),indent=1)
    got={a:p for a,p,_ in res}; print(len(res),'drawings,',len(m.DRAW),'per fighter; sheet',sheet(os.path.join(HERE,'out','moves_sheet.png'),got,list(f.F),m.DRAW,1))
    low={}
    for (n,k,i),_,b in res: low.setdefault((k,i),set()).add(b[3])
    print('lowest rows',{f'{k}_{i}':sorted(s) for (k,i),s in low.items()}); print('widest',min(b[0] for *_,b in res),max(b[1] for *_,b in res),'highest',min(b[2] for *_,b in res))
