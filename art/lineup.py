"""lineup.py <png> [k] : every redrawn fighter's standing pose, big"""
import sys,bodies,cast1,cast2,chris,pngio; from body import cells; from look2 import up
ALL={**cast1.CAST,**cast2.CAST}; k=4
L=[up(cells((chris.frames() if n=='Chris' else ALL[n]().frames())['idle'][0][0],96,104,3),k) for n in ('Kanye','SteveJobs','Chris','RFK','HankHill','FSMartinGenius','Claude','Plankton','BoeJiden','TungTungTungSahur','LilJokez','DraculaFlow')]
pngio.montage(sys.argv[1],L,6,96*k,104*k,(150,150,160))
