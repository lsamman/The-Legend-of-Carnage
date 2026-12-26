"""python3 stagelook.py <outdir> [stage ids]: paints the stages, writes the layers and a picture of each as the game's camera sees it"""
import sys,os,time,math,pngio; from multiprocessing import Pool
import stages1; from scene import *
try: import stages2
except ImportError: stages2=None
ALL={'court':stages1.court,'shadow':stages1.shadow,'senate':stages1.senate,'towers':stages1.towers}
if stages2: ALL.update(casino=stages2.casino,freddy=stages2.freddy,cyber=stages2.cyber,projects=stages2.projects)
def place(z): return 1.03+.0275*z,-2.09-.577*z        # scale and height that keep a layer filling the screen at every zoom
def shot(layers,fx,path,cx=0,d=20,cy=None,sw=820,sh=461,who=()):
    hw=d*math.tan(math.radians(30))*16/9; hh=hw*9/16; cy=-1.6+hh if cy is None else cy; out=bytearray(b'\0\0\0\xff'*(sw*sh)); items=[(l,z,0,0) for l,z in layers]+[(f[1][0],f[2],f[3],f[4]) for f in fx]; items.sort(key=lambda q:-q[1])
    for l,z,ox,oy in items:
        s,y0=place(z); cols=[int(((cx+(i/sw*2-1)*hw*(d+z)/d)/s)*10+375-ox) for i in range(sw)]
        for j in range(sh):
            r=int((cy+(1-j/sh*2)*hh*(d+z)/d-y0)/s*10-oy)
            if 0<=r<l.h:
                R=l.b[r]; o=j*sw*4
                for i,c in enumerate(cols):
                    if 0<=c<l.w and R[c*4+3]: out[o+i*4:o+i*4+4]=R[c*4:c*4+4]
    for n,x,fl in who:
        w,h,b=pngio.read(f'out/{n}/idle_0.png'); k=sw/(hw*2)/10
        for j in range(int(h*k)):
            for i in range(int(w*k)):
                a=int(i/k); a=w-1-a if fl else a; q=(int(j/k)*w+a)*4; X=int(sw/2+(x-cx)/hw*sw/2-w*k/2+i); Y=int(sh/2-(0-cy)/hh*sh/2-h*k+j)
                if b[q+3]>127 and 0<=X<sw and 0<=Y<sh: out[(Y*sw+X)*4:(Y*sw+X)*4+4]=bytes(b[q:q+4])
    pngio.write(path,sw,sh,out)
def one(a):
    n,o=a; t=time.time(); L,fx=ALL[n](); w=[('Chris',-8,0),('SteveJobs',8,1)]; shot(L,fx,f'{o}/st_{n}_a.png',0,20,who=w); shot(L,fx,f'{o}/st_{n}_b.png',0,33,who=w); return n,round(time.time()-t,1)
if __name__=='__main__':
    ids=sys.argv[2:] or list(ALL)
    with Pool(4) as p: print(p.map(one,[(i,sys.argv[1]) for i in ids],1))
