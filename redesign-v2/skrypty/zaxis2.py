# Os Z: mocowania silnikow, ramiona z podparciem kinematycznym, gorne lozyska srub, narozniki stolu. freecadcmd zaxis.py
import sys,os,traceback,glob; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
from common_out import *
sys.stdout.reconfigure(encoding='utf-8')
# ---------- PARAMETRY ----------
PROFILE_DROP=18.50; NOZZLE=491.70; BED_SHIFT=13.9
ZMOT=40.0; SHAFT_Z=24.0; COUP_L,COUP_D=25.0,23.2; SCREW_L=float(os.environ.get('SRUBA','350')); DL=SCREW_L>360; RAIL_UP=14.0 if DL else 0.0
NUT=(34.0,12.0,33.0); NUT_BZ=10.0        # klocek nakretki szer/grub/wys, wys. srub M5 (rozstaw 20)
CAR_L=58.8                               # wozki Z: otwory 25x25 = MGN15H
D3,D4,D5=3.4,4.5,5.4; HEAD5=10.0
S1=(74.1,-436.9); S2=(510.1-74.1,-436.9); S3=(260.2,-113.0)
BEARING=(8.0,22.0,7.0); SEAT=22.6        # 608, 0,3 mm luzu promieniowego
BALL,PIN,PIN_L=10.0,5.0,20.0; MAG=(10.2,5.2)
rep=Rep(); X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def cy(d,h,p,a=Z): return Part.makeCylinder(d/2,h,p,a)
def sl(d,p,ax_,h,al,a=2.0):
    b=ax_.cross(al); o=p-al*a-b*(d/2); q=[o,o+al*(2*a),o+al*(2*a)+b*d,o+b*d]
    return cy(d,h,p-al*a,ax_).fuse([cy(d,h,p+al*a,ax_),Part.Face(Part.makePolygon(q+q[:1])).extrude(ax_*h)])
def fuse(L): return L[0].multiFuse(L[1:]).removeSplitter()
def cut(s,L): return s.cut(Part.makeCompound(L)).removeSplitter()
def pz(pts,z0,z1): q=[V(a,b,z0) for a,b in pts]; return Part.Face(Part.makePolygon(q+q[:1])).extrude(V(0,0,z1-z0))
def pxz(pts,y0,y1): q=[V(a,y0,b) for a,b in pts]; return Part.Face(Part.makePolygon(q+q[:1])).extrude(V(0,y1-y0,0))
def pyz(pts,x0,x1): q=[V(x0,a,b) for a,b in pts]; return Part.Face(Part.makePolygon(q+q[:1])).extrude(V(x1-x0,0,0))
MX=510.1/2
def mir(s): return s.mirror(V(MX,0,0),X)
# ---------- WYSOKOSCI ----------
scr0=ZMOT+SHAFT_Z; scr1=scr0+SCREW_L; cp0,cp1=scr0-COUP_L/2,scr0+COUP_L/2
zbear=scr1-1-BEARING[2]; zh0=zbear-3.0                    # spod gniazda
ntmax=min(zh0-3.0,445.5+RAIL_UP-CAR_L/2+13.0) if DL else zh0-3.0; ntmin=cp1+3.0+NUT[2]; STROKE=ntmax-ntmin
OFF=NOZZLE+1.5-ntmax                                      # gora stolu nad gora nakretki
FB=OFF-36.3                                               # spod ramy stolu nad gora nakretki
CT=FB-BALL-5.3-2.5+3.0                                    # gora kolumny
rep.P('SRUBA Z %.1f..%.1f sprzeglo %.1f..%.1f gniazdo od %.1f'%(scr0,scr1,cp0,cp1,zh0))
rep.P('SKOK Z %.1f mm; gora stolu %.1f..%.1f (dysza %.2f); gora stolu nad nakretka %.1f'%(STROKE,ntmin+OFF,ntmax+OFF,NOZZLE,OFF))
# geometria w polozeniu odniesienia: gora nakretki z=0
nb=-NUT[2]; cc=-13.0 if DL else nb+NUT[2]/2+16.0
P1=(114.2,-426.5); P2=(510.1-114.2,-426.5); P3=(254.15,-146.5+0.0)
CEN=((P1[0]+P2[0]+P3[0])/3,(P1[1]+P2[1]+P3[1])/3)
def seat(p):   # rowek V z dwoch kolkow skierowany do srodka
    d=V(CEN[0]-p[0],CEN[1]-p[1],0).normalize(); n=V(-d.y,d.x,0); zc=FB-BALL-5.3; L=[]
    for q in(-1,1): L.append(cy(PIN+.1,PIN_L+.4,V(p[0],p[1],zc)+n*(5.3*q)-d*(PIN_L/2+.2),d))
    for q in(-1,1):   # wyjscie rowka do gory
        a=V(p[0],p[1],zc)+n*(5.3*q); w=[a+n*(PIN/2*.9)+d*10.2,a-n*(PIN/2*.9)+d*10.2,a-n*(PIN/2*.9)-d*10.2,a+n*(PIN/2*.9)-d*10.2]
        L.append(Part.Face(Part.makePolygon(w+w[:1])).extrude(V(0,0,8)))
    L.append(cy(MAG[0],30,V(p[0],p[1],CT-1.7-MAG[1]))) 
    pins=[cy(PIN,PIN_L,V(p[0],p[1],zc)+n*(5.3*q)-d*(PIN_L/2),d) for q in(-1,1)]
    return L,pins
