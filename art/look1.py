import sys; from cine import *; import pngio
n=sys.argv[2]; L=[]
for k,ps in MV[n].items():
    for i,p in list(enumerate(ps))[:3]:
        v=Cv(1,1); fill(v,'#8890a0'); 
        try: put(v,n,p,150,160,2.0)
        except Exception as e: print(k,i,e); continue
        word(v,(k+str(i)).upper(),60,4,2,'#ffffff','#000000',0); L.append((W,H,render(lambda q,v=v:over(q,v))))
pngio.montage(sys.argv[1],L,8,W,H,(74,76,90))
