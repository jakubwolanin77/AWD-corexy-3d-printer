# Parametryczne mocowania XY do druku z ASA.  freecadcmd parts.py
# Nadpisanie parametrow: zmienne srodowiskowe o tych samych nazwach, np. MOTOR_LEN=37 PROFILE_DROP=0 PLATE_T=5 OUT=parts_A37
import os,sys
def _p(n,d): return type(d)(os.environ.get(n,d))
MOTOR_LEN=_p('MOTOR_LEN',48.0); PROFILE_DROP=_p('PROFILE_DROP',18.5); PLATE_T=_p('PLATE_T',8.0); CARRIAGE=_p('CARRIAGE','H'); OUT=_p('OUT','parts_v2')
D3,D5=3.4,5.4            # otwory przelotowe
NUT_AF,NUT_H=8.2,4.6     # kieszen nakretki M5 (8.0 x 4.0 + luz)
HEAD5=10.0               # poglebienie pod leb/podkladke M5
PILOT_D=23.0             # otwor pod kolnierz fi22 i kolo fi16
FIT=0.15                 # luz do profilu
WALL=7.0; SLED_EAR_H=21.0; RAIL_T=12.0; EAR_C=31.9; EAR_W=16.5; LOCK=14.0; TRAVEL=8.0
ROLL_H,ROLL_GAP=12.0,17.3   # rolka + 2 podkladki 1 mm + luz
RHO=1.07e-3              # g/mm3 ASA
sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
import Mesh,MeshPart
sys.stdout.reconfigure(encoding='utf-8')
OD=os.path.join(W,OUT); os.makedirs(OD,exist_ok=True)
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
Zp=500-PROFILE_DROP; dz=Zp+16-506.25; zl,zu=ZL+dz,ZU+dz
DXL,DXP=0.0,0.0
AX,AZ=2.0,2.0            # regulacja silnikow w X i fasolek w profilach
RELP=0.5                 # odsadzenie przy slupkach (podkladki regulacyjne)
xRL,xFL,xFR,xRR,x23=XI['RL']+DXL,XI['FL']+DXL,XI['FR']+DXP,XI['RR']+DXP,518.9
xT22=-8.5
G0=2.0; Y_REAR=post_r-G0-MOT/2-TENSION; Y_FL=post_f+G0+MOT/2; Y_T23=post_f+G0+9.0; Y_FR=Y_T23+9.0+3.05+MOT/2
FO=BELT_W/2+3.5+PLATE_T; pbL,pfL,pbU,pfU=zl+FO-PLATE_T,zl+FO,zu+FO-PLATE_T,zu+FO
Ztop=599.85
P('Parametry: silnik %.0f, obnizenie %.2f, plyta %.1f, wozek %s | Zp %.2f paski %.2f/%.2f kolnierze %.2f/%.2f'%(MOTOR_LEN,PROFILE_DROP,PLATE_T,CARRIAGE,Zp,zl,zu,pfL,pfU))
P('Luz silnik-gorny profil: %.2f mm'%(Ztop-pfU-MOTOR_LEN))
def cy(d,h,p,ax_=Z): return Part.makeCylinder(d/2,h,p,ax_)
def fuse(L):
    s=L[0].multiFuse(L[1:]); return s.removeSplitter()
def cut(s,L): return s.cut(L).removeSplitter() if False else s.cut(Part.makeCompound(L)).removeSplitter()
def hexp(p,h,ax_=Z,flat=X):   # kieszen szesciokatna; flat = kierunek normalnej do sciany
    r=NUT_AF/math.sqrt(3); a=flat; b=ax_.cross(flat); pts=[]
    for i in range(7):
        t=math.radians(30+60*i); pts.append(p+a*(r*math.cos(t))+b*(r*math.sin(t)))
    return Part.Face(Part.makePolygon(pts)).extrude(ax_*h)
def exX(pts,x0,x1): # wielokat YZ wyciagniety po X
    q=[V(x0,a,b) for a,b in pts]; return Part.Face(Part.makePolygon(q+q[:1])).extrude(V(x1-x0,0,0))
def exY(pts,y0,y1):
    q=[V(a,y0,b) for a,b in pts]; return Part.Face(Part.makePolygon(q+q[:1])).extrude(V(0,y1-y0,0))
def slotY(d,x,y0,y1,z,h): return fuse([cy(d,h,V(x,y0,z)),cy(d,h,V(x,y1,z)),box(x-d/2,y0,z,x+d/2,y1,z+h)])
def nemaholes(x,y,z,h): return [cy(PILOT_D,h+2,V(x,y,z-1))]+[cy(D3,h+2,V(x+a*15.5,y+b*15.5,z-1)) for a in(-1,1) for b in(-1,1)]