EAR0,EAR1=FB-30.8,FB-18.8; DOC_L=17.0; Q1=(P1[0],P1[1]+18); Q3=(P3[0]+18,P3[1])      # polka pod sprezyne, dlugosc sprezyny po napieciu
def docisk(p):
    x,y=p; q=lambda d,h,z: cy(d,h,V(x,y,z))
    return fuse([q(5,55.4,FB-55.5),q(10,1,FB-8.5),q(9.3,4,FB-12.5),q(10,DOC_L,EAR0-DOC_L-.02),q(10,1,EAR0-DOC_L-1),q(9.3,5,EAR0-DOC_L-6)])
def docc(p): return [cy(9,200,V(p[0],p[1],nb-1)),cy(14.5,EAR0-nb+1,V(p[0],p[1],nb-1))]
def arm_front():
    sx,sy=S1; w0,w1=sy-NUT[1]/2-10,sy-NUT[1]/2
    b=[pz([(26.2,-529),(34.2,-529),(60,w0),(124,w0),(124,w1),(26.2,w1)],nb,nb+8),
       box(26.2,-529,nb,34.2,-493.5,max(cc+20,-.5)), box(26.2,-494,nb,34.2,w1,-.5), box(26.2,w0,nb,124,w1,-.5),
       box(96,w0,nb,124,-412,CT),box(102,-416,nb,126.4,-396.5,EAR1)]
    s=fuse(b); L,pins=seat(P1); c=L+docc(Q1)
    for y in(-523.0,-498.05):
        for z in(cc-12.5,cc+12.5): c.append(cy(D3,20,V(20,y,z),X)); c.append(cy(6.5,40,V(31.2,y,z),X))
    for x in(sx-10,sx+10): c.append(sl(D5,V(x,w0-2,nb+NUT_BZ),Y,14,X,1.0))
    c+=[box(sx-NUT[0]/2-.3,w1-.01,nb-1,sx+NUT[0]/2+.3,w1+20,5),cy(14.2,60,V(sx,sy,nb-1))]
    return cut(s,c),pins
