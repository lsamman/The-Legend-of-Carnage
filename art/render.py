import sys, fighters as f
from px import *
out=sys.argv[1]; k=int(sys.argv[2]); pose=sys.argv[3]; names=sys.argv[4].split(',') if len(sys.argv)>4 else list(f.F); fr=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [0]
cells=[f.draw(n,pose,i) for n in names for i in fr]; per=int(sys.argv[6]) if len(sys.argv)>6 else 3; rows=(len(cells)+per-1)//per; BG=(70,74,88,255)
def get(X,Y):
    x,y=X//k,Y//k; i=(y//f.H)*per+x//f.W
    if i>=len(cells): return BG
    q=cells[i].p.get((x%f.W,y%f.H)); return (*q,255) if q else ((90,96,112,255) if y%f.H==f.G else BG)
png(out,per*f.W*k,rows*f.H*k,get); print(per*f.W*k,rows*f.H*k,[len(set(c.p.values())) for c in cells])
