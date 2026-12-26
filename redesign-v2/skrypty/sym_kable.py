# Kolizje uchwytow, wiazek i elektroniki ze zlozeniem w calym ruchu. freecadcmd sym_kable.py
import sys,os,glob,traceback; import FreeCAD as App,Part; from FreeCAD import Vector as V
W=r"D:\3d printer CoreXY\claude-work"; sys.path.insert(0,W); sys.stdout.reconfigure(encoding='utf-8'); import json
try:
    d=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); S={}
    for G in d.Objects:
        if G.TypeId=='App::DocumentObjectGroup':
            for o in G.Group: S[(G.Label,o.Label)]=o.Shape
    N={os.path.basename(f)[:-5]:Part.read(f) for f in glob.glob(os.path.join(W,'cache','swiat','*.step'))}
    mv=lambda s,x=0,y=0,z=0:(lambda c:(c.translate(V(x,y,z)),c)[1])(s.copy())
    def kol(a,b,g=0):
        A,B=a.BoundBox,b.BoundBox
        if A.XMin>B.XMax+g or B.XMin>A.XMax+g or A.YMin>B.YMax+g or B.YMin>A.YMax+g or A.ZMin>B.ZMax+g or B.ZMin>A.ZMax+g: return 0
        return a.common(b).Volume
    ST=[k for k in S if not k[0].startswith('Ruch')]; bad=0; n=0
    def ck(t,a,b):
        global bad,n
        n+=1; v=kol(a,b)
        if v>.5: bad+=1; print('>> KOLIZJA',t,'%.1f mm3'%v)
    stat=[k for k in N if k not in('wiazka_glowica','stol_petla_ruchomy')]
    for i,a in enumerate(stat):
        for k in S:
            if not k[0].startswith('Ruch'): ck(a+' / '+k[1],N[a],S[k])
        for b in stat[i+1:]: ck(a+' / '+b,N[a],N[b])
    for k in S:
        if k[0]=='Ruch XY' and 'silnik' not in k[1]: ck('siodlo / '+k[1],N['wiazka_glowica'],S[k])
        if k[0]=='Ruch Z': ck('petla ruchoma / '+k[1],N['stol_petla_ruchomy'],S[k])
    for dz in(-165.4,-110,-55,0,55,110,165.2):
        a=mv(N['stol_petla_ruchomy'],z=dz)
        for k in ST: ck('petla dz %.0f / %s'%(dz,k[1]),a,S[k])
        for b in stat: ck('petla dz %.0f / %s'%(dz,b),a,N[b])
        for q in stat:
            for k in S:
                if k[0]=='Ruch Z': ck('dz %.0f %s / %s'%(dz,q,k[1]),mv(S[k],z=dz),N[q])
    for dx in(-156,-80,0,80,162):
        for dy in(-158.4,-80,0,70,137.3):
            a=mv(N['wiazka_glowica'],dx,dy)
            for k in ST: ck('siodlo dx %d dy %d / %s'%(dx,dy,k[1]),a,S[k])
    G=[k for k in S if k[0] in('Ruch Y','Ruch XY')]
    for dy in(-158.4,-100,-40,30,90,137.3):
        for dx in(-156,0,162):
            for k in G:
                if k[0]=='Ruch Y' and dx: continue
                m=mv(S[k],dx if k[0]=='Ruch XY' else 0,dy)
                for q in stat: ck('gantry %d %d %s / %s'%(dx,dy,k[1],q),m,N[q])
    # wiazki: rurki z krzywych policzonych w el_wiazka
    C=json.load(open(os.path.join(W,'cache','krzywe.json'))); mn={}
    for c in C:
        w=Part.makePolygon([V(*p) for p in c['p'][::2]])
        for (g,l),s in list(S.items())+[(('nowe',k),v) for k,v in N.items()]:
            if g=='Ruch Z' and c['typ']=='stol': s=mv(s,z=c['d'][2])
            elif g=='Ruch Y': s=mv(s,y=c['d'][1])
            elif g=='Ruch XY': s=mv(s,*c['d'][:2])
            elif l=='wiazka_glowica': s=mv(s,*(c['d'][:2] if c['typ']=='glowica' else(0,0)))
            elif l=='stol_petla_ruchomy': s=mv(s,z=c['d'][2])
            if not w.BoundBox.intersect(s.BoundBox) and max(s.BoundBox.XMin-w.BoundBox.XMax,w.BoundBox.XMin-s.BoundBox.XMax,s.BoundBox.YMin-w.BoundBox.YMax,w.BoundBox.YMin-s.BoundBox.YMax,s.BoundBox.ZMin-w.BoundBox.ZMax,w.BoundBox.ZMin-s.BoundBox.ZMax)>12: continue
            q=w.distToShape(s)[0]-c['r']; k=(c['typ'],l)
            if k not in mn or q<mn[k][0]: mn[k]=(q,c['d'])
    for k,v in sorted(mn.items(),key=lambda t:t[1][0]):
        if v[0]<8: print('>> odstep %s / %s: %.1f mm przy %s'%(k[0],k[1],v[0],v[1]))
    print('>> porownan',n,'kolizji',bad)
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
