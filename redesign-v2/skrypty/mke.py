# Mocowania elektroniki za tylem ramy: python mke.py  (uklad drukarki, mm; tyl ramy to y=10)
from mkk import box,cyl,ties,save,cq,np,V,W
import os
OUT='elektronika'; os.makedirs(OUT,exist_ok=True); P={}
G=5.0; ST=10.0; PCB=1.6; H_WENT=40.0      # grubosc tacy, slupki pod plyta, laminat (zmierz), spod wentylatorow nad laminatem
XB,ZB=203.0,345.0                         # lewy dolny rog Octopusa; plyta patrzy do tylu, wiec X maleje
def bw(bx,by): return XB-bx,ZB+by
OTW=[(5,5),(155,5),(5,95),(155,95)]; NOGI=[(-3.5,109),(168.5,109),(-3.5,-11),(168.5,-11)]
def cy(d,h,x,y,z): return cyl(d,h,(x,y,z),(0,1,0))
def slot(d,l,x,z,y0,y1,ax='x'):
    s=cy(d,y1-y0,x-l/2 if ax=='x' else x,y0,z if ax=='x' else z-l/2).union(cy(d,y1-y0,x+l/2 if ax=='x' else x,y0,z if ax=='x' else z+l/2))
    return s.union(box(x-l/2,y0,z-d/2,x+l/2,y1,z+d/2) if ax=='x' else box(x-d/2,y0,z-l/2,x+d/2,y1,z+l/2))
def taca():
    s=box(-6,10,322,214,10+G,499).edges('|Y').fillet(4)
    for bx,by in OTW: x,z=bw(bx,by); s=s.union(cy(9,G+ST,x,10,z))
    for bx,by in NOGI: x,z=bw(bx,by); s=s.union(box(x-7,10,z-7,x+7,10+G+ST+PCB+H_WENT,z+7))
    for bx,by in OTW: x,z=bw(bx,by); s=s.cut(cy(4.2,7,x,10+G+ST-6.5,z))
    for bx,by in NOGI: x,z=bw(bx,by); T=10+G+ST+PCB+H_WENT; s=s.cut(cy(5.5,16,x,T-14,z)).cut(box(x-4.15,T-9.7,z-20 if by<50 else z-4.7,x+4.15,T-5.2,z+4.7 if by<50 else z+20))
    for x in(22,106,190): s=s.cut(slot(5.4,3,x,488.9,0,30))
    s=s.cut(slot(5.4,3,0,336,0,30,'z'))
    for x in(44,65,86,128,149,170): s=s.cut(slot(2.6,4,x,469,0,30,'z')).cut(slot(2.6,4,x,461,0,30,'z'))    # opaski: silniki, gora
    for x in(60,80,100,120,140,160): s=s.cut(slot(2.6,4,x,333,0,30)).cut(slot(2.6,4,x,326.5,0,30))       # opaski: glowica, sygnaly, dol
    for x in(75,125): s=s.cut(slot(30,14,x,395,0,30,'z'))       # otwory odciazajace i chlodzace spod plyty
    return s
WENT=[(40,82),(81,82),(122,82),(122,41)]
def went():
    y=10+G+ST+PCB+H_WENT; pt=lambda a,b,c,d: box(*(min(XB-a,XB-c),y,ZB+b),*(max(XB-a,XB-c),y+4,ZB+d))
    s=pt(-10.5,61,175.5,116).union(pt(101,-18,175.5,116)).union(pt(-10.5,-18,175.5,-4)).union(pt(-10.5,-18,6,116)).edges('|Y').fillet(3)
    for bx,by in WENT:
        x,z=bw(bx,by); s=s.cut(cy(38,9,x,y-2,z))
        for i in(-16,16):
            for j in(-16,16): s=s.cut(cy(3.4,9,x+i,y-2,z+j))
    for bx,by in NOGI: x,z=bw(bx,by); s=s.cut(cy(5.4,9,x,y-2,z))
    return s
def pi():     # USB do srodka ramy (X rosnie), USB-C zasilania do gory
    s=box(-8,10,238,124,10+G,308).edges('|Y').fillet(4).union(box(8,10,238,120,10+G+5,242)).union(box(8,10,304,20,10+G+5,308))
    for px,py in((3.5,3.5),(61.5,3.5),(3.5,52.5),(61.5,52.5)): s=s.union(cy(7,G+8,30+px,10,302-py))
    for px,py in((3.5,3.5),(61.5,3.5),(3.5,52.5),(61.5,52.5)): s=s.cut(cy(2.1,9,30+px,10+G+8-8,302-py))
    for z in(250,296): s=s.cut(slot(5.4,3,0,z,0,30,'z'))
    for z in(262,282): s=s.cut(slot(2.6,4,14,z,0,30,'z')).cut(slot(2.6,4,118,z,0,30,'z')).cut(slot(2.6,4,111,z,0,30,'z'))
    return s.cut(slot(26,16,64,273,0,30))
