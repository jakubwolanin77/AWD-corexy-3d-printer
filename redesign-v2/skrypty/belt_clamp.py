# Zacisk paska GT2 9 mm na karetce X (pasuje do otworow w istniejacym "mocowanie glowicy mgn9h")
import sys,os,traceback; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
from common_out import *
sys.stdout.reconfigure(encoding='utf-8')
YP,YR,YF=-252.70,-252.10,-258.30      # czolo plyty, dno rowka na pasek, max. przod (dmuchawy od y -258.8)
Y_PITCH=-254.20; SQUEEZE=0.13; PITCH=2.0; GW,GD=1.45,0.85   # rowek pod zab
CH=9.8; HD=2.2                       # szer. kanalu; glebokosc lba M3
rep=Rep(); Y=V(0,1,0); dz=-18.5+16-6.25
land=Y_PITCH-PLD; back=land+(BELT_T-TOOTH)      # plaszczyzna miedzy zebami; grzbiet paska
belts_=(522.7,539.4)
def cap(x0,x1,scr):
    s=box(x0,YF,511.9,x1,YP-.05,550.2); c=[]
    for z in belts_:
        c.append(box(x0-1,land,z-CH/2,x1+1,YP+1,z+CH/2))
        n=int((x1-x0)/PITCH)+1; m=(x0+x1)/2
        for i in range(-n,n+1):
            xg=m+i*PITCH; c.append(box(xg-GW/2,land-GD,z-CH/2,xg+GW/2,land+.1,z+CH/2))
    for x,z in scr: c+=[Part.makeCylinder(1.7,12,V(x,YF-1,z),Y),Part.makeCylinder(3.0,HD,V(x,YF-.01,z),Y)]+([box(x-(9 if x-x0<x1-x else 0),YF-.01,z-3,x+(9 if x-x0>x1-x else 0),YF-.01+HD,z+3)])+([box(x-3,YF-.01,511,x+3,YF-.01+HD,z)] if z<520 else [box(x-3,YF-.01,z,x+3,YF-.01+HD,551)] if z>545 else [])
    return s.cut(Part.makeCompound(c)).removeSplitter()
scL=[(233.2,514.3),(233.2,531.1),(241.7,531.1),(241.7,547.7)]; scP=[(279.7,514.3),(279.7,531.1),(271.2,531.1),(271.2,547.7)]
L,PR=cap(229.8,244.6,scL),cap(268.3,283.1,scP)
tp=YR-back
# klin zamiast podkladki: wsuwany od boku, za paskiem; wyjecie klina zwalnia pasek bez ruszania srub i glowicy
def klin():   # lewy, w ukladzie drukarki, z=0..9.6; koniec wewnetrzny x=244.4, plyta konczy sie na 229.7
    p=[(244.4,YR),(228.9,YR),(228.9,-250.6),(219.0,-250.6),(219.0,back+.05),(229.7,YR-1.95),(244.4,YR-1.55)]
    s=Part.Face(Part.makePolygon([V(a,b,0) for a,b in p+p[:1]])).extrude(V(0,0,9.6)); return s.cut(Part.makeCompound([box(222.5,-256,-1,225.7,-249,1.2),box(222.5,-256,8.4,225.7,-249,11)])).removeSplitter()
pad=klin()
rep.P('klin 1.55-1.95, miejsce za paskiem %.2f, kolejnosc y: dno %.2f grzbiet %.2f lad %.2f przod %.2f; zebow w zacisku ok. %.0f'%(tp,YR,back,land,YF,14.8/2))
rep.P('scianka za rowkiem zeba %.2f mm, pod lbem M3 %.2f mm'%(land-GD-YF,(YP-YF)-HD))
try:
    head={r['label'][:20]+' '+r['name']:sh(r['name']) for r in R if ('Toolhead' in r['parents'] and all(r['bbox'][i]<(284,-252,551)[i] and r['bbox'][i+3]>(229,-262,511)[i] for i in range(3)) and r['name']!='Part__Feature866_solid') or r['name'] in('Part__Feature823','Part__Feature824','Body182','Body166')}
    for n,s in(('lewy',L),('prawy',PR)):
        for m,o in head.items():
            v=hit(s,o,.3); 
            if v: rep.ck(False,'kolizja docisk',n,'x',m,round(v,1),s.common(o).BoundBox)
        fr=min(r['bbox'][4]*-1 for r in R if 'Toolhead' in r['parents'] and r['bbox'][0]<284 and r['bbox'][3]>229 and r['bbox'][2]<551 and r['bbox'][5]>511 and r['bbox'][4]<-255); d=(YF+fr,'najblizsza czesc glowicy (po gabarycie)'); rep.P('luz do glowicy',n,round(d[0],2),d[1])
        for x in(247.7,263.7):
            for z in(523.8,538.8): rep.ck(not hit(s,Part.makeCylinder(2.9,3.2,V(x,YP-3.2,z),Y),.1),'leb sruby MGN9',n,x,z)
    for z in belts_:
        for x0,x1,s in((229.7,244.7,L),(268.2,283.2,PR)):
            b=box(x0,land,z-4.5,x1,back,z+4.5); rep.ck(not hit(b,s,.3) and not hit(b,sh('Body182'),.3),'pasek miesci sie, z',z)
    for z in belts_:
        for x_ in(0,1):
            k=pad.copy(); k.translate(V(0,0,z-4.8)); 
            if x_: k=k.mirror(V(256.45,0,0),V(1,0,0))
            for m,o in {**head,'docisk L':L,'docisk P':PR}.items():
                v=hit(k,o,.3); rep.ck(not v,'klin z=%.1f %s'%(z,'P' if x_ else 'L'),m,round(v,1))
            k.translate(V(0,0,dz)); k.exportStep(os.path.join(W,'cache','klin_%d_%d.step'%(x_,z)))
    M=export(rep,os.path.join(W,'pasek_X'),{'docisk_lewy':(L,V(1,0,0),90,1,'4x M3x8 z lbem kulistym ISO 7380'),'docisk_prawy':(PR,V(1,0,0),90,1,'4x M3x8 z lbem kulistym ISO 7380'),'klin_paska':(pad,V(1,0,0),0,4,'opaska 2,5 mm dookola klina i paska')},'Pasek')
    json.dump(M,open(os.path.join(W,'cache','clamp_mesh.json'),'w'))
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