def sl(d,p,ax_,h,al,a=2.0):   # fasolka: srednica, srodek, os, dlugosc, kierunek, +/-a
    b=ax_.cross(al); o=p-al*a-b*(d/2); q=[o,o+al*(2*a),o+al*(2*a)+b*d,o+b*d]
    return cy(d,h,p-al*a,ax_).fuse([cy(d,h,p+al*a,ax_),Part.Face(Part.makePolygon(q+q[:1])).extrude(ax_*h)])
def nemaholes(x,y,z,h): return [sl(PILOT_D,V(x,y,z-1),Z,h+2,X,AX)]+[sl(D3,V(x+a*15.5,y+b*15.5,z-1),Z,h+2,X,AX) for a in(-1,1) for b in(-1,1)]
def m3acc(x,y,pb,d=36): return [sl(7.0,V(x+a*15.5,y+b*15.5,pb-d),Z,d,X,AX) for a in(-1,1) for b in(-1,1)]
PARTS={}; ORI={}; SCREW={}; HD5=[]
def lep(n,p,ax_,al=None):      # podkladka fi10 + leb, z zakresem regulacji
    HD5.append((n,sl(10.0,p,ax_,6.0,al,2.0) if al else cy(10.0,6.0,p,ax_)))
lo=lambda a,b:(min(a,b),max(a,b))
def bx(xa,xb,y0,y1,z0,z1): a,b=lo(xa,xb); return box(a,y0,z0,b,y1,z1)
LK,LX,EWX=12.0,8.5,14.5    # blokada san od gory: +/-y, odsuniecie od osi napinania, brzeg ucha
def rear(tag,ax0,pb,side):
    ay=Y_REAR; pf=pb+PLATE_T; h=MOT/2; pw=h+AX+.4; z0=pb-FO+PLATE_T
    s=[box(ax0-pw-1,ay-h,pb,ax0+pw+1,ay+h,pf)]
    for q in(-1,1): s.append(bx(ax0+q*pw,ax0+q*(EAR_C+EWX),ay-h,ay+h,pb,pb+SLED_EAR_H))
    s=fuse(s); c=nemaholes(ax0,ay,pb,PLATE_T)+[box(ax0-pw,ay-h-1,pf,ax0+pw,ay+h+1,pb+SLED_EAR_H+1)]
    for q in(-1,1):
        xe=ax0+q*EAR_C
        for w in(-1,1): c.append(sl(D5,V(xe+q*LX,ay+w*LK,pb-1),Z,30,V(0,1,0),TRAVEL/2+.4))
        c+=[cy(D5,60,V(xe,ay-30,pb+15),Y),box(xe-NUT_AF/2,ay+4-NUT_H/2,pb+15-NUT_AF/math.sqrt(3),xe+NUT_AF/2,ay+4+NUT_H/2,pb+30)]
    PARTS[tag+'_sanie']=cut(s,c); ORI[tag+'_sanie']=(X,0)
    SCREW[tag+'_sanie']='4x M3x12 + podkladka (silnik), 4x M5x35 + podkladka OD GORY (blokada), 2x nakretka M5 (napinanie)'
    for nm,q in(('wewn',side),('zewn',-side)):
        prof=(10.0 if side>0 else 500.1) if nm=='wewn' else(-10.0 if side>0 else 520.1)
        f=prof+q*FIT; w=f+q*WALL; xe=ax0+q*EAR_C; e=xe+q*EWX; n=tag+'_wspornik_'+nm
        if nm=='zewn':
            rec=ax0+q*(8+3.5); w=rec+q*5.0
        th=abs(w-f); zb=Zp-19.5; zt=pb-4.8; zT=pb+34
        o=[(-60.3,zb),(9.8,zb)] if nm=='zewn' else [(-60.3,zb),(-10.9,zb),(-10.9,501.1),(9.8,501.1)]
        o+=[(9.8,zT),(-9.8,zT),(-9.8,zt),(-60.3,zt),(-60.3,Zp+26.5),(-51.5,Zp+17.7),(-51.5,Zp+3),(-60.3,Zp-3)]
        b=[exX(o,*lo(f,w)),bx(w-q,e,-60.3,-0.5,pb-RAIL_T,pb),bx(w-q,e,-9.8,-0.5,pb-1,pb+SLED_EAR_H)]
        for y0,y1,L in((-41.5,-32.8,abs(e-w)),(-13.3,-7.4,min(10.0,abs(e-w)))):
            b.append(exY([(w-q,pb-RAIL_T+1),(w+q*L,pb-RAIL_T+1),(w+q*L,pb-RAIL_T),(w,pb-RAIL_T-L),(w-q,pb-RAIL_T-L)],y0,y1))
        b=fuse(b); c=[]
        for y,z,al in((-53.5,Zp-10,Z),(-24,Zp-10,Z),(0,pb-17.2,Y),(0,pb+27,Y)):
            c.append(sl(D5,V(f-q,y,z),X*q,th+3,al)); 
            if th>WALL+.1: c.append(sl(10.8,V(f+q*WALL,y,z),X*q,th,al))
            lep(n,V(f+q*WALL,y,z),X*q,al)
        c.append(exY([(ax0+q*8,pb-4.8),(ax0+q*21.8,pb-4.8),(ax0+q*26.7,pb+.1),(ax0+q*8,pb+.1)],-62,-10.6))
        for w_ in(-1,1):
            yb=ay+w_*LK+TRAVEL/2; lep(n,V(xe+q*LX,yb,pb+SLED_EAR_H),Z); c+=[cy(D5,RAIL_T+2,V(xe+q*LX,yb,pb-RAIL_T-1)),hexp(V(xe+q*LX,yb,pb-RAIL_T-20),25,Z,X)]
        lep(n,V(xe,-0.5,pb+15),Y); c.append(cy(D5,14,V(xe,-12,pb+15),Y))
        if nm=='zewn': c.append(bx(f-q,rec,-70,-19.5,z0-10,z0+8))
        PARTS[n]=cut(b,c); ORI[n]=(Y,-90 if q>0 else 90)
        SCREW[n]='4x M5x14 + 2 podkladki + nakretka T (2 profil Y, 2 slupek), 2x nakretka M5 wcisnieta od dolu (blokada), 1x M5x45 (napinanie)'
