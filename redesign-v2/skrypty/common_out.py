import os,json,math,MeshPart
from FreeCAD import Vector as V
class Rep:
    def __init__(s): s.bad=0; s.L=[]
    def P(s,*a): t=' '.join(str(x) for x in a); s.L.append(t); print('>>',t)
    def ck(s,ok,*a): s.bad+=not ok; s.P('OK  ' if ok else 'BLAD',*a)
def export(rep,OD,PARTS,TT):
    """PARTS: nazwa -> (bryla, os, kat, sztuk, sruby)"""
    os.makedirs(OD,exist_ok=True); M={}; tot=0
    for n,(s,a,ang,q,scr) in PARTS.items():
        rep.ck(s.isValid() and len(s.Solids)==1 and s.isClosed(),'bryla',n,len(s.Solids))
        s.exportStep(os.path.join(OD,n+'.step')); d=s.copy()
        if ang: d.rotate(V(0,0,0),a,ang)
        b=d.BoundBox; d.translate(V(-b.XMin,-b.YMin,-b.ZMin)); b=d.BoundBox
        m=MeshPart.meshFromShape(Shape=d,LinearDeflection=.05,AngularDeflection=.3); m.write(os.path.join(OD,n+'.stl'))
        rep.ck(m.isSolid() and not m.hasSelfIntersections() and not m.hasNonManifolds() and abs(m.Volume/s.Volume-1)<.01,'STL',n)
        ov=sum(f.Area for f in d.Faces if type(f.Surface).__name__=='Plane' and f.BoundBox.ZMin>.05 and f.normalAt(0,0).z<-.99)
        g=s.Volume*1.07e-3; tot+=g*q
        rep.P('CZESC %s | %d szt. | druk %.1f x %.1f x %.1f | %.0f g/szt. | nawisy %.0f mm2 | %s'%(n,q,b.XLength,b.YLength,b.ZLength,g,ov,scr))
        v,f=s.tessellate(.3); M[TT+'|'+n]=([[round(w,2) for w in p] for p in v],f)
    rep.P('MASA %.0f g'%tot,'| BLEDOW',rep.bad); open(os.path.join(OD,'kontrola.txt'),'w',encoding='utf-8').write('\n'.join(rep.L)); return M
