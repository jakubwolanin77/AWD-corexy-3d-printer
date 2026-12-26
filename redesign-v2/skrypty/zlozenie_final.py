# Zlozenie finalne: zlozenie_v2 + elektronika, kable, nozki, plaskowniki, wiazki. freecadcmd zlozenie_final.py
import sys,os,glob,json,traceback; import FreeCAD as App,Part; from FreeCAD import Vector as V
W=r"D:\3d printer CoreXY\claude-work"; sys.stdout.reconfigure(encoding='utf-8')
try:
    d=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); T=json.load(open(os.path.join(W,'cache','zlozenie_mesh.json'))); G={}
    def add(g,l,s):
        if g not in G: G[g]=d.addObject('App::DocumentObjectGroup','G'); G[g].Label=g
        o=d.addObject('Part::Feature','S'); o.Label=l; o.Shape=s; G[g].addObject(o); v,f=s.tessellate(.35); T[g+'|'+l]=([[round(q,2) for q in w] for w in v],f)
    for f in sorted(glob.glob(os.path.join(W,'cache','swiat','*.step'))):
        n=os.path.basename(f)[:-5]; g='Nozki' if n.startswith(('nozka','stopa')) else 'Plaskowniki' if n.startswith(('plask','leb','dyst_')) else 'Kable' if n.startswith(('wiazka','stol')) else 'Elektronika wzory' if n.startswith('atrapa') else 'Elektronika'
        add(g,n,Part.read(f))
    for c in json.load(open(os.path.join(W,'cache','krzywe.json'))):
        if all(abs(q)<1 for q in c['d']):
            P=[V(*p) for p in c['p'][::3]]; r=c['r']; ss=[Part.makeCylinder(r,(b-a).Length,a,b-a) for a,b in zip(P,P[1:]) if (b-a).Length>.1]; add('Kable','przewod_'+c['typ']+str(len(G['Kable'].Group)),Part.makeCompound(ss))
    for i,q in enumerate(Part.read(os.path.join(W,'cache','tuleje_zestaw.step')).Solids): add('Tuleje rolek','tul_%02d'%i,q)
    d.recompute(); fn=os.path.join(W,'zlozenie_FINAL.FCStd'); d.saveAs(fn); json.dump(T,open(os.path.join(W,'cache','final_mesh.json'),'w')); print('>> bryl',len(T),'%.1f MB'%(os.path.getsize(fn)/1e6),[(g,len(G[g].Group)) for g in G])
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
