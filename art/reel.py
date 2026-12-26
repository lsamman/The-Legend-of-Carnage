"""A moving line-up of the whole cast: idle, run, punch, win. Half the cast per file so both can be made at once."""
import sys,json,pngio,export
from menu import NAMES
def play(n):
    m=json.load(open(f'out/{n}/moves.json')); seq=[]
    for k,r in (('idle',1),('run',2),('punch',1),('win',1)): seq+=[(f,t) for _ in range(r) for f,t in m[k]]
    out=[]; [out.extend([f]*t) for f,t in seq]; return out
if __name__=='__main__':
    half=int(sys.argv[1]); N=NAMES[half*7:half*7+7]; CW,CH,Z,STEP,LEN=112,104,2,4,46; L=[play(n) for n in N]; C={}; bg=(70,74,88); fr=[]
    for i in range(LEN):
        rows=[[bg]*(CW*7) for _ in range(CH)]
        for c,(n,l) in enumerate(zip(N,L)):
            f=l[(i*STEP)%len(l)]; w,h,b=C.setdefault((n,f),pngio.read(f'out/{n}/{f}'))
            for y in range(max(0,h-CH+6),h):
                for x in range(w):
                    X=c*CW+CW//2-w//2+x; q=(y*w+x)*4
                    if b[q+3]>127 and c*CW<=X<(c+1)*CW: rows[CH-6-h+y][X]=tuple(b[q:q+3])
        fr.append(([p for r in rows for _ in range(Z) for p in r for _ in range(Z)],STEP))
    export.gif(f'out/cast_{half+1}.gif',CW*7*Z,CH*Z,fr)
