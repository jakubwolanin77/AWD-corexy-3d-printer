# Zderzaki krancowe gantry, prowadnica wiazki przewodow i PTFE, plytka ADXL, szablony belki, tulejka stolu. freecadcmd dodatki.py
import sys,os,glob,traceback; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
from common_out import *
sys.stdout.reconfigure(encoding='utf-8')
PROFILE_DROP=18.5; Zp=500-PROFILE_DROP; dz=Zp+16-506.25; X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
_e=lambda n,d: float(os.environ.get(n,d)); OTW_L=(_e('L1',7.05),_e('L2',20.05)); OTW_P=(_e('P1',7.35),_e('P2',20.35))      # srodki otworow belki od konca, jak w mk2.py  CZEKA NA POMIAR
DY=(-158.4,137.3); PRZED=1.5                # zderzak dziala 1,5 mm za polozeniem programowym
ADXL=15.2                                   # rozstaw otworow plytki ADXL345 (ZALOZENIE, fasolki)
rep=Rep()
def cy(d,h,p,a=Z): return Part.makeCylinder(d/2,h,p,a)
def sl(d,p,ax_,h,al,a):
    b=ax_.cross(al); o=p-al*a-b*(d/2); q=[o,o+al*(2*a),o+al*(2*a)+b*d,o+b*d]
    return cy(d,h,p-al*a,ax_).fuse([cy(d,h,p+al*a,ax_),Part.Face(Part.makePolygon(q+q[:1])).extrude(ax_*h)])
def fuse(L): return L[0].multiFuse(L[1:]).removeSplitter()
def cut(s,L): return s.cut(Part.makeCompound(L)).removeSplitter()
yF=-253.2+DY[0]-PRZED; OTW_SZYNY=-421.5   # 20 mm od konca szyny (ZALOZENIE, fasolka +/-3)
def stopF():      # klocek na przodzie szyny Y, sruba przez otwor szyny do nakretki T
    b=box(-7.4,yF-17,Zp+10,7.4,yF,Zp+14); c0=max(min(OTW_SZYNY,yF-6.3),yF-10.7)
    return cut(b,[sl(3.4,V(0,yF-8.5,Zp+9),Z,9,Y,3),sl(6.6,V(0,yF-8.5,Zp+11.9),Z,5,Y,3)])
def pad(): return box(0,0,0,11,5.6,4)      # 4 mm przed wspornikami tylnymi; TPU
def wiazka():     # na tylnym gornym profilu X (Y -10..10, Z 600..620)
    b=[box(235,-16,600,275,-10.15,650),box(235,-34,640,275,-10.15,650),box(235,-34,628,239,-10.15,650),box(271,-34,628,275,-10.15,650)]
    c=[sl(5.4,V(x,-9,610),V(0,-1,0),10,X,3) for x in(243.5,266.5)]+[cy(4.4,30,V(246,-26,630)),cy(12.5,30,V(260,-26,630)),box(259,-40,630,261,-26,660)]
    for x in(250.3,267.8): c.append(box(x,-29,630,x+1.8,-23,660))
    return cut(fuse(b),c)
def adxl():       # sensor na 2x M3, plytka na opaske do karetki X lub do belki
    b=[box(0,0,0,34,26,4)]
    c=[sl(3.3,V(17+q*ADXL/2,18,-1),Z,9,X,1.2) for q in(-1,1)]+[box(x,3,-1,x+2.2,8,9) for x in(3,28.8)]+[box(x,18-2.5,-1,x+2.2,18+2.5,9) for x in(2,29.8)]
    return cut(b[0],c)
def szablon(otw,lustro):   # x=0 koniec belki; okno z podzialka: parzyste mm z jednej strony, nieparzyste z drugiej
    b=[box(-2,-2,0,52,22,.8),box(-2,-2,0,0,22,5),box(-2,-2,0,52,0,5)]
    c=[box(3,7,-1,32,13,3)]
    for m in range(4,32): 
        l=3.2 if m%10==0 else (2.2 if m%5==0 else 1.2); y=(13-.1,13+l) if m%2==0 else (7-l,7+.1); c.append(box(m-.25,y[0],-1,m+.25,y[1],3))
    for o in otw: c+=[box(o-.35,13-.1,-1,o+.35,19.5,3),box(o-.35,1.2,-1,o+.35,7.1,3)]
    c.append(box(50-.25,8,-1,50.25,22.1,3))      # znacznik 50,0 mm od konca belki
    s=cut(fuse(b),c); return s.mirror(V(25,0,0),X) if lustro else s