rear('RL',xRL,pbL,1); rear('RR',xRR,pbU,-1)
def fl():
    x,y=xFL,Y_FL; pb,pf=pbU,pfU; zb=Zp-19.5; xo=-10-FIT; xi=10+FIT; ym=-445.0; n='FL_mocowanie'
    b=[box(-19,-499.9,pb,36,ym,pf),box(-19,-519.5,pb,xo,-456,pf),box(xi+.2,-519.8,501.1,40,-500.6,pf),box(xi+.2,-501,pb,36,-499,pf),
       box(-19,-519.5,zb,xo,-470,pf),
       exY([(xo-1,pb+1),(xo+11,pb+1),(xo+11,pb),(xo,pb-11),(xo-1,pb-11)],-500.0,-496.2)]
    c=nemaholes(x,y,pb,PLATE_T)+m3acc(x,y,pb)+[box(xo-RELP,-520,zb-1,xo+1,-499.95,pf+1)]
    for yy,z,al in((-490,Zp-10,Z),(-476.5,Zp-10,Z),(-510.1,Zp+10,Y),(-510.1,Zp+42,Y)): c.append(sl(D5,V(-20,yy,z),X,12,al)); lep(n,V(-19,yy,z),X*-1,al)
    for xx in(17.5,31): c+=[sl(D5,V(xx,-510.2,499),Z,60,Y),sl(10.8,V(xx,-510.2,508.1),Z,60,Y)]
    PARTS[n]=cut(fuse(b),c); ORI[n]=(X,180); SCREW[n]='4x M3x12 + podkladka (silnik), 4x M5x16 + 2 podkladki (profil Y, slupek), 2x M5x14 + podkladka (profil przedni) + nakretki T; pod stopke 1 mm podkladek'
fl()
def fr():
    x,y=xFR,Y_FR; pb,pf=pbL,pfL; zb=Zp-19.5; xo=520.1+FIT; xi=500.1-FIT; xw=527.25; ya,yb=-480.0,-431.0; n='FR_mocowanie'
    b=[box(475.5,-477.1,pb,519.6,yb,pf),box(xi-11,ya,pb,503,-470,pf),
       exY([(515.5,pf-.5),(515.5,496),(xo,491.2),(xo,zb),(xw,zb),(xw,517.5),(519.6,525.15),(519.6,pf-.5)],ya+2,yb),
       box(xo,ya,zb,xw,-470,510),
       exX([(-470,480),(-470,zb),(-480,zb-10),(-507,425),(-519.5,425),(-519.5,441.5),(-481,480)],xo,xw),
       exY([(509.9,pb+1),(516,pb+1),(516,pb-11),(509.9,pb-1)],ya+2,yb),box(515,ya+2,pb,519.6,-477,pf),
       box(xi-11,-444.85,zb,xi,yb,pb+1),box(xi-11,ya,zb,xi,-468,pb+1)]
    c=nemaholes(x,y,pb,PLATE_T)+m3acc(x,y,pb)+[box(470,y-PILOT_D/2,pb-1,x,y+PILOT_D/2,pf+1),box(xo-1,-520,420,xo+RELP,-499.95,Zp),cy(24.2,20,V(x23,Y_T23,zu-9.5))]
    for yy,z,al in((-472,Zp-10,Z),(-440,Zp-10,Z),(-509.6,437,Y)): c.append(sl(D5,V(xo-1,yy,z),X,12,al)); lep(n,V(xw,yy,z),X,al)
    for yy in(-438,-474): c.append(sl(D5,V(xi-12,yy,Zp-10),X,14,Z)); lep(n,V(xi-11,yy,Zp-10),X*-1,Z)
    PARTS[n]=cut(fuse(b),c); ORI[n]=(X,180); SCREW[n]='4x M3x12 + podkladka (silnik), 3x M5x14 + 2 podkladki (profil Y, slupek), 2x M5x18 + 2 podkladki (profil Y od srodka) + nakretki T'