def arm_rear():
    sx,sy=S3; y0=-160.5; yc=-131.0; xa,xb=sx-NUT[0]/2-.5,sx+NUT[0]/2+.5; w0,w1=sy+NUT[1]/2,sy+NUT[1]/2+10
    b=[box(xa-12.5,yc-1,nb,xa,-46.2,-.5),box(xb,yc-1,nb,xb+7,-46.2,-.5),box(xa-7,w0,nb,xb+7,w1,-.5),
       box(206.5,-54.2,nb,xb+7,-46.2,-.5),box(206.5,-54.2,nb,242.0,-46.2,max(cc+20,-.5)),
       box(xa-7,w0,nb,xb+7,-46.2,nb+8),pz([(206.5,-54.2),(xa-6,-90),(xa-6,-54.2)],nb,nb+8),
       pz([(xa-7,yc-1),(240.0,y0),(268.3,y0),(xb+7,yc-1),(xb+7,yc+5),(xa-7,yc+5)],nb,-.5),box(240,y0,nb,268.3,yc,CT),box(262,-158.5,nb,284.7,yc,EAR1)]
    s=fuse(b); L,pins=seat(P3); c=L+docc(Q3)
    for x in(212.75,237.7):
        for z in(cc-12.5,cc+12.5): c.append(cy(D3,20,V(x,-60,z),Y)); c.append(cy(6.5,120,V(x,-171.2,z),Y))
    for x in(sx-10,sx+10): c.append(sl(D5,V(x,w0-2,nb+NUT_BZ),Y,14,X,1.0))
    c+=[cy(10.6,42.8,V(x_,w1,nb+NUT_BZ),Y) for x_ in(sx-10,sx+10)]; c+=[box(xa+.2,yc+5.5,nb-1,xb-.2,w0+.01,5),cy(14.2,60,V(sx,sy,nb-1))]
    return cut(s,c),pins
def motor_front():
    sx,sy=S1; h=21.4; t=6.0; z0,z1=ZMOT,ZMOT+t
    out=[(-9.8,-499.9),(-9.8,-404),(26,-404),(sx+h+7,sy+h+7-.0),(sx+h+7,-519.8),(10.2,-519.8),(10.2,-499.9)]
    b=[pz(out,z0,z1),box(-9.8,-499.9,20.1,9.8,-404,z1),box(22,-519.8,20.1,sx+h+7,-500.4,z1),
       box(sx-h-7,-500,1,sx-h,sy+h+7,z1),box(sx+h,-500,1,sx+h+7,sy+h+7,z1),box(sx-h-7,sy+h,1,sx+h+7,sy+h+7,z1),
       box(10.15,-445,1,sx-h,-437,z1),box(10.15,-480,1,18.15,-404,z1),box(sx-h-7,-499.9,1,sx+h+7,-492,z1)]
    s=fuse(b); c=[cy(23,30,V(sx,sy,30)),box(sx-h,sy-h,0,sx+h,sy+h,z0),box(9,-519.9,44,22.5,-501,60),box(sx-h,-491.9,0,sx+h,sy-h+.1,z0)]
    for a in(-1,1):
        for q in(-1,1): c.append(cy(D3,20,V(sx+a*15.5,sy+q*15.5,35)))
    for x,y,al in((0,-485,X),(0,-420,X),(38,-510.1,Y),(88,-510.1,Y)): c+=[sl(D5,V(x,y,15),Z,40,al),sl(10.8,V(x,y,27.5),Z,40,al)]
    for y in(-468,-416): c+=[sl(D5,V(9,y,10),X,12,Z)]
    return cut(s,c)
def motor_rear():
    sx,sy=S3; h=21.4; t=6.0; z0,z1=ZMOT,ZMOT+t; xa,xb=sx-h-7,sx+h+7
    b=[box(xa,sy-h-7,z0,xb,-10.2,z1),box(236,-10.5,20.1,xb,9.8,z1),box(xa,sy-h-7,1,xa+7,-10.2,z1),box(xb-7,sy-h-7,1,xb,-10.2,z1),
       box(xa,sy-h-7,1,xb,sy-h,z1),box(xa,sy+h,1,xb,sy+h+7,z1),box(xa,-18.2,1,xb,-10.2,z1)]
    s=fuse(b); c=[cy(23,30,V(sx,sy,30)),box(205,-46,0,235.4,20,60)]
    for a in(-1,1):
        for q in(-1,1): c.append(cy(D3,20,V(sx+a*15.5,sy+q*15.5,35)))
    for x in(246,276): c+=[sl(D5,V(x,-.2,15),Z,40,Y),sl(10.8,V(x,-.2,27.5),Z,40,Y),sl(D5,V(x,-20,10),Y,12,Z)]
    return cut(s,c)
