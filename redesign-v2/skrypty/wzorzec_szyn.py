# Wzorzec wysokosci szyn Z dla srub 400 mm: klocek 63 x 39,5 x 15. Kontrola w zlozenie_v2 i droga wsuwania mocowan silnikow Z. freecadcmd wzorzec_szyn.py
import sys,os,Mesh,MeshPart; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
sys.stdout.reconfigure(encoding='utf-8')
b=box(0,0,0,63,39.5,15); b=b.makeChamfer(.6,[e for e in b.Edges if abs(e.tangentAt(e.FirstParameter).z)>.9])
n=os.path.join(W,'przyrzady','wzorzec_szyn_Z_400'); b.exportStep(n+'.step'); m=MeshPart.meshFromShape(Shape=b,LinearDeflection=.05,AngularDeflection=.3); m.write(n+'.stl')
print('>> klocek wazny',b.isValid(),b.isClosed(),'siatka szczelna',m.isSolid(),'masa ASA %.0f g'%(b.Volume*1.07/1000))
d=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); S={}
for g in d.Objects:
    if g.TypeId=='App::DocumentObjectGroup' and g.Label in('Rama','Os Z stale','Katowniki','Dodatki','Mocowania'):
        for o in g.Group: S[o.Label]=o.Shape
def h(q,skip,eps=.5): return [(k,round(q.common(s).Volume,1)) for k,s in S.items() if not any(z in k for z in skip) and q.BoundBox.intersect(s.BoundBox) and q.common(s).Volume>eps]
bez=('silnik','sprzeglo','sruba Tr8','lozysko')
for t,q in(('przod lewy',box(10.3,-517.5,20.01,73.3,-502.5,59.49)),('przod prawy',box(436.8,-517.5,20.01,499.8,-502.5,59.49)),('tyl',box(205.2,-46.5,.01,244.7,-31.5,62.99))): print('>> wzorzec',t,'kolizje bez silnikow Z:',h(q,bez))
for k,dirs in(('NEW Z_silnik_lewy',((1,1),(1,0),(0,1))),('NEW Z_silnik_prawy',((-1,1),(-1,0),(0,1))),('NEW Z_silnik_tyl',((0,-1),(1,-1),(1,0)))):
    for up in(0,6,12):
        for dx,dy in dirs:
            free=0; w=''
            ok=all(not h(k_,bez) for k_ in[S[k].translated(V(0,0,u)) for u in range(0,up+1,3)])
            if not ok: print('>>',k,'podniesienie',up,'zablokowane'); break
            for s in range(3,121,3):
                r=h(S[k].translated(V(dx*s,dy*s,up)),bez)
                if r: w=r[0][0]; break
                free=s
            print('>>',k,'w gore',up,'kierunek',(dx,dy),'wolne',free,w)
sys.stdout.flush(); os._exit(0)
