# Prowadzenie kabli: python mkk.py  (uklad wspolrzednych drukarki, mm)
import cadquery as cq, numpy as np, os, json
from cadquery import Workplane as W, Vector as V
OUT='kable'; os.makedirs(OUT,exist_ok=True); P={}
def box(x0,y0,z0,x1,y1,z1): return W('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def cyl(d,h,p,a=(0,0,1)): return W(cq.Solid.makeCylinder(d/2,h,V(*p),V(*a)))
def ties(x,y0,y1,zs,w=20,t=2.0,h=5.2):      # otwory na opaski: pary po bokach wiazki, na wylot w Y
    b=None
    for z in zs:
        for s in(-1,1):
            q=box(x+s*w/2-t/2,y0,z-h/2,x+s*w/2+t/2,y1,z+h/2); b=q if b is None else b.union(q)
    return b
# 1. siodlo na silniku ekstrudera (fi 34,5, os Y), opaska 4,8 mm dookola silnika; glowicy nie zmienia
MX,MZ,YA,YB=256.6,590.0,-247.9,-237.1; R=17.6
def wiazka_glowica():
    s=cyl(2*(R+4),YB-YA,(MX,YA,MZ),(0,1,0)).union(box(MX-14,YA,MZ+R-4,MX+14,YB,MZ+R+7)).union(box(MX-14,YB-5,MZ+R,MX+14,YB,MZ+R+38))
    s=s.cut(cyl(2*R,99,(MX,YA-9,MZ),(0,1,0))).cut(box(0,YA-9,0,999,YB+9,MZ+R*.62))
    ring=cyl(2*(R+4)+9,5.4,(MX,YA+2,MZ),(0,1,0)).cut(cyl(2*(R+2.6),9,(MX,YA,MZ),(0,1,0)))
    s=s.cut(ring.intersect(box(0,-999,0,999,999,MZ+R+4.6)))
    return s.cut(ties(MX,YB-9,YB+1,(MZ+R+16,MZ+R+31))).edges('|Y').edges('>Z').fillet(4)
# 2. petla stolu: koniec ruchomy na tylnym profilu ramy stolu, koniec staly na slupku srodkowym
XP=184.0; ZF=302.0; YF=-136.5; YR=-127.0; YS=-37.0
def stol_ruchomy():
    s=box(XP-26,YF,ZF-10,XP+26,YF+5,ZF+10).union(box(XP-14,YF,ZF-32,XP+14,YF+5,ZF+10))
    for d in(-19.5,19.5): s=s.cut(cyl(5.4,9,(XP+d,YF-2,ZF),(0,1,0)))
    return s.cut(ties(XP,YF-2,YF+9,(ZF-26,ZF-15,ZF+4),w=22))
def stol_staly():      # przewody ida przy y ok. -16, obok slupka; petla ma 112 mm szerokosci
    z=ZF; s=box(210.1,-29,z-22,215.1,-5,z+22).union(box(XP-14,-12,z-22,215.1,-7,z+22)).union(box(204,-29,z-3,215.1,-7,z+3))
    for d in(-14,14): s=s.cut(cyl(5.4,30,(190,-20,z+d),(1,0,0)))
    return s.cut(ties(XP,-20,2,(z-15,z,z+15),w=22))
# 3. kotwa opaski: wloz wzdluz rowka, obroc o 90 st
def kotwa():       # z=0 to powierzchnia profilu, rowek w dol, wzdluz X po obroceniu; wydruk na boku
    s=box(-7,-5,0,7,5,5).cut(box(-3,-9,1.6,3,9,3.6)).cut(box(-3,-9,1.6,3,9,3.6))
    s=s.union(box(-2.45,-2.45,-2.05,2.45,2.45,.01)).union(box(-2.45,-4.6,-4.3,2.45,4.6,-2.0).edges('|X and <Z').chamfer(.8))
    return s
# 4. oslona rowka, 200 mm
def oslona():
    s=box(0,-4,0,200,4,1.2)
    for q in(-1,1):
        s=s.union(box(0,q*2.45-(.9 if q>0 else 0),-4,200,q*2.45+(0 if q>0 else .9),.1)).union(W('YZ').polyline([(q*2.4,-2),(q*2.75,-2.3),(q*2.75,-2.8),(q*2.4,-4)]).close().extrude(200))
    return s
# 5. przepust dzielony do scianki, dwie takie same polowki, otwor w sciance 26 mm
def przepust(d=13):
    s=box(-25,0,0,25,22,3).edges('|Z and >Y').fillet(5).union(cyl(d+7,12,(0,0,0)).intersect(box(-99,0,0,99,99,12)))
    s=s.cut(cyl(d,30,(0,0,-5))).cut(cyl(5.4,9,(-17.5,13,-2))).cut(cyl(5.4,9,(17.5,13,-2)))
    r=cyl(d+20,3.4,(0,0,7)).cut(cyl(d+4.6,9,(0,0,5))); return s.cut(r)
P['dystans_pleksi_15']=(box(-9,-15,0,9,15,15).cut(cyl(5.5,20,(0,0,-2))).edges('|Z').fillet(2),None)
P['wiazka_glowica']=(wiazka_glowica(),('X',90)); P['stol_petla_ruchomy']=(stol_ruchomy(),('X',90)); P['stol_petla_staly']=(stol_staly(),('X',90))
P['kotwa_opaski']=(kotwa(),('Y',90)); P['oslona_rowka_200']=(oslona(),('X',180)); P['przepust_polowka_13']=(przepust(),None); P['przepust_polowka_8']=(przepust(8),None)
def save(P,OUT):
    os.makedirs('cache/swiat',exist_ok=True)
    for n,(s,r) in P.items():
        cq.exporters.export(s,f'cache/swiat/{n}.step')
        assert s.val().isValid() and s.solids().size()==1,(n,s.solids().size())
        w=s
        if r: w=w.rotate((0,0,0),{'X':(1,0,0),'Y':(0,1,0)}[r[0]],r[1])
        b=w.val().BoundingBox(); w=w.translate((-b.xmin,-b.ymin,-b.zmin)); cq.exporters.export(w,f'{OUT}/{n}.step'); cq.exporters.export(w,f'{OUT}/{n}.stl',tolerance=.05,angularTolerance=.15)
        b=w.val().BoundingBox(); print(n,'%.0fx%.0fx%.0f mm, %.1f cm3'%(b.xlen,b.ylen,b.zlen,w.val().Volume()/1000))
if __name__=='__main__': save(P,OUT)