Zp=500-PROFILE_DROP
TB=(45.0,22.0)      # sruby gornego lozyska: odleglosc w dol od spodu plyty zh0
def top_front():   # na tylnej scianie przedniego slupka; wysokosc ustawia sie przesuwajac w rowku slupka
    sx,sy=S1; H=zbear+BEARING[2]+.3; r=SEAT/2+4; zl_,zm=zh0-55,zh0-13
    b=[pz([(10.5,-492.4),(24,-492.4),(24,-463),(10.5,-463)],zh0,zh0+8),cy(2*r,H-zh0,V(sx,sy,zh0)),pz([(23,-490),(29,-491),(sx+r*.7,sy-r*.7),(sx-r*.7,sy+r*.7),(23,-463)],zh0,H),
       box(-9.8,-500,zl_,13.8,-492,zm),box(6.2,-500,zl_,13.8,-463,zm),box(6.2,-492.4,zl_,23.8,-463,zm),box(10.5,-492.4,zl_,23.8,-463,zh0+8)]
    s=fuse(b); c=[cy(SEAT,30,V(sx,sy,zbear)),cy(14,20,V(sx,sy,zh0-1)),box(12.0,-501,zh0-60,30,-492.35,zh0+20)]   # wozek Z mija lozysko: min. 2 mm
    for z in TB: c.append(sl(D5,V(0,-501,zh0-z),Y,12,X,1.0))
    return cut(s,c)
def top_rear():    # na prawej scianie tylnego slupka
    sx,sy=S3; H=zbear+BEARING[2]+.3; r=SEAT/2+4; zl_=zh0-55
    b=[cy(2*r,H-zh0,V(sx,sy,zh0)),pz([(243,-41),(247,-44.5),(sx-r+.02,sy),(sx+r-.02,sy),(264,-10.6),(243,-10.6)],zh0,H),
       box(235.35,-29.8,zl_,242,-10.6,H),box(235.35,-33,zl_,243.5,-27.3,H),box(243,-44,zl_,253.2,-27.3,H)]
    s=fuse(b); c=[cy(SEAT,30,V(sx,sy,zbear)),cy(14,20,V(sx,sy,zh0-1)),box(234,-46,zh0-60,243.6,-31.7,zh0+20)]
    for z in TB: c+=[sl(D5,V(234,-19.6,zh0-z),X,12,Y,.6)]
    return cut(s,c)
def ballblk_front():
    x,y=P1; f=FB
    s=pz([(x-10,y-10),(x+27,y-10),(x+27,y+10),(x+10,y+10),(x+10,y+27),(x-10,y+27)],f-BALL,f-.05)
    return cut(s,[Part.makeSphere(BALL/2+.05,V(x,y,f-BALL)),cy(D5,20,V(x+18,y,f-15)),cy(D5,20,V(x,y+18,f-15)),cy(HEAD5,4,V(x+18,y,f-BALL-.01)),cy(14,2.51,V(x,y+18,f-BALL-.01))])
def ballblk_rear():
    x,y=P3; f=FB
    return cut(box(x-27,y-10,f-BALL,x+27,y+10,f-.05),[Part.makeSphere(BALL/2+.05,V(x,y,f-BALL))]+[cy(D5,20,V(x+q*18,y,f-15)) for q in(-1,1)]+[cy(HEAD5,4,V(x-18,y,f-BALL-.01)),cy(14,2.51,V(x+18,y,f-BALL-.01))])
