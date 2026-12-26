# Etap 6 C: otwory srub odczytane wprost z plikow STEP. .venv-cad/Scripts/python.exe dc_otwory.py folder
import cadquery as cq,sys,glob,os,math
from OCP.gp import gp_Pnt,gp_Dir,gp_Lin
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
def segs(s,p,d,R):   # odcinki materialu wzdluz prostej
    I=IntCurvesFace_ShapeIntersector(); I.Load(s.wrapped,1e-4); I.Perform(gp_Lin(gp_Pnt(*p),gp_Dir(*d)),-300,300)
    t=sorted({round(I.WParameter(i+1),2) for i in range(I.NbPnt())}); return [(a,b) for a,b in zip(t,t[1:]) if s.isInside(cq.Vector(*(p[k]+d[k]*(a+b)/2 for k in range(3))),1e-4)]
for f in sorted(glob.glob(sys.argv[1]+'/*.step')):
    s=cq.importers.importStep(f).val(); seen={}
    for F in s.Faces():
        if F.geomType()!='CYLINDER': continue
        c=F._geomAdaptor().Cylinder(); r=c.Radius(); a=c.Axis().Direction(); p=c.Axis().Location()
        if not(1.2<r<1.4 or 1.55<r<1.8 or 2.45<r<2.85): continue
        d=(a.X(),a.Y(),a.Z()); k=max(range(3),key=lambda i:abs(d[i])); 
        if abs(d[k])<.99: continue
        b=F.BoundingBox(); lo,hi=((b.xmin,b.xmax),(b.ymin,b.ymax),(b.zmin,b.zmax))[k]; q=[p.X(),p.Y(),p.Z()]; q[k]=(lo+hi)/2
        # czy to wneka (otwor), a nie walek
        if s.isInside(cq.Vector(*q),1e-4): continue
        seen.setdefault((k,round(r,2),tuple(round(v,1) for i,v in enumerate(q) if i!=k)),[]).append((round(lo,1),round(hi,1)))
    print('##',os.path.basename(f))
    for (k,r,q),L in sorted(seen.items()):
        u=sorted(set(L)); off=[]
        c=[0,0,0]; j=0
        for i in range(3):
            if i!=k: c[i]=q[j]; j+=1
        o=[0,0,0]; o[(k+1)%3]=r+1.0; res=[]
        for sg in(1,-1):
            for ax in((k+1)%3,(k+2)%3):
                pp=list(c); pp[ax]+=sg*(r+1.2); d=[0,0,0]; d[k]=1; res.append([(round(a,1),round(b_,1)) for a,b_ in segs(s,pp,d,r)])
        print('  %s M%s (%s) sciany otworu %s | material 1,2 mm od krawedzi: %s'%('XYZ'[k],{1:'2.5'}.get(int(r/1.45*1),'5' if r>2.4 else '3'),', '.join('%.1f'%v for v in q),u,res[0] if all(x==res[0] for x in res) else res))