def tulejka(): return cy(4.8,6,V(0,0,0)).cut(cy(3.2,8,V(0,0,-1)))
try:
    PARTS={}
    SF=stopF(); SP=SF.copy(); SP.translate(V(510.1,0,0))
    PARTS['zderzak_przod']=(SF,X,0,2,'1x M3x16 z niskim lbem (przez otwor szyny) + nakretka T M3'); PARTS['zderzak_tyl_TPU']=(pad(),X,0,4,'przykleic do wspornikow tylnych na wysokosci wozka; TPU')
    PARTS['prowadnica_wiazki_PTFE']=(wiazka(),X,-90,1,'2x M5x12 + podkladka + nakretka T, opaski 2,5 mm')
    PARTS['plytka_ADXL']=(adxl(),X,0,1,'2x M3x10, 2 opaski'); PARTS['szablon_belki_lewy']=(szablon(OTW_L,0),X,0,1,'proba przed drukiem uchwytow'); PARTS['szablon_belki_prawy']=(szablon(OTW_P,1),X,0,1,'proba przed drukiem uchwytow')
    PARTS['tulejka_stolu']=(tulejka(),X,0,1,'punkt staly plyty grzewczej, lewy przedni naroznik')
    new={'zderzak_przod_lewy':SF,'zderzak_przod_prawy':SP,'prowadnica_wiazki_PTFE':PARTS['prowadnica_wiazki_PTFE'][0]}
    for i,(x,) in enumerate(((10.2,),(-15.8,),(494.2,),(520.3,))): new['zderzak_tyl_%d'%i]=box(x,-55.5,485.9,x+5.6,-51.5,496.9)
    fr={k:v.copy() for k,v in FRAME.items()}
    for k in fr:
        if k.split()[-1] in('Body009','Body012'): fr[k].translate(V(0,0,-PROFILE_DROP))
    for d in('parts_v2','os_Z','krancowki'):
        for f in glob.glob(os.path.join(W,d,'*.step')):
            n=os.path.basename(f)[:-5]
            if any(q in n for q in('gantry','ramie','kula','naroznik')): continue
            s=Part.Shape(); s.read(f); fr[n]=s
    for s_,x in(('L',0),('P',510.1)): fr['szyna Y '+s_]=box(x-7.5,-441.5,Zp,x+7.5,-41.5,Zp+10)
    zl,zu=ZL+dz,ZU+dz
    for k in XI: fr['pasek pionowy '+k]=box(XI[k]-9,-450,(zl if k in('RL','FR') else zu)-6,XI[k]+9,-40,(zl if k in('RL','FR') else zu)+6)
    for n,s in new.items():
        for m,o in fr.items():
            v=hit(s,o,.3)
            if v: rep.ck(False,n,'x',m,'%.1f mm3'%v,s.common(o).BoundBox)
    G={}
    for n in('uchwyt_gantry_lewy_v2','uchwyt_gantry_prawy_v2'): s=Part.Shape(); s.read(os.path.join(W,'parts_v2',n+'.step')); G[n]=s
    s=sh('Body166').copy(); s.translate(V(0,0,dz)); G['belka']=s
    for n in('Body183','Body186','Body188','Body189'): s=sh(n).copy(); s.translate(V(0,0,dz)); G['rolka '+n]=s
    for k,v in HEAD.items(): s=mv(v); s.translate(V(0,0,dz)); G['glowica '+k]=s
    car={s_:box(x-16,-253.2,Zp+4,x+16,-194.4,Zp+16) for s_,x in(('L',0),('P',510.1))}
    nz=sh('Part__Feature739').BoundBox.Center
    for dy in[DY[0]-PRZED+.02,-158.4,-120,-60,0,60,100,137.3,DY[1]+PRZED-.02]:
        for g,o in list(G.items())+[('wozek '+a,b) for a,b in car.items()]:
            for dx in((0,) if not g.startswith('glowica') else (99.9-nz.x,419-nz.x)):
                gg=mv(o,dx,dy)
                for n,s in new.items():
                    v=hit(gg,s,.05)
                    if v: rep.ck(False,'dy %.1f'%dy,g,'x',n,'%.1f'%v)
    for n,s_,dy in(('zderzak_przod_lewy','L',DY[0]-PRZED-.3),('zderzak_przod_prawy','P',DY[0]-PRZED-.3),('zderzak_tyl_0','L',DY[1]+1.9),('zderzak_tyl_2','P',DY[1]+1.9)):
        v=hit(mv(car[s_],0,dy),new[n],.05); rep.ck(v>0,n,'lapie wozek ok. 1,5 mm za krancem programowym, pole %.0f mm2'%(v/.3))
    M=export(rep,os.path.join(W,'dodatki'),PARTS,'DOD'); json.dump(M,open(os.path.join(W,'cache','dod_mesh.json'),'w'))
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
