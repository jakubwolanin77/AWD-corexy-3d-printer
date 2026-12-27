# Rysunki instrukcji pomiarowej: stan OBECNY drukarki (oryginalny model, stare mocowania). .venv-cad/Scripts/python.exe rysunki14.py [nazwa...]
import rys,json,sys,trimesh,numpy as np
from rys import *
S=json.load(open('cache/stare_mesh.json',encoding='utf-8')); M.clear()
NZ={'Body166':'belka','Body180':'uchwyt L','Body181':'uchwyt P','Body182':'plyta glowicy','Body183':'rolka P gora','Body186':'rolka L dol','Body188':'rolka P dol','Body189':'rolka L gora','Part__Feature823':'szyna X','Part__Feature824':'wozek X','Part__Feature787':'szyna Y L','Part__Feature822':'szyna Y P'}
for k,(v,f) in S.items():
    g,n=k.split('|'); b=n.split(' ')[0]; m=trimesh.Trimesh(v,f,process=False); q=NZ.get(b)
    if not q: q=('wozek Y '+('L' if m.bounds[1][0]<200 else 'P') if g=='szynaY' and m.bounds[0][2]>470 and m.extents[1]<60 else g)+' '+b
    M[q]=(g,m)
import cadquery as cq
PM=json.load(open('cache/pomiar14_mesh.json')); DM=lambda f: trimesh.load(f+'.stl',force='mesh')
def pj(n,R,t):
    m=trimesh.Trimesh(*PM[n],process=False); A=np.eye(4); A[:3,:3]=np.array(R).T; A[:3,3]=t; m.apply_transform(A); return m      # R: obraz osi x,y,z przyrzadu
def tm(w): v,f=w.val().tessellate(.05,.15); return trimesh.Trimesh([q.toTuple() for q in v],f,process=False)
def bb(x0,y0,z0,x1,y1,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def otw(w,x,y,z,d,h): return w.cut(cq.Workplane('XY',origin=(x,y,z)).circle(d/2).extrude(h))
BO=(10.85,23.85,483.4,496.4); q=bb(3.8,-232.2,521.2,503.8,-212.2,541.2).cut(bb(3,-230.2,523.2,505,-214.2,539.2))
for x in BO: q=otw(q,x,-223.7,520,5.2,30)
BELKA=tm(q); M['belka']=('X',BELKA)
rama=[k for k in M if M[k][0]=='rama']; glow=[k for k in M if M[k][0]=='glowica']; wy=lambda s:[k for k in M if k.startswith('wozek Y '+s)]
# mocowanie gantry wg pracy (s. 25-26): poglądowo, 55 x 50 mm, 4 sruby 25 x 25 w bok wozka
q=bb(26.5,-270.3,465.6,34.5,-215.3,515.6).union(bb(34,-270.3,507.8,58,-215.3,515.6)).union(bb(34,-270.3,465.6,58,-215.3,473.1))
for a in(-12.5,12.5):
    for b in(-12.5,12.5): q=q.cut(cq.Workplane('YZ',origin=(26,-242.8+a,490.6+b)).circle(1.75).extrude(9)).cut(cq.Workplane('YZ',origin=(31,-242.8+a,490.6+b)).circle(3.2).extrude(9))
CM=tm(q); q2_=bb(35,-240,474,250,-220,494); BP=tm(q2_); SX=tm(bb(60,-235,494,250,-226,500.5))
def srb(p,d,L=8): return screw(p,d,L,0,5.5,3,3)
SRW=trimesh.util.concatenate([srb((31.0,-242.8+a,490.6+b),(1,0,0),10) for a in(-12.5,12.5) for b in(-12.5,12.5)])
g=['belka','plyta glowicy','szyna X','wozek X']
def A(n,*a,**k):
    if len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1:]): fig(n,'',*a,**k)
