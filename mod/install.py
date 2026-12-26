#!/usr/bin/env python3
"""Install or remove the Legend of Chris fighters and stages.  python3 install.py [--app "/path/Electoral Carnage.app"] [--uninstall]
Adds one DLL and one folder, and registers the DLL in two startup lists (backed up first). Run it again after a game update,
and after changing tweaks.txt or skins.txt."""
import argparse,json,os,shutil,sys
H=os.path.dirname(os.path.abspath(__file__)); DLL='LegendOfChris.dll'; J=('ScriptingAssemblies.json','RuntimeInitializeOnLoads.json')
def main():
    a=argparse.ArgumentParser(); a.add_argument('--app',default=os.path.expanduser('~/Library/Application Support/Steam/steamapps/common/Electoral Carnage/Electoral Carnage.app')); a.add_argument('--uninstall',action='store_true'); o=a.parse_args()
    D=os.path.join(o.app,'Contents/Resources/Data'); m=os.path.join(D,'Managed'); p=[os.path.join(D,j) for j in J]
    if not all(map(os.path.isfile,p)) or not os.path.isfile(os.path.join(m,'Assembly-CSharp.dll')): sys.exit('Electoral Carnage was not found at '+o.app)
    s,r=[json.load(open(x)) for x in p]; had=DLL in s['names']
    if not had and not o.uninstall:
        for x in p: shutil.copy2(x,x+'.before-legend')
    if had: i=s['names'].index(DLL); del s['names'][i]; del s['types'][i]
    r['root']=[x for x in r['root'] if x['assemblyName']!='LegendOfChris']; L=os.path.join(D,'LegendOfChris')
    if not o.uninstall:
        s['names'].append(DLL); s['types'].append(16); r['root'].append({'assemblyName':'LegendOfChris','nameSpace':'','className':'LegendBoot','methodName':'Go','loadTypes':1,'isUnityClass':False})
        shutil.copy2(os.path.join(H,'build',DLL),os.path.join(m,DLL)); shutil.rmtree(L,ignore_errors=True); [shutil.copytree(os.path.join(H,k),os.path.join(L,k)) for k in ('fighters','stages')]; [shutil.copy2(os.path.join(H,k),L) for k in ('tweaks.txt','skins.txt')]
    for x,v in zip(p,(s,r)):
        t=x+'.tmp'; json.dump(v,open(t,'w'),separators=(',',':')); os.replace(t,x)
    if o.uninstall:
        if os.path.exists(os.path.join(m,DLL)): os.remove(os.path.join(m,DLL))
        shutil.rmtree(L,ignore_errors=True)
        for x in p:
            b=x+'.before-legend'
            if os.path.exists(b):
                if json.load(open(b))==json.load(open(x)): os.replace(b,x)      # same content: put the exact original file back
                else: os.remove(b)                                             # the game was updated since: keep its newer list
    print('removed' if o.uninstall else 'installed',len(os.listdir(os.path.join(H,'fighters'))),'fighters and',len([d for d in os.listdir(os.path.join(H,'stages')) if d[0]!='.']),'stages')
if __name__=='__main__': main()
