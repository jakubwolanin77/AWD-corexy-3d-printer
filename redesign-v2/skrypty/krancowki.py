# Uchwyt krancowek X i Y (lewy profil Y). freecadcmd krancowki.py
import sys,os,glob,traceback; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
from common_out import *
sys.stdout.reconfigure(encoding='utf-8')
# ---------- PARAMETRY ----------
PROFILE_DROP=18.5
SW_ROZSTAW=float(os.environ.get('SW_ROZSTAW',9.5)); SW_D=2.7            # ZALOZENIE: typowy mikroprzelacznik, 2 otwory pod M2,5 co 9,5 mm
SW_L,SW_H,SW_T=20.0,10.2,6.4        # korpus: dlugosc, wysokosc, grubosc
SW_OP=8.8                           # ZALOZENIE: od osi otworow do punktu zadzialania dzwigni
SW_DOL=2.8                          # od osi otworow do tylu korpusu
REG=3.0                             # regulacja +/-
X0=99.9; Y0=-441.5                  # rog stolu = wspolrzedne 0,0
DY_HOME=137.3                       # polozenie bazowania Y
Zp=500-PROFILE_DROP; dz=Zp+16-506.25
rep=Rep(); X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def cy(d,h,p,a=Z): return Part.makeCylinder(d/2,h,p,a)
def sl(d,p,ax_,h,al,a):
    b=ax_.cross(al); o=p-al*a-b*(d/2); q=[o,o+al*(2*a),o+al*(2*a)+b*d,o+b*d]
    return cy(d,h,p-al*a,ax_).fuse([cy(d,h,p+al*a,ax_),Part.Face(Part.makePolygon(q+q[:1])).extrude(ax_*h)])
def fuse(L): return L[0].multiFuse(L[1:]).removeSplitter()
def cut(s,L): return s.cut(Part.makeCompound(L)).removeSplitter()
nz=sh('Part__Feature739').BoundBox.Center
H182=sh('Body182').BoundBox; hx=H182.XMin-nz.x+X0           # lewa krawedz karetki przy X=0
xh=hx-SW_OP; ysx=(H182.YMin+H182.YMax)/2+DY_HOME+4.2         # przelacznik X
yc=-211.65+DY_HOME; yh=yc+SW_OP; xsy=34.0                    # przelacznik Y
zx,zy=497.0,499.0
def holder():
    f=10.15
    b=[box(f,-141,460,f+7,-64,480),box(f+6,-126,460,28,-82,480),box(19,-126,479,28,-82,494),
       box(19,-126,486,xh+REG+3.6,-98,494),box(xh-REG-3.5,ysx-12,493,xh+REG+3.6,ysx+12,zx),
       box(19,-99,486,46,-73,494),box(23.8,-74,486,46,yh+REG+3.5,494),box(23.8,yh-REG-2.2,493,46,yh+REG+3.5,zy)]
    c=[]
    for y in(-133.5,-72.5): c.append(sl(5.4,V(f-1,y,Zp-10),X,10,Z,REG))
    for q in(-1,1): c+=[sl(SW_D,V(xh,ysx+q*SW_ROZSTAW/2,480),Z,20,X,REG),sl(SW_D,V(xsy+q*SW_ROZSTAW/2,yh,480),Z,20,Y,REG)]
    for z0,z1,yy in((459,473,-104),): c.append(cy(5,60,V(40,-104.0,485),Z))   # opaska na przewody
    return cut(fuse(b),c)
