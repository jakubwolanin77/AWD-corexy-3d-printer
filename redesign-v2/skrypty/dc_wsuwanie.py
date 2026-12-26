# Etap 6 C: czy czesci da sie wsunac na miejsce. freecadcmd r.py
import sys,os; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
d=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); S={o.Label:o.Shape for o in d.Objects if hasattr(o,'Shape')}
def path(n,mv,obst,dirs,skip=()):
    m=[S[x] for x in mv]; O={k:v for k,v in S.items() if any(k.startswith(p) for p in obst) and k not in mv and not any(q in k for q in skip)}
    for nm,(v,L) in dirs.items():
        bad=None
        for i in range(1,int(L/3)+1):
            t=v*(3*i)
            for a in m:
                s=a.copy(); s.translate(t)
                for k,o in O.items():
                    if s.BoundBox.intersect(o.BoundBox) and s.common(o).Volume>1: bad=(3*i,k); break
                if bad: break
            if bad: break
        print('>>',n,'|',nm,'|','wolne %d mm'%L if not bad else 'blokada po %d mm: %s'%bad); sys.stdout.flush()
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1); F=['Profile','szyna Y','szyna L','szyna P','szyna Z','Corner']
def lift(k,t): S[k+'~']=S[k].copy(); S[k+'~'].translate(t); return k+'~'
fl=['FL_mocowanie','silnik FL','kolo FL']
path('FL z silnikiem i kolem, przed t022: wsuwanie wzdluz profilu',fl,F,{'tyl':(Y,42)})
a=[lift(k,V(0,33,0)) for k in fl]; path('FL cofniete 33 mm',a,F,{'w lewo, na zewnatrz':(X*-1,90)}); [S.pop(k) for k in a]
path('t022 z osia i rolka, FL z silnikiem juz jest',['t022_blok','t022'],F+['FL_moc','silnik FL','kolo FL'],{'od srodka':(X,90)})
path('FR bez silnika',['FR_mocowanie'],F,{'gora 30':(Z,30)})
a=[lift('FR_mocowanie',V(0,0,30))]; path('FR podniesione 30',a,F,{'w prawo, na zewnatrz':(X,90)}); [S.pop(k) for k in a]
path('t023 z osia i rolka, FR juz jest',['t023_blok','t023'],F+['FR_moc'],{'od srodka':(X*-1,90)})
path('silnik FR z kolem, FR i t023 juz sa',['silnik FR','kolo FR'],F+['FR_moc','t023','t022'],{'od srodka':(X*-1,60)})
sys.stdout.flush(); os._exit(0)