E_=1; P0=(-58,26)
X0,X1,Y0,Y1=-10,520,-520.2,10
if __name__=='__main__':
    A('pom_01_rama',[],(-58,24,(255,-255,300),1000),rest=rama,dims=[((-10,-525,20),(-10,-525,600),'M1a  620,0'),((520,-525,20),(520,-525,600),'M1b  620,0'),((X0,-520,640),(X1,-520,640),'M2a  530,0'),((X1+15,Y0,625),(X1+15,Y1,625),'M3b  530,0'),((X0-15,Y0,625),(X0-15,Y1,625),'M3a  530,0'),((X0,12,655),(X1,12,655),'M2b  530,0')],compass=True)
    A('pom_02_przekatne',[],(-90,89.9,(255,-255,600),640),rest=[k for k in rama if M[k][1].bounds[1][2]>610],dims=[((X0,Y0,625),(X1,Y1,625),'M4a  749,5',.27),((X1,Y0,625),(X0,Y1,625),'M4b  749,5',.27)],size=(1000,1000,250))
    A('pom_02_boki',[],(-90,0,(255,-520,310),760),rest=rama,dims=[((X0,-522,0),(X1,-522,620),'M5a  815,7',.27),((X1,-522,0),(X0,-522,620),'M5b  815,7',.27)],size=(1000,1000,250))
    A('pom_03_przeswit',[],(-35,20,(120,-430,520),420),rest=rama,dims=[((14,-490,500),(14,-490,600),'M6a  100,0'),((250,-498,500),(250,-498,600),'M6e  99,9')],labels={(0,-400,500):'profil środkowy boku: mierz od jego GÓRNEJ ścianki',(0,-400,600):'profil górny: mierz do jego DOLNEJ ścianki'})
    A('pom_03_slupek',[],(90,5,(150,10,330),620),rest=rama,dims=[((10,12,300),(215.2,12,300),'M7a  205,2'),((225.2,-8,0),(225.2,-8,500),'M7b  500,0')],labels={(0,10,200):'lewy tylny słupek',(225,-10,150):'środkowy słupek'},size=(1000,1000,250))
    pr=[k for k in rama if 'Body158' in k][0]; po=[k for k in rama if 'Body004' in k][0]
    # jezyk 5,5 w rowku slupka z przodu
    J=pj('sprawdzian_rowka',[(1,0,0),(0,0,-1),(0,-1,0)],(0,0,0)); 
    J=trimesh.Trimesh(*PM['sprawdzian_rowka'],process=False); J.apply_translation((-15,-15,-1.5)); J.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[0,0,1])); J.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,1,0])) ; b=J.bounds
    A('pom_04_rowek',[],(-62,30,(0,-528,300),110),rest=[po],extra={'spr':(tr(J,(0,-520.2-15-9,300)),'jig')},labels={'spr':'język sprawdzianu włożony w rowek',(-10,-520,330):'słupek ramy'},arrows=[((0,-575,300),(0,-548,300))],xray=True,size=(1100,900,250))
    SZ=['szyna Y L']+wy('L')
    A('pom_05_szyna',['szyna Y L'],(-12,16,(10,-250,495),560),rest=[k for k in rama if M[k][1].bounds[1][2]<510 or M[k][1].bounds[0][2]<1 and M[k][1].bounds[1][0]<20]+wy('L'),dims=[((21,-42.8,512),(21,-10,512),'M13a'),((22,-442.8,470),(22,-42.8,470),'M12  400')],labels={(20,-442.8,490):'przedni koniec szyny',(14,-100,500):'profil środkowy boku'})
    A('pom_05_otwory',['szyna Y L'],(0,0,(20,-405,490.6),110),rest=rama,dims=[((21,-442.8,477),(21,-417.8,477),'M14a'),((21,-417.8,470),(21,-377.8,470),'M14c  40'),((21,-389,483.1),(21,-389,498.1),'M11  15')],size=(1100,700,240))
    J=pj('wozek_MGN15H_25x25',[(0,0,1),(0,-1,0),(1,0,0)],(35.2,-242.8+19,490.6-19)); J=pj('wozek_MGN15H_25x25',[(0,1,0),(0,0,1),(1,0,0)],(35.2,-242.8-19,490.6-19))
    A('pom_06_wozek',[],(20,18,(24,-242.8,492),135),rest=rama+['szyna Y L']+wy('L'),extra={'mocowanie':(CM,'rest'),'sruby':(SRW,'new'),'szablon':(tr(J,(26,0,0)),'jig')},colors={'mocowanie':'#e9dfc6'},arrows=[((58,-242.8,490.6),(38,-242.8,490.6))],labels={'szablon':'szablon wózka 25x25','mocowanie':'stare mocowanie gantry (poglądowo)','sruby':'4 śruby M3 w wózku'},xray=False)
    A('pom_06_dlugosc',[],(0,0,(20,-242.8,490.6),110),rest=rama+['szyna Y L'],extra={k:(M[k][1],'new') for k in wy('L')},dims=[((30,-263.8,510),(30,-221.8,510),'M16')],labels={(26,-242,500):'wózek Y od strony wnętrza drukarki'},size=(1100,700,240))
    A('pom_07_wozki',[],(-90,89.9,(255,-255,600),620),rest=[k for k in rama if 470<M[k][1].bounds[1][2]<510]+['szyna Y L','szyna Y P'],extra={k:(M[k][1],'new') for k in wy('L')+wy('P')},dims=[((26.5,-242,600),(483.6,-242,600),'M17  457')],labels={(18,-120,498):'lewa szyna, bok wewnętrzny',(492,-120,498):'prawa szyna'},size=(1000,1000,250))
    A('pom_08_belka',[],(-90,89.9,(253.8,-222,600),540),extra={'b':(BELKA,'new')},dims=[((3.8,-250,600),(503.8,-250,600),'M21  długość belki'),((10.85,-195,600),(496.4,-195,600),'M26  485,6')],labels={(24,-223.7,600):'para otworów, lewy koniec',(483,-223.7,600):'para otworów, prawy koniec'},size=(1100,520,240))
    q=bb(3.8,-232.2,521.2,60,-212.2,541.2).cut(bb(3,-230.2,523.2,61,-214.2,539.2))
    for x in BO[:2]: q=otw(q,x,-223.7,520,5.2,30)
    KB=tm(q)
    A('pom_08_koniec',[],(-90,89.9,(30,-222.2,600),75),extra={'b':(KB,'new')},dims=[((3.8,-207,600),(10.85,-207,600),'M23a'),((3.8,-200,600),(23.85,-200,600),'M23b'),((40,-232.2,600),(40,-223.7,600),'M27'),((52,-232.2,600),(52,-212.2,600),'M22b')],labels={(3.8,-216,600):'koniec belki: stąd mierzysz'},size=(1100,760,240))
    S_=DM('dodatki/szablon_belki_lewy'); print('szablon',S_.bounds.round(2).tolist())
    S_.apply_translation(-S_.bounds[0]); a=np.eye(4); a[:3,3]=(1.8,-234.2,541.3)
    S2=S_.copy(); S2.vertices[:,2]=S2.bounds[1][2]-S2.vertices[:,2]; S2.vertices[:,1]=S2.bounds[1][1]-S2.vertices[:,1]; S2.invert()
    S2.apply_translation((1.8,-232.2-0,541.2-4.2))
    A('pom_09_szablon',[],(-60,48,(28,-222,540),95),rest=[],extra={'b':(KB,'rest'),'szablon':(S2,'jig')},labels={'szablon':'szablon belki, rant opiera się o koniec i o bok belki',(50,-222,541):'belka'},size=(1100,900,250))
    LZ_=pj('linijka_od_zera',[(0,0,1),(-1,0,0),(0,-1,0)],(30.0,-380,500.0)); print('linijka',LZ_.bounds.round(1).tolist())
    PA={k:M[k] for k in M if 'Body149' in k or 'Body150' in k}
    A('pom_10_linijka',[],(-28,20,(25,-390,500),170),rest=[k for k in rama if M[k][1].bounds[1][2]<510]+['szyna Y L'],extra={'linijka':(LZ_,'jig')},labels={'linijka':'linijka od zera: półka leży na górze profilu, ząbek dotyka boku',(8,-330,500):'profil środkowy boku'},size=(1100,1000,260))
    LZ2=pj('linijka_od_zera',[(0,0,1),(-1,0,0),(0,-1,0)],(30.0,-200,500.0)); pb=[tm(bb(24,-300,z-4.5,26,-20,z+4.5)) for z in(459.4,489.9)]
    A('pom_10_odczyt',[],(0,0,(33,-222,497),110),rest=[k for k in rama if 'Body009' in k],extra={'linijka':(LZ2,'jig'),'belka':(tm(bb(36,-250,474,60,-230,494)),'new'),'pas':(tm(bb(36,-300,455,38,-190,464)),'rest'),'pas2':(tm(bb(36,-300,485.5,38,-190,494.5)),'rest')},colors={'pas':'#22272b','pas2':'#22272b'},dims=[((60,-254,500),(60,-254,474),'M30'),((60,-267,500),(60,-267,459.5),'M32a')],labels={(40,-240,480):'spód belki',(38,-275,459):'dolny pasek',(38,-275,490):'górny pasek',(33,-212,540):'liczby z plusem: ponad profilem'},xray=False,size=(1100,900,260))
    RZ,RG=M['rolka L gora'][1],M['rolka L dol'][1]; z0=RZ.bounds[0]; 
    RA=tr(RZ,-(RZ.bounds[0]+RZ.bounds[1])/2); RB=tr(RG,-(RG.bounds[0]+RG.bounds[1])/2); RB=tr(RB,(40,0,0))
    A('pom_11_rolki',[],(-90,8,(20,0,0),85),extra={'a':(RA,'new'),'b':(RB,'rest')},dims=[((-13,-9,-6),(-13,-9,6),'M34a'),((53,-9,-6.75),(53,-9,6.75),'M34b'),((-9,-9,10),(9,-9,10),'M35')],labels={(0,-7,0):'rolka zębata: ma zęby pod paskiem',(40,-7,0):'rolka gładka (łożyska)'},size=(1100,700,250),compass=False)
    J=pj('sprawdzian_rolek',[(1,0,0),(0,1,0),(0,0,1)],(0,0,0)); D=[12.4,13.2,14.2]; cx=5+12.4+5+13.2/2; cx2=5+12.4+5+13.2+5+7.1
    A('pom_11_sprawdzian',[],(-65,40,(cx2,20,3),90),extra={'spr':(tr(J,(0,0,-1.5)),'jig'),'rolka':(tr(RA,(cx2,20,0)),'new')},labels={'spr':'najmniejsza szczelina, która wchodzi do dna, to średnica','rolka':'rolka'},size=(1100,800,250),compass=False,xray=False)
    A('pom_12_polozenie',[],(-90,89.9,(35,-240,600),110),rest=['uchwyt L'],extra={'b':(KB,'new'),'r1':(M['rolka L gora'][1],'new'),'r2':(M['rolka L dol'][1],'new')},colors={'r1':'#5aa9e6','r2':'#7fb8ea'},dims=[((40,-232.2,600),(40,-247.25,600),'M37a'),((62,-232.2,600),(62,-260.7,600),'M37b')],labels={'uchwyt L':'stare mocowanie, lewe (poglądowo)',(7.5,-247.2,600):'bliższa rolka',(7.5,-260.7,600):'dalsza rolka'},size=(1100,800,250))
    A('pom_13_osX',[],(-90,0,(256,-232,531),125),rest=['belka','szyna X'],extra={'w':(M['wozek X'][1],'new')},dims=[((302,-243,526.8),(302,-243,535.8),'M40a'),((210,-243,521.2),(210,-243,531.3),'M42'),((248,-243,546),(264,-243,546),'M41a  16'),((285,-243,523.8),(285,-243,538.8),'M41b  15')],labels={'w':'wózek X, głowica zdjęta','szyna X':'szyna X','belka':'belka'},size=(1100,800,250))
    A('pom_13_bok',[],(0,0,(256,-232,531),80),rest=['szyna X'],extra={'b':(tm(bb(240,-232.2,521.2,275,-212.2,541.2)),'rest'),'w':(M['wozek X'][1],'new')},dims=[((290,-242.2,546),(290,-232.2,546),'M43  10')],labels={(276,-222,531):'belka od końca','w':'wózek X'},size=(1100,700,250))
    A('pom_14_plyta',['plyta glowicy'],(-90,0,(256.4,-262,531.5),110),dims=[((229.7,-270,563),(283.2,-270,563),'M44a  53,5'),((292,-270,504),(292,-270,559),'M44b  55'),((233.2,-270,540),(241.7,-270,540),'M45a'),((222,-270,514.3),(222,-270,531.1),'M45b'),((233.2,-270,521),(271.2,-270,521),'M45c  38')],labels={(233.2,-262,531.1):'wkładki gwintowane paska, lewa strona',(279.7,-262,531.1):'wkładki, prawa strona'},size=(1100,1000,250))
    A('pom_15_pasek',[],(0,0,(256,-245,522),95),rest=glow+['plyta glowicy','szyna X','wozek X'],extra={'b':(tm(bb(240,-232.2,521.2,275,-212.2,541.2)),'new'),'pd':(tm(bb(300,-254.4,520.2,301,-253,529.2)),'jig'),'pg':(tm(bb(300,-254.4,536.8,301,-253,545.8)),'jig')},dims=[((320,-232.2,549),(320,-253,549),'M46c'),((320,-206,521.2),(320,-206,500.4),'M48  20,8')],labels={(276,-222,531):'belka od końca',(301,-253.6,524.7):'dolny pasek: M46a, środek paska od spodu belki',(301,-253.6,541.3):'górny pasek: M46b',(262,-276,501):'dysza'},texts=[],size=(1100,1000,260),xray=False)
    mot=tm(cq.Workplane('XY').box(42.3,42.3,48).edges('|Z').chamfer(4).translate((0,0,-24)).union(cq.Workplane('XY').circle(11).extrude(2)).union(cq.Workplane('XY').circle(2.5).extrude(24)))
    kl=[k for k in M if 'Body190' in k][0]; KO=M[kl][1]; KO=tr(KO,-(KO.bounds[0]+KO.bounds[1])/2+np.array([0,0,14]))
    A('pom_16_silnik',[],(-65,12,(0,0,-12),110),extra={'m':(mot,'rest'),'k':(KO,'new')},dims=[((-32,-22,-48),(-32,-22,0),'M53, M62')],labels={'k':'koło: policz zęby (M51)','m':'sam korpus, bez wału i kołnierza'},size=(1100,900,250),compass=False,xray=False)
    # krancowka i klocek nakretki
    kr=bb(0,0,0,20,6.4,10.2)
    for x in(5.25,14.75): kr=kr.cut(cq.Workplane('XZ',origin=(x,7,2.8)).circle(1.25).extrude(9))
    KK=trimesh.util.concatenate([tm(kr),tm(bb(3,1,10.2,20,5,10.8))]); KK.apply_scale(1.6); nk=bb(50,0,0,84,12,33).cut(cq.Workplane('XY',origin=(67,6,-1)).circle(4).extrude(40))
    for x in(57,77): nk=nk.cut(cq.Workplane('XZ',origin=(x,13,23)).circle(2.5).extrude(15))
    A('pom_17_drobne',[],(-90,12,(42,0,15),105),extra={'kr':(KK,'new'),'nk':(tm(nk),'rest')},dims=[((5.25*1.6,-3,-4),(14.75*1.6,-3,-4),'M64a'),((0,-3,24),(32,-3,24),'M64b'),((50,-3,40),(84,-3,40),'M63a'),((90,-3,0),(90,-3,33),'M63b'),((57,-3,-6),(77,-3,-6),'M63d')],labels={'kr':'krańcówka (powiększona)','nk':'klocek nakrętki śruby Z'},size=(1100,750,250),compass=False)
    # zdjecia
    al=list(M); Z_=(400,300,2)
    ZD=[('F1',(-60,28,(255,-255,470),720)),('F2',(-90,89.9,(255,-255,600),640)),('F3',(-60,25,(20,-240,515),170)),('F4',(-120,25,(490,-240,515),170)),('F5',(25,15,(25,-240,505),170)),('F6',(-90,5,(256,-240,540),190)),('F7',(65,25,(256,-230,530),190)),('F8',(-130,30,(20,-40,500),260))]
    if len(sys.argv)<2 or any('pom_18'.startswith(q) or 'pom_18_zdjecia'.startswith(q) for q in sys.argv[1:]):
        im=[]
        for n,v in ZD: fig('pom_tmp','',[],v,rest=al,size=(640,470,8),compass=False); im.append((n,Image.open('instrukcja/pom_tmp.png').convert('RGB')))
        os.remove('instrukcja/pom_tmp.png'); w,h=im[0][1].size; C=Image.new('RGB',(2*w+20,4*h+60),'white'); D=ImageDraw.Draw(C)
        for i,(n,q) in enumerate(im):
            x,y=(i%2)*(w+20),(i//2)*(h+20); C.paste(q,(x,y)); D.rectangle([x,y,x+w-1,y+h-1],outline='#111',width=3); D.rectangle([x,y,x+90,y+54],fill='#111'); D.text((x+14,y+6),n,font=F(34,1),fill='white')
        C.quantize(64).save('instrukcja/pom_18_zdjecia.png',optimize=True)
    # przyciecie bialych marginesow u gory i u dolu
    import glob
    for f in glob.glob('instrukcja/pom_*.png'):
        q=Image.open(f).convert('RGB'); a=np.asarray(q); r=np.nonzero((a<250).any((1,2)))[0]; t,b=max(r[0]-12,0),min(r[-1]+13,a.shape[0])
        if t>0 or b<a.shape[0]: q.crop((0,t,q.width,b)).quantize(96).save(f,optimize=True)
