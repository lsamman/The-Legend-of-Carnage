"""look2.py <png> <names,> [k] : the main poses of some fighters, big"""
import sys,bodies,cast1,cast2,chris,pngio; from body import cells
ALL={**cast1.CAST,**cast2.CAST}; k=int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3].isdigit() else 3; L=[]
def up(im,k):
    w,h,b=im; o=bytearray()
    for y in range(h):
        r=b''.join(bytes(b[(y*w+x)*4:(y*w+x)*4+4])*k for x in range(w)); o+=r*k
    return w*k,h*k,o
if __name__=="__main__":
  for n in sys.argv[2].split(','):
      F=chris.frames() if n=='Chris' else ALL[n]().frames(); pick=[('idle',0),('idle',2),('run',0),('run',2),('punch',1),('jump',2),('hit',0),('kdown',2),('win',0)]
      L+=[up(cells(F[a][0][min(i,len(F[a][0])-1)],96,104,3),k) for a,i in pick]; v=F['idle'][0][0]; print(n,'height',1-min(y for _,y in v.p),'width',max(x for x,_ in v.p)-min(x for x,_ in v.p)+1)
  pngio.montage(sys.argv[1],L,9,96*k,104*k,(150,150,160))
