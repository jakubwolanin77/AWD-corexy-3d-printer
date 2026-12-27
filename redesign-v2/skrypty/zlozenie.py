# Zbiorcze zlozenie_v2.FCStd (rama, naped XY, gantry, glowica, os Z, stol, krancowki, dodatki) + siatki do obrazow. freecadcmd zlozenie.py
import sys,os,glob,traceback; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
sys.stdout.reconfigure(encoding='utf-8')
dz=-18.5+16-6.25; Z=V(0,0,1); D={}
def add(g,l,s): D.setdefault(g,{})[l]=s
def tr(s,x=0,y=0,z=0): s=s.copy(); s.translate(V(x,y,z)); return s
def rd(p): s=Part.Shape(); s.read(p); return s
try:
    a=App.openDocument(os.path.join(W,'layout_parts_v2.FCStd'))
    for G in a.Objects:
        if G.TypeId=='App::DocumentObjectGroup':
            for o in G.Group:
                if G.Label=='Gantry' or G.Name.startswith('Gantry') or o.Label.startswith('wozek'): add('Ruch Y',o.Label,o.Shape.copy())
                else: add(G.Label,o.Label,o.Shape.copy())
    b=App.openDocument(os.path.join(W,'layout_Z_v2.FCStd' if os.environ.get('SRUBA')=='350' else 'layout_Z_400.FCStd'))
    for G in b.Objects:
        if G.TypeId=='App::DocumentObjectGroup':
            for o in G.Group:
                l=o.Label
                if G.Label.startswith('Ruchome'): add('Ruch Z',l,o.Shape.copy())
                elif l.startswith(('NEW Z','szyna Z','silnik Z','sprzeglo','sruba Tr8','lozysko')): add('Os Z stale',l,o.Shape.copy())
    add('Krancowki','uchwyt_krancowek_XY',rd(os.path.join(W,'krancowki','uchwyt_krancowek_XY.step')))
    for n in('przelacznik_X','przelacznik_Y'): s=Part.Shape(); s.importBrep(os.path.join(W,'cache','kd_%s.brp'%n)); add('Krancowki',n,s)
    z=rd(os.path.join(W,'dodatki','zderzak_przod.step')); add('Dodatki','zderzak_przod_lewy',z); add('Dodatki','zderzak_przod_prawy',tr(z,510.1))
    add('Dodatki','prowadnica_wiazki_PTFE',rd(os.path.join(W,'dodatki','prowadnica_wiazki_PTFE.step')))
    for i,x in enumerate((10.2,-15.8,494.2,520.3)): add('Dodatki','zderzak_tyl_TPU_%d'%i,box(x,-55.5,485.9,x+5.6,-51.5,496.9))
    BL=float(os.environ.get('BELKA_L',500.0))      # belka z pomiaru M21; srodek w x 253,15
    if abs(BL-500)>.01: S['Body166']=box(253.75-BL/2,-232.2,521.2,253.75+BL/2,-212.2,541.2)
    for n in('Body166','Part__Feature823'): add('Ruch Y',{'Body166':'belka karbonowa'}.get(n,'szyna X'),tr(sh(n),x=-.6,z=dz))
    for n in('Body183','Body186','Body188','Body189'): add('Ruch Y','rolka gantry '+n,tr(sh(n),z=dz))
    for i,zz in enumerate((515.92,532.60)): add('Ruch Y','pasek X %d'%(i+1),box(9,-254.1,zz-4.5,499,-252.7,zz+4.5))
    add('Ruch XY','wozek X',tr(sh('Part__Feature824'),z=dz)); add('Ruch XY','plyta glowicy',tr(sh('Body182'),z=dz))
    for f in glob.glob(os.path.join(W,'pasek_X','docisk*.step')): add('Ruch XY',os.path.basename(f)[:-5],tr(rd(f),z=dz))
    for r in R:
        if 'Toolhead' in r['parents'] and min(r['size'])>4.2: add('Ruch XY',r['label'][:30]+' '+r['name'],tr(sh(r['name']),z=dz))
    # ostylowane bryly z plikow do druku (fazy, kody, podzialka)
    for g,dct in D.items():
        for l in list(dct):
            n=l.replace('NEW ',''); 
            for f in(n,n+'_400'):
                for fd in('parts_v2','os_Z','os_Z_400'):
                    p=os.path.join(W,fd,f+'.step')
                    if fd=='os_Z' and 'ramie' in n: continue
                    if os.path.exists(p):
                        s=rd(p); s=s.Solids[0]; o_=dct[l]; o_=o_ if o_.ShapeType=='Solid' else o_.Solids[0]; c0=o_.CenterOfMass; b0,b1=o_.BoundBox,s.BoundBox
                        t=V(b0.XMin-b1.XMin,b0.YMin-b1.YMin,b0.ZMin-b1.ZMin)
                        if t.Length>1e-3: s.translate(t)
                        d_=(s.CenterOfMass-c0).Length; assert d_<.6,(l,d_); dct[l]=s; print('>> styl',l,'przesuniecie',[round(q,2) for q in t],round(d_,2))
    import json as _j
    for f in glob.glob(os.path.join(W,'cache','klin_*.step')): add('Ruch XY',os.path.basename(f)[:-5],rd(f))
    # katowniki ramy: tylko te, ktore pasuja do nowego ukladu
    zaj=[s for g in('Mocowania','Os Z stale','Dodatki','Krancowki') for s in D[g].values()]; nk=0
    for r in R:
        if len(r['parents'])>1 and r['parents'][1]=='Angle brackets' and 'orner' in r['label'] and not 455<(r['bbox'][2]+r['bbox'][5])/2<505:
            s=sh(r['name'])
            if not any(hit(s,o,.5) for o in zaj): add('Katowniki',r['label']+' '+r['name'],s); nk+=1
    d=App.newDocument('zlozenie_v2'); T={}; n=0
    for g,dct in D.items():
        G=d.addObject('App::DocumentObjectGroup','G'); G.Label=g
        for l,s in dct.items():
            o=d.addObject('Part::Feature','S'); o.Label=l; o.Shape=s; G.addObject(o); n+=1
            v,f=s.tessellate(.35); T[g+'|'+l]=([[round(q,2) for q in w] for w in v],f)
    d.recompute(); fn=os.path.join(W,'zlozenie_v2.FCStd'); d.saveAs(fn); json.dump(T,open(os.path.join(W,'cache','zlozenie_mesh.json'),'w'))
    print('>>',n,'bryl, katownikow',nk,'plik %.1f MB'%(os.path.getsize(fn)/1e6))
    for g in D: print('>>',g,len(D[g]),list(D[g])[:60])
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