fr()
def t22():
    x,y=xT22,Y_FR; g=ROLL_GAP/2; a,b_=zl-g,zl+g; n='t022_blok'; L=-16.15
    b=[box(-10,-499.6,Zp+.05,10,-488,Zp+43),box(-10,-490,Zp+.05,10,-443.5,a),box(L,-467,Zp+.05,-9,-444.5,a),box(L,-467,493,-9,-433,a),box(-10,-444.5,493,10,-433,a),
       box(-10.6,-443.9,a-1,-2.6,-433,b_+1),box(-10,-443.9,a-1,10,-433,526.4),box(L,-465,b_,-2.6,-433,b_+7)]
    c=[cy(D5,70,V(x,y,a-20)),box(L-1,y-NUT_AF/2,a-10,x+NUT_AF/math.sqrt(3),y+NUT_AF/2,a-10+NUT_H),sl(D5,V(0,-501,Zp+35),Y,14,X),sl(10.8,V(0,-489.7,Zp+35),Y,3,X),
       box(-7.6,-444.5,Zp,7.6,-432,493)]
    lep(n,V(x,y,b_+7),Z); lep(n,V(0,-488,Zp+35),Y,X)
    for yy in(-484.2,-471.5): c+=[sl(D5,V(0,yy,Zp-1),Z,12,X),sl(10.8,V(0,yy,Zp+8),Z,40,X)]; lep(n,V(0,yy,Zp+8),Z,X)
    PARTS[n]=cut(fuse(b),c); ORI[n]=(Y,-90); SCREW[n]='1x M5x40 + nakretka (os rolki) + 2 podkladki 1 mm + ok. 3 mm podkladek regulacyjnych, 2x M5x14 (z gory), 1x M5x16 z lbem kulistym ISO 7380 (slupek) + podkladka + nakretka T'
t22()
def t23():
    x,y=x23,Y_T23; g=ROLL_GAP/2; a,b_=zu-g,zu+g; x0=490.3; ya,yb=-499.6,-482.0; xk=527.9; n='t023_blok'
    b=[box(x0,ya,Zp+.05,xk,yb,a),box(x0,-490.8,a-1,506,yb,b_+1),box(x0,ya,b_,xk,yb,b_+7.5),box(x0,ya,b_,519.9,ya+5.3,b_+26),box(x0,ya,Zp-19.5,500.1-FIT,yb,Zp+1)]
    c=[sl(D5,V(x,y,a-20),Z,70,X),box(x-2-NUT_AF/math.sqrt(3),y-NUT_AF/2,a-10,xk+1,y+NUT_AF/2,a-10+NUT_H),
       sl(D5,V(510.1,-501,b_+18),Y,30,X),sl(D5,V(510.1,-501,Zp+16),Y,30,X),sl(10.8,V(510.1,ya+6,Zp+16),Y,30,X),
       sl(D5,V(x0-1,-491,Zp-10),X,14,Z),sl(10.8,V(x0-1,-491,Zp-10),X,3.6,Z)]
    lep(n,V(x,y,b_+7.5),Z,X); lep(n,V(510.1,ya+5.3,b_+18),Y,X); lep(n,V(510.1,ya+6,Zp+16),Y,X)
    PARTS[n]=cut(fuse(b),c); ORI[n]=(Y,-90); SCREW[n]='1x M5x40 + nakretka (os rolki) + 2 podkladki 1 mm + ok. 3 mm podkladek regulacyjnych, 2x M5x12 (slupek), 1x M5x14 + 2 podkladki (profil Y), nakretki T'