XC=367.5      # srodek zasilacza w poziomie, miedzy slupkami 225 i 510
def zas(z=0,strona=1):        # uchwyt uniwersalny: polka od dolu i tasma/opaska 20 mm; M4 opcjonalnie. strona 1: slupek 510
    s=box(XC+58,10,z-73,520,18,z+75).edges('|Y').fillet(4).union(box(XC+58,10,z-66,XC+128,44,z-60)).union(box(XC+58,10,z-72,XC+64,30,z-60))
    s=s.union(box(XC+122,10,z-72,XC+128,30,z-60))
    for q in range(17,72,9): s=s.cut(box(XC+82,0,z+q,XC+104,30,z+q+4))
    s=s.cut(box(XC+82,0,z-71,XC+104,30,z-66.8))
    for q in(-25,8): s=s.cut(slot(4.5,14,XC+74,z+q,0,30)).cut(slot(9,14,XC+74,z+q,0,13.4))
    for q in(-26,26): s=s.cut(slot(5.4,3,510.1,z+q,0,30,'z'))
    if strona<0:      # przez dystans 20 mm: leb schowany 4 mm, M5x30
        for q in(-26,26): s=s.cut(slot(11,3,510.1,z+q,14,30,'z'))
    return s if strona>0 else s.mirror('YZ',(XC,0,0))
def dystans(z=0):
    s=box(216.2,-10,z-34,234.2,10,z+34).edges('|Y').fillet(3)
    for q in(-26,26): s=s.cut(slot(5.4,3,225.2,z+q,-20,30,'z'))
    return s
def z5(z=395):  # polka na zasilacz 5 V (wymiar nieznany): na slupku 510, mocowanie opaskami
    s=box(395,10,z-32,520,15,z+32).edges('|Y').fillet(4)
    for q in(-22,22): s=s.cut(slot(5.4,3,510.1,z+q,0,30,'z'))
    for x in(405,425,445,465,485):
        for q in(-26,-13,13,26): s=s.cut(slot(3,5,x,z+q,0,30))
    return s
def oslona(Wz,Hz,L=60,n=2):   # nasadka na koniec z zaciskami, dlawiki PG7 (otwor 12,5)
    t=2.4; s=box(0,0,0,Wz+2*t+.8,Hz+2*t+.8,L).cut(box(t,t,t,Wz+t+.8,Hz+t+.8,L+1))
    for i in range(n): s=s.cut(cyl(12.7,9,((Wz+2*t)*(i+1)/(n+1),(Hz+2*t)/2,-2)))
    for q in(.25,.75): s=s.cut(box((Wz+2*t)*q-3,-1,L-9,(Wz+2*t)*q+3,Hz+3*t+2,L-6.5))   # szczeliny na opaske dookola obudowy
    return s
P['taca_Octopus_Max_EZ']=(taca(),('X',90)); P['wentylatory_4x4010']=(went(),('X',90)); P['plytka_Raspberry_Pi4']=(pi(),('X',90))
P['zasilacz_wspornik_P']=(zas(),('X',90)); P['zasilacz_wspornik_L']=(zas(0,-1),('X',90)); P['wentylatory_dystans_5']=(box(-7,-7,0,7,7,5).cut(cyl(5.4,9,(0,0,-1))),None); P['zasilacz_dystans_20']=(dystans(),('X',90)); P['zasilacz_5V_polka']=(z5(),('X',90))
P['oslona_230V_LRS600_wzor']=(oslona(124,41),None); P['oslona_230V_LRS350_wzor']=(oslona(115,30),None)
if __name__=='__main__':
    save(P,OUT); E=cq.exporters.export
    for n,s in dict(zw24P=zas(110),zw24L=zas(110,-1),zw48P=zas(262),zw48L=zas(262,-1),dy24=dystans(110),dy48=dystans(262)).items():
        if '48' in n and 'zw' in n: s=s.translate((0,3,0))       # 3 mm miejsca na tylny plaskownik
        E(s,f'cache/swiat/{n}.step')
    for n in('zasilacz_wspornik_P','zasilacz_wspornik_L','wentylatory_dystans_5','zasilacz_dystans_20','oslona_230V_LRS600_wzor','oslona_230V_LRS350_wzor','kotwa_opaski','oslona_rowka_200','przepust_polowka_13','przepust_polowka_8','dystans_pleksi_15'):
        if os.path.exists(f'cache/swiat/{n}.step'): os.remove(f'cache/swiat/{n}.step')
    E(z5().translate((0,3,0)),'cache/swiat/zasilacz_5V_polka.step')
    # atrapy
    y=10+G+ST; oct_=box(XB-160,y,ZB,XB,y+PCB,ZB+100).union(box(XB-18,y+PCB,ZB+12.6,XB,y+PCB+14.1,ZB+89)).union(box(XB-150,y+PCB,ZB+94,XB-22.5,y+PCB+12,ZB+100)).union(box(XB-55,y+PCB,ZB,XB-14.5,y+PCB+14.2,ZB+10.6))
    for x,z in((31,79),(49.8,79),(68.6,79),(87.3,79),(105.9,79),(124.5,79),(142.7,79),(106.5,43.5),(122.7,45),(138.7,46.8)): oct_=oct_.union(box(XB-x-9.5,y+PCB,ZB+z-9.5,XB-x+9.5,y+PCB+29,ZB+z+9.5))
    f=None
    for bx,by in WENT: x,z=bw(bx,by); q=box(x-20,y+PCB+H_WENT+4,z-20,x+20,y+PCB+H_WENT+14,z+20); f=q if f is None else f.union(q)
    A=dict(Octopus=oct_,went4010=f,Pi=box(30,23,246,115,24.6,302).union(box(95,24.6,250,118,41,300)),PSU24=box(XC-112.5,18,50,XC+112.5,59,174),PSU48=box(XC-107.5,21,202,XC+107.5,51,317),PSU5=box(400,18,370,480,48,420))
    for n,s in A.items(): E(s,f'cache/swiat/atrapa_{n}.step')