try:
    KR=holder()
    PARTS={'uchwyt_krancowek_XY':(KR,Y,-90,1,'2x M5x14 + 2 podkladki + nakretka T, 4x M2,5x16 + nakretka')}
    swx=box(xh-SW_DOL,ysx-SW_L/2,zx,xh+SW_H-SW_DOL,ysx+SW_L/2,zx+SW_T); swy=box(xsy-SW_L/2,yh-SW_H+SW_DOL,zy,xsy+SW_L/2,yh+SW_DOL,zy+SW_T)
    new={'KRANCOWKI':KR,'przelacznik X':swx,'przelacznik Y':swy}
    for i,(q,p) in enumerate((((17.15,-133.5),X),((17.15,-72.5),X))): new['leb %d'%i]=sl(10,V(q[0],q[1],Zp-10),X,6,Z,REG)
    st={k:v.copy() for k,v in FRAME.items()}
    for k in st:
        if k.split()[-1] in('Body009','Body012'): st[k].translate(V(0,0,-PROFILE_DROP))
    for d in('parts_v2','os_Z'):
        for f in glob.glob(os.path.join(W,d,'*.step')):
            n=os.path.basename(f)[:-5]
            if 'gantry' in n or 'ramie' in n or 'kula' in n or 'naroznik' in n: continue
            s=Part.Shape(); s.read(f); st[n]=s
            if 'sanie' in n: t=s.copy(); t.translate(V(0,8,0)); st[n+' napiete']=t
    for s_,x in(('L',0),('P',510.1)): st['szyna Y '+s_]=box(x-7.5,-441.5,Zp,x+7.5,-41.5,Zp+10)
    st['stol u gory']=box(99.9,-441.5,440,409.9,-131.5,494)
    r_=R_PITCH; zl=ZL+dz
    st['kolo RL']=cy(16,13,V(XI['RL'],-41.15,zl-6.5)); st['pasek RL']=box(XI['RL']-8,-450,zl-4.5,XI['RL']+8,-41,zl+4.5)
    ks=list(new)
    for i,a in enumerate(ks):
        for m,o in st.items():
            v=hit(new[a],o,.3); 
            if v: rep.ck(False,a,'x',m,'%.1f mm3'%v,new[a].common(o).BoundBox)
        for b in ks[i+1:]:
            v=hit(new[a],new[b],.3)
            if v: rep.ck(False,a,'x',b,'%.1f mm3'%v,new[a].common(new[b]).BoundBox)
    G={}
    for n in('uchwyt_gantry_lewy_v2','uchwyt_gantry_prawy_v2'): s=Part.Shape(); s.read(os.path.join(W,'parts_v2',n+'.step')); G[n]=s
    for s_,x in(('L',0),('P',510.1)): G['wozek '+s_]=box(x-16,-253.2,Zp+4,x+16,-194.4,Zp+16)
    s=sh('Body166').copy(); s.translate(V(0,0,dz)); G['belka']=s
    for n in('Body183','Body186','Body188','Body189'): s=sh(n).copy(); s.translate(V(0,0,dz)); G['rolka '+n]=s
    hd={k:mv(v) for k,v in HEAD.items()}
    for v in hd.values(): v.translate(V(0,0,dz))
    LU={}
    def near(a,o,tag):
        p=a.BoundBox; p.enlarge(4)
        if p.intersect(o.BoundBox):
            d=a.distToShape(o)[0]; LU[tag]=min(d,LU.get(tag,9))
    DYS=[-158.4]+[-150+i*12 for i in range(24)]+[DY_HOME]
    dxs={'X0':X0-nz.x,'X100':X0+100-nz.x,'X319':X0+319-nz.x}
    for dy in DYS:
        for g,o in G.items():
            gg=mv(g and o,0,dy)
            for a in ks:
                v=hit(gg,new[a],.05)
                if v: rep.ck(False,'gantry dy %.0f'%dy,g,'x',a,'%.1f'%v)
                else: near(gg,new[a],(g,a))
        for xn,dx in dxs.items():
            for h_,o in hd.items():
                if h_.startswith(('4010','product','Dragon','uchwyt')):
                    gg=mv(o,dx,dy)
                    for a in ks:
                        v=hit(gg,new[a],.05)
                        if v: rep.ck(False,'glowica',xn,'dy %.0f'%dy,h_,'x',a,'%.1f'%v)
                        else: near(gg,new[a],(h_,a))
    for k_,v_ in sorted(LU.items(),key=lambda e:e[1])[:14]: rep.P('  LUZ %.2f mm: %s - %s'%(v_,*k_))
    # czy krancowki rzeczywiscie dostaja zderzak
    c_=mv(G['uchwyt_gantry_lewy_v2'],0,DY_HOME+.3); t_=box(xsy-3,yc,zy+1.5,xsy+3,yc+1,zy+SW_T-1.5); rep.ck(hit(c_,t_,.1)>0,'krancowka Y: zderzak uchwytu trafia w dzwignie przy Y=%.1f'%(nz.y+DY_HOME-Y0))
    c_=mv(hd['uchwyt glowicy'],X0-nz.x-.3,DY_HOME); t_=box(hx-1,ysx-3,zx+1.5,hx,ysx+3,zx+SW_T-1.5); rep.ck(hit(c_,t_,.1)>0,'krancowka X: karetka trafia w dzwignie przy X=0')
    rep.P('WYNIK bazowanie: X position_endstop 0; Y position_endstop %.1f; Y min %.1f; miejsce w X do prawego uchwytu: X max %.0f'%(nz.y+DY_HOME-Y0,nz.y-158.4-Y0,476.4-3-296.7+nz.x-X0))
    M=export(rep,os.path.join(W,'krancowki'),PARTS,'KD')
    for k_ in('przelacznik X','przelacznik Y'): new[k_].exportBrep(os.path.join(W,'cache','kd_'+k_.replace(' ','_')+'.brp'))
    json.dump(M,open(os.path.join(W,'cache','kd_mesh.json'),'w'))
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