t23()
# ---------- UCHWYTY GANTRY: osie rolek i gniazdo belki bez zmian ----------
# >>> PO POMIARZE BELKI ZMIEN TYLKO TE LICZBY (srodki otworow od konca belki, mm) <<<
OTW_L=(_p('L1',7.05),_p('L2',20.05))      # od lewego konca
OTW_P=(_p('P1',7.35),_p('P2',20.35))      # od prawego konca
BELKA_L=_p('BELKA_L',500.0)                # dlugosc belki (model 500)
GNIAZDO_LUZ=_p('GNIAZDO_LUZ',1.0)          # luz belki do scianki gniazda na strone
FAS=_p('FAS',1.0)                          # fasolki +/- wzdluz belki
BELKA_SR=_p('BELKA_SR',253.15)             # srodek belki; -0,6 mm wzgledem modelu, zeby pasek z obu stron mial po 2,15 mm
BELKA_X=(BELKA_SR-BELKA_L/2,BELKA_SR+BELKA_L/2); GH={}
def stopL(s):   # wypelnienie gniazda do scianki oddalonej o GNIAZDO_LUZ od konca belki
    x=BELKA_X[0]-GNIAZDO_LUZ; return [box(-4.5,-232.1,531.5,x,-212.2,541.2)] if x>-3.4 else []
def stopP(s):
    x=BELKA_X[1]+GNIAZDO_LUZ; return [box(x,-232.1,517.5,511.7,-212.2,534.6)] if x<510.6 else []
hz=sh('Body180').BoundBox.ZMin; hy=(-236.35,-211.35); MINW=2.2
def vcyl(s,y0,y1,dmin,dmax):
    o=[]
    for f in s.Faces:
        c=f.Surface
        if type(c).__name__=='Cylinder' and abs(c.Axis.z)>.999 and y0<c.Center.y<y1 and dmin<=2*c.Radius<=dmax: b=f.BoundBox; o.append((c.Center.x,c.Center.y,2*c.Radius,b.ZMin,b.ZMax))
    return o
def handle(name,want,extra,cuts):
    s=sh(name).copy(); q=vcyl(s,-224.5,-223,4.5,9.5); xs=sorted({round(t[0],1) for t in q}); assert len(xs)==2,xs
    fill=[cy(d+.2,z1-z0,V(x,y,z0)) for x,y,d,z0,z1 in q]; drill=[]
    for x,y,d,z0,z1 in q: drill.append(sl(d,V(sorted(want)[xs.index(round(x,1))],y,z0-(.01 if d<8 else 0)),Z,z1-z0+(.02 if d<8 else 0),X,FAS))
    ro=[t for t in vcyl(s,-268,-240,8.6,9.6)]
    boss=[cy(d+2*MINW,min(z1,hz+11.2)-z0,V(x,y,z0)) for x,y,d,z0,z1 in ro if z0<hz+1]; drill+=[cy(d,z1-z0,V(x,y,z0)) for x,y,d,z0,z1 in ro]
    # otwory walkow rolek (srednice mniejsze) odtworz po dodaniu materialu
    drill+=[cy(d,z1-z0,V(x,y,z0)) for x,y,d,z0,z1 in vcyl(s,-268,-240,2.5,8.5) if any(abs(x-a[0])<.1 and abs(y-a[1])<.1 for a in ro)]
    P(name,'otwory belki X',xs,'->',[round(v,2) for v in sorted(want)],'| gniazda rolek pogrubione:',len(boss))
    s=s.fuse(fill+boss+extra(s)).removeSplitter(); return cut(s,drill+cuts)
def exL(hl):
    zt1=hl.BoundBox.ZMax; TB=max(f.BoundBox.ZMin for f in hl.Faces if type(f.Surface).__name__=='Plane' and f.normalAt(0,0).z<-.99 and f.Area>100)
    e=[cy(4.3,t,V(a,b,hz)) for a,t in((-15.35,11.2),(9.65,10.8)) for b in hy]
    e+=stopL(hl)
    e.append(box(28,-219,hz,43.0,-211.65,hz+10.8))   # zderzak krancowki Y
    for z0,z1 in((hz,hz+10.8),(TB,zt1)): e+=[box(12,-214,z0,20.5,-204.5,z1),box(12,-245,z0,20.5,-233.5,z1)]
    return e
c=[]
for a,t in((-12.5,11.2),(12.5,10.8)):
    for b in hy:
        c+=[sl(D3,V(a,b,hz-1),Z,t+2,X,1.5),sl(6.8,V(a,b,hz+t),Z,6.0,X,1.5)]
        if a>0: c.append(sl(5.0,V(a,b,hz+t),Z,60,X,1.5))
