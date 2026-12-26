import sys; OD_=sys.argv[1]
src=open('kontrola_cq.py',encoding='utf-8').read(); i=src.index('def thick'); j=src.index('for n,w in S.items()')
import numpy as np,trimesh,cadquery as cq
fn=src[i:j].replace('return np.array(r)','return np.array(r),p,m.face_normals[fi]'); exec(fn)
for n in sys.argv[2:]:
    v,f=cq.importers.importStep(f'{OD_}/{n}.step').val().tessellate(.05,.3); m=trimesh.Trimesh([a.toTuple() for a in v],f); t,p,nn=thick(m,2500)
    g={}
    for a,b,c in zip(t,p,nn):
        if a<1.6: g.setdefault(tuple((b//8*8).astype(int)),[]).append((a,b,c))
    print(n); 
    for k,q in sorted(g.items(),key=lambda e:-len(e[1]))[:7]: a=min(q,key=lambda e:e[0]); print('  ',len(q),'min %.2f'%a[0],a[1].round(1),a[2].round(1))