def corner():     # wewnetrzny naroznik ramy stolu, naroznik profili w (0,0)
    s=fuse([box(.15,.15,0,44,6.5,19),box(.15,.15,0,6.5,44,19),pz([(.15,.15),(44,.15),(44,6),(24,24),(6,44),(.15,44)],13,19)])
    return cut(s,[cy(5.0,30,V(10,10,-1)),cy(9.5,13,V(10,10,0)),cy(D5,10,V(34,-1,8),Y),cy(D5,10,V(-1,34,8),X)])
try:
    AF,pf=arm_front(); AR,pr=arm_rear(); AFm=mir(AF)
    MF,MR=motor_front(),motor_rear(); MFm=mir(MF); TF,TR=top_front(),top_rear(); TFm=mir(TF); BF,BR=ballblk_front(),ballblk_rear(); BFm=mir(BF); CO=corner()
    PARTS={'Z_ramie_lewe':(AF,Z,0,1,'4x M3x10 + 2 podkladki, 2x M5x30 + nakretka'),'Z_ramie_prawe':(AFm,Z,0,1,'jw.'),'Z_ramie_tyl':(AR,Z,0,1,'4x M3x10 + 2 podkladki, 2x M5x30 + nakretka'),
     'Z_silnik_lewy':(MF,X,180,1,'4x M3x10, 6x M5x14 + 2 podkladki + nakretka T'),'Z_silnik_prawy':(MFm,X,180,1,'jw.'),'Z_silnik_tyl':(MR,X,180,1,'4x M3x10, 4x M5x14 + 2 podkladki + nakretka T'),
     'Z_lozysko_lewe':(TF,X,180,1,'2x M5x14 + 2 podkladki + nakretka T, 608'),'Z_lozysko_prawe':(TFm,X,180,1,'jw.'),'Z_lozysko_tyl':(TR,X,180,1,'2x M5x14 + 2 podkladki + nakretka T, 608'),
     'Z_kula_lewa':(BF,Z,0,1,'1x M5x12 + podkladka + nakretka T, szpilka M5x60 + nakretka T, kula 10'),'Z_kula_prawa':(BFm,Z,0,1,'jw.'),'Z_kula_tyl':(BR,Z,0,1,'jw.'),'Z_naroznik_stolu':(CO,X,180,4,'2x M5x12+nakretka T, M3 + sprezyna')}
    # ---------- srodowisko stale ----------
    st={k:v.copy() for k,v in FRAME.items()}
    for k in st:
        if k.split()[-1] in('Body009','Body012'): st[k].translate(V(0,0,-PROFILE_DROP))
    st.update({'szyna Z L':box(10.1,-517.9,45.5+RAIL_UP,20,-502.9,445.5+RAIL_UP),'szyna Z P':box(490.1,-517.9,45.5+RAIL_UP,500,-502.9,445.5+RAIL_UP),'szyna Z T':box(217.7,-40,49+RAIL_UP,232.7,-30.1,449+RAIL_UP)})
    for n,s_ in(('L',S1),('P',S2),('T',S3)):
        st['silnik Z '+n]=box(s_[0]-21.15,s_[1]-21.15,0,s_[0]+21.15,s_[1]+21.15,ZMOT); st['sprzeglo '+n]=cy(COUP_D,COUP_L,V(*s_,cp0)); st['sruba Tr8 '+n]=cy(8,SCREW_L,V(*s_,scr0)); st['lozysko '+n]=cy(22,7,V(*s_,zbear))
    st.update({'NEW '+k:v for k,v in(('Z_silnik_lewy',MF),('Z_silnik_prawy',MFm),('Z_silnik_tyl',MR),('Z_lozysko_lewe',TF),('Z_lozysko_prawe',TFm),('Z_lozysko_tyl',TR))})
    for f in glob.glob(os.path.join(W,'parts_v2','*.step')):
        if 'uchwyt' in f: continue
        s=Part.Shape(); s.read(f); st['XY '+os.path.basename(f)[:-5]]=s
    for s_,x in(('L',0),('P',510.1)): st['szyna Y '+s_]=box(x-7.5,-441.5,Zp,x+7.5,-41.5,Zp+10); st['wozek Y tor '+s_]=box(x-16,-432,Zp+4,x+16,-41.5,Zp+16)
    # ---------- ruchome (z=0: gora nakretki) ----------
    fz=FB; dy=BED_SHIFT; mv_={'NEW Z_ramie_lewe':AF,'NEW Z_ramie_prawe':AFm,'NEW Z_ramie_tyl':AR,'NEW Z_kula_lewa':BF,'NEW Z_kula_prawa':BFm,'NEW Z_kula_tyl':BR}
    for n in('Body038','Body039','Body041','Body042'): b_=N[n]['bbox']; s=box(*b_); s.translate(V(0,dy,fz-b_[2])); mv_['rama stolu '+n]=s
    s=sh('Body104').copy(); s.translate(V(0,dy,OFF-N['Body104']['bbox'][5])); mv_['stol']=s
    for n,s_ in(('L',S1),('P',S2),('T',S3)): mv_['nakretka '+n]=box(s_[0]-17,s_[1]-6,nb,s_[0]+17,s_[1]+6,0).cut(cy(8.6,40,V(*s_,nb-1)))
    mv_['wozek Z L']=box(14.3,-526.5,cc-CAR_L/2,26.1,-494.5,cc+CAR_L/2); mv_['wozek Z P']=mir(mv_['wozek Z L']); mv_['wozek Z T']=box(209.2,-46.05,cc-CAR_L/2,241.2,-34.2,cc+CAR_L/2)
    for n,p in(('L',P1),('P',P2),('T',P3)): mv_['kula '+n]=Part.makeSphere(BALL/2,V(*p,FB-BALL))
    for n,q in(('L',pf),('T',pr)): mv_['kolki '+n]=Part.makeCompound(q)
    mv_['NEW docisk L']=docisk(Q1); mv_['NEW docisk P']=mir(docisk(Q1)); mv_['NEW docisk T']=docisk(Q3)
    fx0,fy0=124.2,-416.5
    for i,(ax_,ay_,mx,my) in enumerate(((124.2,-416.5,0,0),(384.2,-416.5,1,0),(124.2,-156.5,0,1),(384.2,-156.5,1,1))):
        s=CO.copy()
        if mx: s=s.mirror(V(0,0,0),X)
        if my: s=s.mirror(V(0,0,0),Y)
        s.translate(V(ax_,ay_,fz+.5)); mv_['NEW naroznik %d'%i]=s
        hx,hy=(134.9 if not mx else 374.9),(-420.4+dy if not my else -180.4+dy); d=math.hypot(hx-(ax_+(10 if not mx else -10)),hy-(ay_+(10 if not my else -10))); rep.ck(d<=1.0,'otwor stolu %d nad naroznikiem, odchylka %.2f mm (otwor fi5, sruba M3)'%(i,d))
    # kolizje
    ks=list(st)
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            if ('NEW' in a or 'NEW' in b):
                v=hit(st[a],st[b],.5)
                if v: rep.ck(False,'stale',a,'x',b,'%.1f mm3'%v,st[a].common(st[b]).BoundBox)
    km=list(mv_)
    for i,a in enumerate(km):
        for b in km[i+1:]:
            if ('NEW' in a or 'NEW' in b):
                v=hit(mv_[a],mv_[b],.5)
                if v and not('kolki' in a+b or 'kula ' in b): rep.ck(False,'ruchome',a,'x',b,'%.1f mm3'%v,mv_[a].common(mv_[b]).BoundBox)
    mind=9;mw='';LU={}
    for zt in(ntmin,(ntmin*3+ntmax)/4,(ntmin+ntmax)/2,ntmax-60,ntmax-30,ntmax-10,ntmax):
        for a in km:
            s=up_=mv_[a].copy(); s.translate(V(0,0,zt))
            for b in ks:
                if a.startswith('wozek Z') and b.startswith('szyna Z'): continue
                if a.startswith('nakretka') and b.startswith('sruba'): continue
                v=hit(s,st[b],.5)
                if v: rep.ck(False,'z=%.0f'%zt,a,'x',b,'%.1f mm3'%v,s.common(st[b]).BoundBox)
                elif zt in(ntmin,ntmax) and('NEW' in a or 'NEW' in b or 'XY' in b or a=='stol') and not a.startswith(('nakretka','wozek Z')):
                    p=s.BoundBox; p.enlarge(4)
                    if p.intersect(st[b].BoundBox):
                        _q=s.distToShape(st[b]); dd=_q[0]
                        if dd<3 and dd<LU.get((a,b),9): LU[(a,b)]=dd; print('>> gdzie',a,b,round(dd,2),[round(w,1) for w in _q[1][0][0]],[round(w,1) for w in _q[1][0][1]])
                        if dd<mind and not b.startswith('szyna'): mind=dd;mw=a+' - '+b
    for k_,v_ in sorted(LU.items(),key=lambda e:e[1]): rep.P('  LUZ %.2f: %s - %s'%(v_,*k_))
    rep.P('najmniejszy luz przy stole u gory/dole %.2f mm: %s'%(mind,mw))
    # wozki na szynach
    rep.ck(ntmin+cc-CAR_L/2>=49+RAIL_UP and ntmax+cc+CAR_L/2<=445.51+RAIL_UP,'wozki Z na szynach, %.1f..%.1f'%(ntmin+cc-CAR_L/2,ntmax+cc+CAR_L/2))
    # ugiecia
    E,I=70000.0,6800.0; I_b=20*5**3/12
    rep.P('UGIECIE stary plaskownik 20x5, rozpietosc 240, sila srodkowa 1 N: stal %.4f mm, alu %.4f mm'%(240**3/48/200000/I_b,240**3/48/70000/I_b))
    for m in(2.0,5.0):
        F=(m+2.5)*9.81; rep.P('UGIECIE nowa rama, wydruk %.0f kg + 2.5 kg stolu: przod (belka 280, F/2 w srodku) %.4f mm; tylne naroza (wspornik 130, F/4) %.4f mm'%(m,F/2*280**3/48/E/I,F/4*130**3/3/E/I))
    bx,by=99.9,-455.4+dy
    rep.P('ORIGIN lewy przedni rog stolu = X0 Y0; kule (z_positions): '+'; '.join('%s %.1f, %.1f'%(n,p[0]-bx,p[1]-by) for n,p in(('lewy przod',P1),('tyl',P3),('prawy przod',P2))))
    rep.P('stol',[round(v,1) for v in N['Body104']['bbox']]); rep.P('zasieg dyszy Y %.1f..%.1f'%(-274.4-158.4-by,-274.4+137.3-by))
    for k_ in('Z_lozysko_lewe','Z_lozysko_tyl'): rep.P('lozysko wspolne',k_,'objetosc %.1f mm3, spod plyty %.1f, sruby na slupku z %s'%(PARTS[k_][0].Volume,zh0,[round(zh0-q,1) for q in TB]))
    if DL: PARTS={k_+'_400':v_ for k_,v_ in PARTS.items() if 'ramie' in k_}
    M=export(rep,os.path.join(W,'os_Z_400' if DL else 'os_Z'),PARTS,'Z')
    d=App.newDocument('zaxis')
    for g,dct,dz_ in(('Stale',st,0),('Ruchome',mv_,(ntmin+ntmax)/2)):
        G=d.addObject('App::DocumentObjectGroup',g)
        for l,s in dct.items():
            s=s.copy(); s.translate(V(0,0,dz_)); o=d.addObject('Part::Feature','S'); o.Label=l; o.Shape=s; G.addObject(o); v,f=s.tessellate(.5); M['ASM|'+l]=([[round(w,2) for w in p] for p in v],f)
    d.recompute(); d.saveAs(os.path.join(W,('layout_Z_400.FCStd' if DL else 'layout_Z_v2.FCStd'))); json.dump(M,open(os.path.join(W,'cache',('z_mesh_400.json' if DL else 'z_mesh.json')),'w'))
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