hn=handle('Body180',[BELKA_X[0]+v for v in OTW_L],exL,c); hp=handle('Body181',[BELKA_X[1]-v for v in OTW_P],lambda s:stopP(s)+[box(474.6,-231,hz,477.5,-216.5,hz+10.8)],[box(503.2,-239.5,534.85,508.8,-200,547.85),box(515.3,-270,534.85,520,-200,547.85)])   # wybrania: pasek 2 mm z kazdej strony
for k,n,h_,t in(('L','uchwyt_gantry_lewy_v2',hn,'4x M3x16 + 2-3 podkladki, najwyzej 4 mm gwintu w wozku MGN15H, pozostale sruby jak dotad'),('P','uchwyt_gantry_prawy_v2',hp,'sruby jak dotad')):
    h_.translate(V(0,0,dz)); PARTS[n]=h_; ORI[n]=(X,0); SCREW[n]=t; GH['uchwyt '+k]=h_
for nm,h_,xa in(('Body180',hn,-25),('Body181',hp,470)):
    _z=Part.makeBox(70,70,30,V(xa,-270,hz+17.2+dz)); _o=sh(nm).copy(); _o.translate(V(0,0,dz))
    P('strefa belki i rolek %s: ubylo %.1f mm3, przybylo %.1f mm3'%(nm,_o.common(_z).cut(h_).Volume,h_.common(_z).cut(_o).Volume))
# ================= KONTROLA =================
fails=0
def chk(ok,*a):
    global fails
    if not ok: fails+=1
    P('OK  ' if ok else 'BLAD',*a)
chk(pfU+MOTOR_LEN<=Ztop-.5,'silnik gorny pod profilem')
chk(FO>=PUL_HALF+2.5,'kolnierz silnika nad kolem, odsuniecie %.1f'%FO)
def sil(x,y,pf,z,dx=0):
    x+=dx
    return _sil(x,y,pf,z)
def _sil(x,y,pf,z): return {'silnik':sq(x,y,pf,pf+MOTOR_LEN),'kolo':fuse([cy(16,2*PUL_HALF,V(x,y,z-PUL_HALF)),cy(16,PUL_HUB+.1,V(x,y,z+PUL_HALF-.1))]),'kolnierz':cy(22,2,V(x,y,pf-2))}
def scr(x,y,pb): return Part.makeCompound([cy(5.5,3.2,V(x+a*15.5,y+b*15.5,pb-3.2)) for a in(-1,1) for b in(-1,1)])
fr_={k:mv(v) for k,v in FRAME.items()}
for k in fr_:
    if k.split()[-1] in('Body009','Body012'): fr_[k].translate(V(0,0,-PROFILE_DROP))
r=R_PITCH
CL=58.8 if CARRIAGE=='H' else 42.1
rails={'szyna %s'%s:box(x-7.5,-441.5,Zp,x+7.5,-41.5,Zp+10) for s,x in(('L',0),('P',510.1))}
cars={'wozek %s'%s:box(x-16,-223.8-CL/2,Zp+4,x+16,-223.8+CL/2,Zp+16) for s,x in(('L',0),('P',510.1))}
rol={'t022':cy(18,12,V(xT22,Y_FR,zl-6)),'t023':cy(18,12,V(x23,Y_T23,zu-6))}
def world(t):
    yr=Y_REAR+t; M={}
    for k,x,y,pf,z,pb in(('RL',xRL,yr,pfL,zl,pbL),('FR',xFR,Y_FR,pfL,zl,pbL),('RR',xRR,yr,pfU,zu,pbU),('FL',xFL,Y_FL,pfU,zu,pbU)):
        for n,s in sil(x,y,pf,z).items(): M[n+' '+k]=s
        M['sruby M3 '+k]=scr(x,y,pb)
    B={'pasek dol lewy':run((xRL-r,yr),(xT22-r,Y_FR),1,zl),'pasek dol przod':run((xT22,Y_FR-r),(xFR,Y_FR-r),1,zl),'pasek gora prawy':run((xRR+r,yr),(x23+r,Y_T23),-1,zu),'pasek gora przod':run((xFL,Y_FL-r),(x23,Y_T23-r),1,zu)}
    gy=GRT[1]
    B.update({'pasek RL-gantry':run((xRL+r,yr),(xRL+r,-250),-1,zl),'pasek FR-gantry':run((xFR+r,Y_FR),(xFR+r,gy),1,zl),'pasek FL-gantry':run((xFL-r,Y_FL),(xFL-r,gy),-1,zu),'pasek RR-gantry':run((xRR-r,yr),(xRR-r,-250),1,zu)})
    return M,B
