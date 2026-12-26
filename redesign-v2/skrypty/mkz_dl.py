# dopisek do mkz.py: jeden wydruk gornego lozyska dla srub 350 i 400 mm + ramiona do srub 400. python mkz.py && python mkz_dl.py
s=open('zaxis2.py',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]; s=s.replace(a,b)
r("SCREW_L=350.0","SCREW_L=float(os.environ.get('SRUBA','350')); DL=SCREW_L>360; RAIL_UP=14.0 if DL else 0.0")
r("nb=-NUT[2]; cc=nb+NUT[2]/2+16.0","nb=-NUT[2]; cc=-13.0 if DL else nb+NUT[2]/2+16.0")
r("ntmax=zh0-3.0;","ntmax=min(zh0-3.0,445.5+RAIL_UP-CAR_L/2+13.0) if DL else zh0-3.0;")
r("34.2,-493.5,cc+20)","34.2,-493.5,max(cc+20,-.5))"); r("242.0,-46.2,cc+20)","242.0,-46.2,max(cc+20,-.5))")
r("(10,-517.9,45.5,20,-502.9,445.5)" if "(10,-517.9,45.5,20,-502.9,445.5)" in s else "box(10.1,-517.9,45.5,20,-502.9,445.5)","box(10.1,-517.9,45.5+RAIL_UP,20,-502.9,445.5+RAIL_UP)")
r("box(490.1,-517.9,45.5,500,-502.9,445.5)","box(490.1,-517.9,45.5+RAIL_UP,500,-502.9,445.5+RAIL_UP)"); r("box(217.7,-40,49,232.7,-30.1,449)","box(217.7,-40,49+RAIL_UP,232.7,-30.1,449+RAIL_UP)")
r("ntmin+cc-CAR_L/2>=49 and ntmax+cc+CAR_L/2<=445.5,","ntmin+cc-CAR_L/2>=49+RAIL_UP and ntmax+cc+CAR_L/2<=445.51+RAIL_UP,")
# tylne ramie: tunel klucza przez cala sciane (wczesniej slepy), sciana grubsza, miejsce na lby M5 klocka nakretki
r("b=[box(xa-7,yc-1,nb,xa,-46.2,-.5)","b=[box(xa-12.5,yc-1,nb,xa,-46.2,-.5)")
r("c.append(cy(6.5,40,V(x,-91.2,z),Y))","c.append(cy(6.5,120,V(x,-171.2,z),Y))")
r("c+=[box(xa+.2,yc+5.5,nb-1,xb-.2,w0+.01,5)","c+=[cy(10.6,42.8,V(x_,w1,nb+NUT_BZ),Y) for x_ in(sx-10,sx+10)]; c+=[box(xa+.2,yc+5.5,nb-1,xb-.2,w0+.01,5)")
i=s.index("def top_front():"); j=s.index("def ballblk_front():")
s=s[:i]+'''TB=(45.0,22.0)      # sruby gornego lozyska: odleglosc w dol od spodu plyty zh0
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
'''+s[j:]
r("for q in(-1,1):   # wyjscie","for q in(-1,1):   # wyjscie") if False else None
for n_,l_ in(('lewe','TF'),('prawe','TFm'),('tyl','TR')): r("'Z_lozysko_%s':(%s,Z,0,"%(n_,l_),"'Z_lozysko_%s':(%s,X,180,"%(n_,l_))
r("M=export(rep,os.path.join(W,'os_Z'),PARTS,'Z')","""for k_ in('Z_lozysko_lewe','Z_lozysko_tyl'): rep.P('lozysko wspolne',k_,'objetosc %.1f mm3, spod plyty %.1f, sruby na slupku z %s'%(PARTS[k_][0].Volume,zh0,[round(zh0-q,1) for q in TB]))
    if DL: PARTS={k_+'_400':v_ for k_,v_ in PARTS.items() if 'ramie' in k_}
    M=export(rep,os.path.join(W,'os_Z_400' if DL else 'os_Z'),PARTS,'Z')""")
r("'layout_Z_v2.FCStd'","('layout_Z_400.FCStd' if DL else 'layout_Z_v2.FCStd')"); r("'z_mesh.json'","('z_mesh_400.json' if DL else 'z_mesh.json')")
# docisk stolu: szpilka M5 w nakretce T ramy stolu, sprezyna pod ramieniem, 18 mm od srodka kuli
r("def arm_front():","""EAR0,EAR1=FB-30.8,FB-18.8; DOC_L=17.0; Q1=(P1[0],P1[1]+18); Q3=(P3[0]+18,P3[1])      # polka pod sprezyne, dlugosc sprezyny po napieciu
def docisk(p):
    x,y=p; q=lambda d,h,z: cy(d,h,V(x,y,z))
    return fuse([q(5,55.4,FB-55.5),q(10,1,FB-8.5),q(9.3,4,FB-12.5),q(10,DOC_L,EAR0-DOC_L-.02),q(10,1,EAR0-DOC_L-1),q(9.3,5,EAR0-DOC_L-6)])
def docc(p): return [cy(9,200,V(p[0],p[1],nb-1)),cy(14.5,EAR0-nb+1,V(p[0],p[1],nb-1))]
def arm_front():""")
r("       box(96,w0,nb,124,-412,CT)]\n    s=fuse(b); L,pins=seat(P1); c=L","       box(96,w0,nb,124,-412,CT),box(102,-416,nb,126.4,-396.5,EAR1)]\n    s=fuse(b); L,pins=seat(P1); c=L+docc(Q1)")
r("box(240,y0,nb,268.3,yc,CT)]\n    s=fuse(b); L,pins=seat(P3); c=L","box(240,y0,nb,268.3,yc,CT),box(262,-158.5,nb,284.7,yc,EAR1)]\n    s=fuse(b); L,pins=seat(P3); c=L+docc(Q3)")
r("cy(HEAD5,4,V(x,y+18,f-BALL-.01))])","cy(14,2.51,V(x,y+18,f-BALL-.01))])")
r("+[cy(HEAD5,4,V(x+q*18,y,f-BALL-.01)) for q in(-1,1)]","+[cy(HEAD5,4,V(x-18,y,f-BALL-.01)),cy(14,2.51,V(x+18,y,f-BALL-.01))]")
r("    fx0,fy0=124.2,-416.5","    mv_['NEW docisk L']=docisk(Q1); mv_['NEW docisk P']=mir(docisk(Q1)); mv_['NEW docisk T']=docisk(Q3)\n    fx0,fy0=124.2,-416.5")
s=s.replace('2x M5x12+nakretka T, kula 10','1x M5x12 + podkladka + nakretka T, szpilka M5x60 + nakretka T, kula 10')
s=s.replace('4x M3x10, 2x M5x25+nakretka','4x M3x10 + 2 podkladki, 2x M5x30 + nakretka').replace('6x M5x12+nakretka T','6x M5x14 + 2 podkladki + nakretka T').replace('4x M5x12+nakretka T','4x M5x14 + 2 podkladki + nakretka T').replace('2x M5x12+nakretka T, 608','2x M5x14 + 2 podkladki + nakretka T, 608')
open('zaxis2.py','w',encoding='utf-8').write(s)
