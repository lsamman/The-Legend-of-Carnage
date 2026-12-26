"""Write every hand-drawn fighter's frames, timing and game-move map to out/<Name>."""
import sys; from multiprocessing import Pool; import cast1,cast2,chris,spamton,bodies
ALL={**cast1.CAST,**cast2.CAST}
def one(n):
    F=chris.frames() if n=='Chris' else ALL[n]().frames(); S={k:([v.p for v in f],t) for k,(f,t) in F.items()}
    c=spamton.export(n,S); need={'idle','run','walk','turn','squat','jump','doublejump','air','punch','hit','reel','fall','dead','kdown','getup','win'}
    top=max(1-min(y for _,y in p) for p in S['idle'][0]); low=max(max(y for _,y in p) for p in S['idle'][0]); return n,c,sorted(need-set(S)),top,low
if __name__=='__main__':
    with Pool(4) as P:
        for r in P.imap(one,list(ALL)+['Chris']): print('%-18s %3d drawings  missing %s  height %d  lowest row %d'%r)