NEW={n:s for n,s in PARTS.items() if 'gantry' not in n}
def at(n,t): return mv(PARTS[n],0,t) if n.endswith('sanie') else PARTS[n]
for n,s in PARTS.items():
    bb=s.BoundBox
    chk(s.isValid() and len(s.Solids)==1 and s.isClosed() and s.Volume>0,'bryla',n,'waznosc',s.isValid(),'bryl',len(s.Solids),'zamknieta',s.isClosed())
ncol=0;mind={}
for t in(0.0,TRAVEL):
    M,B=world(t); env={**fr_,**rails,**M,**B,**rol}
    for n in NEW:
        a=at(n,t)
        for m,o in env.items():
            v=hit(a,o,0.3)
            if v: ncol+=1; chk(False,'kolizja t=%g %s x %s %.1f mm3 %s'%(t,n,m,v,[round(q,1) for q in(lambda b:(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax))(a.common(o).BoundBox)]))
            elif m.split()[0] in('pasek','kolo','t022','t023'):
                p,q=a.BoundBox,o.BoundBox; p.enlarge(3)
                if p.intersect(q):
                    d=a.distToShape(o)[0]
                    if d<mind.get((n,m),9): mind[(n,m)]=d
        for n2 in NEW:
            if n2>n:
                v=hit(a,at(n2,t),0.3)
                if v: ncol+=1; chk(False,'kolizja t=%g %s x %s %.1f mm3'%(t,n,n2,v))
for (n,m),d in sorted(mind.items(),key=lambda q:q[1])[:12]: P('  luz %.2f mm: %s - %s'%(d,n,m))
for t in(0.0,TRAVEL):
    M,B=world(t); env={**fr_,**M,**B,**rol,**{n:at(n,t) for n in NEW}}
    for i,(n,h_) in enumerate(HD5):
        for m,o in env.items():
            if m==n or m.startswith('sruby'): continue
            v=hit(h_,o,0.5)
            if v: ncol+=1; chk(False,'leb M5 t=%g %s nr %d x %s %.1f mm3'%(t,n,i,m,v))
        for j,(n2,h2) in enumerate(HD5):
            if j>i and t==0 and (n!=n2) and hit(h_,h2,0.5): ncol+=1; chk(False,'leb x leb',n,n2)
# leb i podkladka musza miec wolne miejsce takze we wlasnej czesci, na calej dlugosci wkrecania 25 mm
for i,(n,h_) in enumerate(HD5):
    v=hit(h_,PARTS[n],.3)
    if v: ncol+=1; b_=h_.BoundBox; chk(False,'leb M5 w materiale: %s nr %d %.1f mm3 przy (%.0f,%.0f,%.0f)'%(n,i,v,b_.Center.x,b_.Center.y,b_.Center.z))
# regulacja silnikow w X: +/-2
for k,x,y,pf,z,pb,n in(('RL',xRL,Y_REAR,pfL,zl,pbL,'RL_sanie'),('FR',xFR,Y_FR,pfL,zl,pbL,'FR_mocowanie'),('RR',xRR,Y_REAR,pfU,zu,pbU,'RR_sanie'),('FL',xFL,Y_FL,pfU,zu,pbU,'FL_mocowanie')):
    for dx in(-AX,AX):
        for m,o in {**_sil(x+dx,y,pf,z),'sruby M3':scr(x+dx,y,pb)}.items():
            for n2 in NEW:
                v=hit(o,PARTS[n2],.3)
                if v: ncol+=1; chk(False,'regulacja X %+.0f: %s %s x %s %.1f'%(dx,m,k,n2,v))
P('luzy ponizej 3 mm (czesc nieruchoma do paska / kola / rolki; bez wlasnego kola i wlasnej rolki):')
for (n,m),d in sorted(mind.items(),key=lambda q:q[1]):
    t=m.split()[-1]
    if d<3 and not(m.startswith('kolo') and n.startswith(t) and ('sanie' in n or 'mocowanie' in n)) and not n.startswith(m): P('  LUZ %.2f mm: %s - %s'%(d,n,m))
M,B=world(0)
for m,o in M.items():
    if m.split()[0]!='silnik': continue
    for n,q in {**B,**rol}.items():
        d=o.distToShape(q)[0]
        if d<3.5: P('  silnik-pasek/rolka %.2f mm: %s - %s'%(d,m,n))
# gantry
G={**GH,**cars}
for n in('Body183','Body186','Body188','Body189'):
    s=sh(n).copy(); s.translate(V(0,0,dz)); G['rolka '+n]=s
hd={k:mv(v) for k,v in HEAD.items()}
for v in hd.values(): v.translate(V(0,0,dz))
bed=N['Body104']['bbox']; nz_=N['Part__Feature739']['bbox']; nx=(nz_[0]+nz_[3])/2
for t in(0.0,TRAVEL):
    M,B=world(t); O={**{'leb %d %s'%(i,n):h_ for i,(n,h_) in enumerate(HD5)},**{n:at(n,t) for n in NEW},**M,**rol}
    LIM={}
    for sg in(-1,1):
        LIM[sg]=first(G,O,1,sg,200); hx={k+' %d'%dx:mv(v,dx,0) for k,v in hd.items() for dx in(bed[0]-nx-2,0,bed[3]-nx+2)}
        h=first(hx,O,1,sg,200); P('t=%g kierunek Y%+d: gantry %.1f mm (%s); glowica %.1f mm (%s)'%(t,sg,LIM[sg][0],LIM[sg][1],h[0],h[1])); 
        if h[0]<LIM[sg][0]: LIM[sg]=h
    a_,b_=-LIM[-1][0],LIM[1][0]; P('t=%g SKOK Y do styku %.1f mm; z marginesem 3 mm z obu stron %.1f mm (dy %.1f..%.1f)'%(t,b_-a_,b_-a_-6,a_+3,b_-3))
    lat={}
    for i in range(9):
        dy=a_+3+(b_-a_-6)*i/8
        for m,g in G.items():
            gg=mv(g,0,dy); p=gg.BoundBox; p.enlarge(3)
            for n,o in {**{n:at(n,t) for n in NEW},**rails,**fr_}.items():
                if n.startswith('szyna') and m.startswith('wozek'): continue
                if p.intersect(o.BoundBox):
                    d=gg.distToShape(o)[0]; 
                    if d<lat.get((m,n),(9,))[0]: lat[(m,n)]=(d,dy)
    for q_,(d,dy) in sorted(lat.items(),key=lambda e:e[1][0]):
        if d<3: P('  LUZ ruchomy %.2f mm: %s - %s przy dy %.0f'%(d,q_[0],q_[1],dy))
        if d<.05: ncol+=1
chk(ncol==0,'kolizje razem',ncol)
# eksport
tm=0
for n,s in PARTS.items():
    s.exportStep(os.path.join(OD,n+'.step'))
    q=s.copy(); a,ang=ORI[n]
    if ang: q.rotate(V(0,0,0),a,ang)
    bb=q.BoundBox; q.translate(V(-bb.XMin,-bb.YMin,-bb.ZMin)); bb=q.BoundBox
    m=MeshPart.meshFromShape(Shape=q,LinearDeflection=0.05,AngularDeflection=0.3); m.write(os.path.join(OD,n+'.stl'))
    bott=sum(f.Area for f in q.Faces if f.BoundBox.ZMax<.01)
    over=sum(f.Area for f in q.Faces if type(f.Surface).__name__=='Plane' and f.BoundBox.ZMin>.05 and f.normalAt(0,0).z<-.99)
    g=s.Volume*RHO; tm+=g
    ok=m.isSolid() and not m.hasNonManifolds() and not m.hasSelfIntersections()
    chk(ok and abs(m.Volume-s.Volume)/s.Volume<.01,'STL',n)
    P('CZESC %s | druk %.1f x %.1f x %.1f mm | %.0f g (pelna) | styk ze stolem %.0f mm2, poziome nawisy %.0f mm2 | %s'%(n,bb.XLength,bb.YLength,bb.ZLength,g,bott,over,SCREW.get(n,'')))
P('MASA razem %.0f g'%tm); P('WYNIK: bledow',fails)
if OUT=='parts_v2':
    import Import
    d=App.newDocument('layout'); T={}; M,B=world(0)
    def grp(g,it):
        o_=d.addObject('App::DocumentObjectGroup',g)
        for l,s in it:
            o=d.addObject('Part::Feature','S'); o.Label=l; o.Shape=s; o_.addObject(o); v,f=s.tessellate(.4); T[g+'|'+l]=([[round(q,2) for q in w] for w in v],f)
    grp('Rama',fr_.items()); grp('Szyny',list(rails.items())+list(cars.items())); grp('Mocowania',NEW.items()); grp('Gantry',list(GH.items())); grp('Silniki',M.items()); grp('Rolki',rol.items()); grp('Paski',B.items())
    d.recompute(); d.saveAs(os.path.join(W,'layout_parts_v2.FCStd')); json.dump(T,open(os.path.join(W,'cache','parts_mesh_v2.json'),'w'))
open(os.path.join(OD,'kontrola.txt'),'w',encoding='utf-8').write('\n'.join(out)); sys.stdout.flush(); os._exit(0)
