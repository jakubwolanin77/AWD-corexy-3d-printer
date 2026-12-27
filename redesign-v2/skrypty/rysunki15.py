# Rysunki krokow POMIARY_INSTRUKCJA.pdf: stan obecny + suwmiarka i przyrzady w miejscu przylozenia. .venv-cad/Scripts/python.exe rysunki15.py [nazwa...]
import sys
from rysunki14 import *
SZ_=(1240,860,270)
def B(n,*a,**k):
    if len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1:]): k.setdefault('size',SZ_); fig(n,'',*a,**k)
def suw(a,b,v,wew=False,dl=42,za=6,ogon=45):
    """suwmiarka: szczeki dotykaja a i b, wchodza w kierunku v; wew = pomiar otworu"""
    a,b,v=[np.array(q,float) for q in(a,b,v)]; L=np.linalg.norm(b-a); u=(b-a)/L; n=np.cross(u,v)
    def bl(u0,u1,v0,v1,t):
        m=trimesh.creation.box((u1-u0,v1-v0,2*t)); A=np.eye(4); A[:3,0]=u; A[:3,1]=v; A[:3,2]=n; A[:3,3]=a+u*(u0+u1)/2+v*(v0+v1)/2; m.apply_transform(A); return m
    s=1 if wew else -1; q=sorted
    j1=q((0,s*6)); j2=q((L,L-s*6)); 
    return trimesh.util.concatenate([bl(*j1,-dl,za,1.6),bl(*j2,-dl,za,1.6),bl(min(j1)-8,L+ogon,-dl-13,-dl,1.8),bl(j2[0]-6,j2[1]+16,-dl-16,-dl+3,3.2)])
JG=lambda m:(m,'jig')
KB=bb(3.8,-232.2,521.2,60,-212.2,541.2).cut(bb(3,-230.2,523.2,61,-214.2,539.2))
for x in BO[:2]: KB=otw(KB,x,-223.7,520,5.2,30)
KB=tm(KB)
SB=DM('dodatki/szablon_belki_lewy'); SB.apply_translation(-SB.bounds[0]); SBP=SB.copy()     # plasko, jak na stole
S2=SB.copy(); S2.vertices[:,2]=S2.bounds[1][2]-S2.vertices[:,2]; S2.vertices[:,1]=S2.bounds[1][1]-S2.vertices[:,1]; S2.apply_translation((1.8,-234.2,541.2-4.2))   # plytka na gorze belki, ranty w dol: dlugi rant wypada z TYLU
nis=[k for k in rama if M[k][1].bounds[1][2]<510]; SYL=['szyna Y L']+wy('L')
if __name__=='__main__':
    LP=trimesh.Trimesh(*PM['linijka_od_zera'],process=False); LP.apply_translation(-LP.bounds[0]); print('linijka',LP.extents.round(1),'szablon',SBP.extents.round(1))
    ex=LP.extents; ax=int(np.argmax(ex)); 
    if ax==0: p,q=(0,ex[1]/2,ex[2]),(ex[0],ex[1]/2,ex[2])
    B('kr_01_kontrola',[],(-65,38,(75,25,0),215),extra={'l':(LP,'new'),'s':(tr(SBP,(20,75,0)),'new')},dims=[((0,-8,0),(130,-8,0),'M0a  130,0'),((22,104,6),(72,104,6),'M0b, M0c  50,0')],labels={'l':'linijka od zera','s':'szablon belki: od wewnętrznej ścianki rantu do kreski na końcu'},compass=False,xray=False)
    B('kr_03_rama',[],(-58,24,(255,-255,320),1200),rest=rama,dims=[((-10,-525,20),(-10,-525,600),'M1a  620'),((520,-525,20),(520,-525,600),'M1b  620'),((X0,-520,640),(X1,-520,640),'M2a  530'),((X1+15,Y0,625),(X1+15,Y1,625),'M3b  530'),((X0-15,Y0,625),(X0-15,Y1,625),'M3a  530'),((X0,12,655),(X1,12,655),'M2b  530')],size=(1240,1000,200))
    B('kr_04_gora',[],(-90,89.9,(255,-255,600),620),rest=[k for k in rama if M[k][1].bounds[1][2]>610],dims=[((X0,Y0,625),(X1,Y1,625),'M4a  749,5',.27),((X1,Y0,625),(X0,Y1,625),'M4b  749,5',.27)],labels={(X0+22,Y0+22,625):'zahacz miarę o zewnętrzny narożnik słupka'},size=(1240,1000,250))
    B('kr_05_sciana',[],(-90,0,(255,-520,310),720),rest=rama,dims=[((X0,-522,0),(X1,-522,620),'M5a  815,7',.27),((X1,-522,0),(X0,-522,620),'M5b  815,7',.27)],size=(1240,1000,250))
    B('kr_06_przeswit',[],(-35,18,(40,-440,545),330),rest=rama,extra={'s':JG(suw((10,-465,500),(10,-465,600),(-1,0,0),True,60,12,60))},dims=[((250,-498,500),(250,-498,600),'M6e  99,9')],labels={(0,-400,500):'profil środkowy boku: od jego GÓRNEJ ścianki',(0,-400,600):'profil górny: do jego DOLNEJ ścianki','s':'suwmiarka pionowo, szczęki do pomiaru wewnątrz: M6a'},xray=False)
    B('kr_07_slupek',[],(90,5,(150,10,310),600),rest=rama,dims=[((10,12,300),(215.2,12,300),'M7a  205,2'),((225.2,-8,0),(225.2,-8,500),'M7b  500')],labels={(0,10,200):'lewy tylny słupek',(225,-10,150):'środkowy słupek'},size=(1240,900,250))
    po=[k for k in rama if 'Body004' in k][0]; J=trimesh.Trimesh(*PM['sprawdzian_rowka'],process=False); J.apply_translation((-15,-15,-1.5)); J.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[0,0,1])); J.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,1,0]))
    B('kr_08_rowek',[],(-62,30,(0,-528,300),105),rest=[po],extra={'spr':JG(tr(J,(0,-544.2,300)))},labels={'spr':'język włożony w rowek; ramiona mają dotknąć profilu',(-10,-520,325):'słupek ramy'},arrows=[((0,-580,300),(0,-556,300))],xray=False,size=(1240,900,270))
    B('kr_09_szyna',['szyna Y L'],(-12,16,(10,-250,495),560),rest=[k for k in rama if M[k][1].bounds[1][2]<510 or M[k][1].bounds[0][2]<1 and M[k][1].bounds[1][0]<20]+wy('L'),dims=[((21,-42.8,512),(21,-10,512),'M13a'),((22,-442.8,470),(22,-42.8,470),'M12  400')],labels={(20,-442.8,490):'przedni koniec szyny',(14,-100,500):'profil środkowy boku',(20,-150,490):'M10: szyna na boku wewnętrznym'})
    B('kr_10_otwory',['szyna Y L'],(0,0,(20,-405,490.6),105),rest=rama,extra={'s':JG(suw((20,-385,483.1),(20,-385,498.1),(-1,0,0),False,30,2,20))},dims=[((21,-442.8,477),(21,-417.8,477),'M14a'),((21,-417.8,470),(21,-377.8,470),'M14c  40')],labels={(21,-442.8,495):'koniec szyny','s':'M11: szerokość szyny, suwmiarka'},size=(1240,800,250))
    J=tr(pj('wozek_MGN15H_25x25',[(0,1,0),(0,0,1),(1,0,0)],(35.2,-261.8,471.6)),(26,0,0))
    B('kr_11_wozek',[],(20,18,(24,-242.8,492),130),rest=rama+['szyna Y L']+wy('L'),extra={'mocowanie':(CM,'rest'),'sruby':(SRW,'new'),'szablon':JG(J)},colors={'mocowanie':'#e9dfc6'},arrows=[((58,-242.8,490.6),(38,-242.8,490.6))],labels={'szablon':'szablon wózka 25x25','mocowanie':'stare mocowanie gantry (poglądowo)','sruby':'4 łby śrub M3 wchodzą w 4 otwory naraz'},xray=False)
    B('kr_12_dlugosc',[],(12,28,(25,-242.8,490.6),125),rest=rama+['szyna Y L'],extra={**{k:(M[k][1],'new') for k in wy('L')},'s':JG(suw((26,-263.8,490),(26,-221.8,490),(-1,0,0),False,32,3,30))},labels={wy('L')[0]:'wózek Y','s':'M16: suwmiarka od końca do końca wózka'},xray=False)
    B('kr_13_wozki',[],(-90,89.9,(255,-255,600),620),rest=[k for k in rama if 470<M[k][1].bounds[1][2]<510]+['szyna Y L','szyna Y P'],extra={k:(M[k][1],'new') for k in wy('L')+wy('P')},dims=[((26.5,-242,600),(483.6,-242,600),'M17  457')],labels={(18,-120,498):'lewa szyna',(492,-120,498):'prawa szyna',(26,-250,498):'ścianka wózka'},size=(1240,1000,250))
    B('kr_14_linijka',[],(-28,20,(25,-390,500),165),rest=nis+['szyna Y L'],extra={'l':JG(pj('linijka_od_zera',[(0,0,1),(-1,0,0),(0,-1,0)],(30.0,-380,500.0)))},labels={'l':'linijka od zera: półka leży na górze profilu',(12,-392,498):'ząbek pod półką dotyka boku profilu',(8,-330,500):'profil środkowy boku'},xray=False,size=(1240,960,270))
    LZ2=pj('linijka_od_zera',[(0,0,1),(-1,0,0),(0,-1,0)],(30.0,-200,500.0))
    B('kr_15_odczyt',[],(0,0,(33,-222,487),108),rest=[k for k in rama if 'Body009' in k],extra={'l':JG(LZ2),'belka':(tm(bb(36,-250,474,60,-230,494)),'new'),'pas':(tm(bb(36,-300,455,38,-190,464)),'rest'),'pas2':(tm(bb(36,-300,485.5,38,-190,494.5)),'rest')},colors={'pas':'#22272b','pas2':'#22272b'},dims=[((60,-254,500),(60,-254,474),'M30'),((60,-267,500),(60,-267,459.5),'M32a'),((60,-283,500),(60,-283,490),'M32b')],labels={(40,-240,480):'spód belki',(38,-296,459):'dolny pasek',(38,-296,490):'górny pasek',(33,-212,521):'powyżej zera: plus',(33,-212,470):'poniżej zera: minus'},xray=False,size=(1240,900,270))
    W4=wy('L')[0]; ws=M[W4][1]; yb=-238.
    B('kr_16_srodek',[],(-90,89.9,(45,-242,700),130),rest=['szyna Y L']+[k for k in nis if M[k][1].bounds[1][0]<20 and M[k][1].bounds[0][2]>470],extra={'w':(ws,'new'),'b':(tm(bb(34,yb-10,474,110,yb+10,494)),'rest')},colors={'b':'#9aa3ab'},dims=[((60,-242.8,700),(60,yb,700),'M31')],labels={'w':'wózek Y: jego środek',(95,yb,494):'środek belki',(0,-280,500):'profil środkowy boku'},texts=[],xray=False)
    RZ,RG=M['rolka L gora'][1],M['rolka L dol'][1]; RA=tr(RZ,-(RZ.bounds[0]+RZ.bounds[1])/2); RB=tr(tr(RG,-(RG.bounds[0]+RG.bounds[1])/2),(45,0,0))
    J=trimesh.Trimesh(*PM['sprawdzian_rolek'],process=False); cx2=5+12.4+5+13.2+5+7.1
    B('kr_17_rolki',[],(-65,40,(cx2,20,3),92),extra={'spr':JG(tr(J,(0,0,-1.5))),'rolka':(tr(RA,(cx2,20,0)),'new')},labels={'spr':'wchodzi do dna: to jest średnica','rolka':'rolka, bok bez paska'},compass=False,xray=False)
    B('kr_18_polozenie',[],(-90,89.9,(35,-240,600),108),rest=['uchwyt L'],extra={'b':(KB,'new'),'r1':(M['rolka L gora'][1],'new'),'r2':(M['rolka L dol'][1],'new')},colors={'r1':'#5aa9e6','r2':'#7fb8ea'},dims=[((40,-232.2,600),(40,-247.25,600),'M37a'),((62,-232.2,600),(62,-260.7,600),'M37b')],labels={'uchwyt L':'mocowanie, lewe (poglądowo)',(7.5,-247.2,600):'bliższa rolka',(7.5,-260.7,600):'dalsza rolka',(50,-222,600):'belka, z góry'})
    B('kr_19_pasek',[],(0,0,(256,-245,522),92),rest=glow+['plyta glowicy','szyna X','wozek X'],extra={'b':(tm(bb(240,-232.2,521.2,275,-212.2,541.2)),'new'),'pd':JG(tm(bb(300,-254.4,520.2,301,-253,529.2))),'pg':JG(tm(bb(300,-254.4,536.8,301,-253,545.8)))},dims=[((320,-232.2,549),(320,-253,549),'M46c'),((320,-206,521.2),(320,-206,500.4),'M48'),((320,-265,521.2),(320,-265,524.7),'M46a'),((320,-281,521.2),(320,-281,541.3),'M46b')],labels={(276,-222,531):'belka od końca, mierz od jej spodu',(301,-253.6,527):'dolny pasek',(301,-253.6,544):'górny pasek',(262,-276,501):'dysza'},xray=False,size=(1240,960,270))
    # demontaz
    g2=[k for k in M if M[k][0] in('X','glowica')]
    B('kr_20_demontaz',[],(-62,28,(250,-250,510),620),rest=nis+['szyna Y L','szyna Y P','szyna X','wozek X','uchwyt L','uchwyt P']+wy('L')+wy('P'),extra={'b':(BELKA,'new'),**{k:(tr(M[k][1],(0,-70,0)),'jig') for k in glow+['plyta glowicy']}},arrows=[((256,-268,560),(256,-318,560))],labels={(17,-222,541):'5: śruby przez belkę, lewa strona',(490,-222,541):'5: śruby przez belkę, prawa strona','plyta glowicy':'4: 4 śruby M3 płyty głowicy, głowica do przodu na podparcie',(150,-222,541):'6: belka wychodzi razem z szyną X',(26,-242,500):'7: wózki Y zostają na szynach'},xray=False,size=(1240,900,270))
    B('kr_21_belka',[],(-90,89.9,(253.8,-222,600),560),extra={'b':(BELKA,'new')},dims=[((3.8,-262,600),(503.8,-262,600),'M21  długość belki'),((10.85,-182,600),(496.4,-182,600),'M26  od otworu 1 do otworu 1')],labels={(3.8,-220,600):'lewy koniec, otwory 1 i 2',(503.8,-220,600):'prawy koniec, otwory 1 i 2'},size=(1240,520,260))
    KS=M['szyna X'][1]
    B('kr_21_szyna',[],(-55,25,(30,-225,535),130),extra={'b':(KB,'rest'),'s':(tm(bb(20,-238.7,526.8,60,-232.2,535.8)),'new'),'g':(tm(bb(20,-226.7,541.2,60,-217.7,547.7)),'jig')},labels={'s':'przód: tak jest w modelu','g':'góra: tak jest w pracy','b':'belka'},xray=False,size=(1240,640,270))
    B('kr_22_koniec',[],(-90,89.9,(35,-222.2,600),92),extra={'b':(KB,'new')},dims=[((44,-232.2,600),(44,-223.7,600),'M27'),((56,-232.2,600),(56,-212.2,600),'M22b'),((8.25,-205,600),(13.45,-205,600),'M25')],labels={(3.8,-216,600):'czoło belki',(10.85,-223.7,600):'otwór 1, bliżej końca',(23.85,-223.7,600):'otwór 2',(30,-232.2,600):'przednia ścianka belki'},size=(1240,760,260))
    B('kr_23_szablon',[],(-60,48,(28,-222,540),100),extra={'b':(KB,'rest'),'szablon':JG(S2)},labels={(2.5,-222,541):'krótki rant do CZOŁA belki',(40,-211.5,541.5):'długi rant do TYLNEGO boku','szablon':'otwór belki widać w okienku'},xray=False)
    B('kr_23_odczyt',[],(-90,89.9,(28,-228,700),64),extra={'b':(KB,'rest'),'szablon':JG(S2)},dims=[((3.8,-240,700),(10.85,-240,700),'M23a'),((3.8,-244.5,700),(23.85,-244.5,700),'M23b')],labels={(2.5,-226,700):'czoło belki: stąd liczysz',(8.3,-223.7,600):'lewa krawędź otworu 1',(26.4,-223.7,600):'prawa krawędź otworu 2',(33.8,-228.6,700):'długa kreska: 30 mm'},hatch=False,xray=False,size=(1240,860,260))
    B('kr_24_wozekX',[],(-90,0,(256,-232,531),115),rest=['belka','szyna X'],extra={'w':(M['wozek X'][1],'new')},dims=[((302,-243,526.8),(302,-243,535.8),'M40a'),((248,-243,546),(264,-243,546),'M41a'),((285,-243,523.8),(285,-243,538.8),'M41b')],labels={'w':'wózek X, głowica zdjęta',(215,-240,531):'szyna X',(230,-240,523):'belka'},size=(1240,640,260))
    B('kr_25_bok',[],(0,0,(256,-230,531),75),rest=['szyna X'],extra={'b':(tm(bb(240,-232.2,521.2,275,-212.2,541.2)),'rest'),'w':(M['wozek X'][1],'new')},dims=[((290,-242.2,546),(290,-232.2,546),'M43'),((290,-249,521.2),(290,-249,531.3),'M42')],labels={(276,-222,531):'belka od końca',(262,-240,536):'wózek X',(290,-236,531.3):'środek szyny X'},xray=False,size=(1240,700,260))
    B('kr_26_plyta',['plyta glowicy'],(-90,0,(256.4,-262,531.5),105),dims=[((229.7,-270,563),(283.2,-270,563),'M44a  53,5'),((292,-270,504),(292,-270,559),'M44b  55'),((233.2,-270,540),(241.7,-270,540),'M45a'),((222,-270,514.3),(222,-270,531.1),'M45b'),((233.2,-270,521),(271.2,-270,521),'M45c  38')],labels={(233.2,-262,531.1):'wkładki gwintowane paska, lewa strona',(279.7,-262,531.1):'wkładki, prawa strona'},size=(1240,900,270))
    B('kr_27_rolki',[],(-90,8,(22,0,0),80),extra={'a':(RA,'new'),'b':(RB,'rest'),'s':JG(suw((0,-9,-6),(0,-9,6),(0,1,0),False,20,6,12))} if 0 else {'a':(RA,'new'),'b':(RB,'rest')},dims=[((-13,-9,-6),(-13,-9,6),'M34a'),((58,-9,-6.75),(58,-9,6.75),'M34b'),((-9,-9,10),(9,-9,10),'M35')],labels={(0,-7,0):'rolka zębata: zęby pod paskiem',(45,-7,0):'rolka gładka (łożyska)',(45,0,6.75):'otwór na śrubę: M36'},size=(1240,640,260),compass=False)
    mot=tm(cq.Workplane('XY').box(42.3,42.3,48).edges('|Z').chamfer(4).translate((0,0,-24)).union(cq.Workplane('XY').circle(11).extrude(2)).union(cq.Workplane('XY').circle(2.5).extrude(24)))
    kl=[k for k in M if 'Body190' in k][0]; KO=M[kl][1]; KO=tr(KO,-(KO.bounds[0]+KO.bounds[1])/2+np.array([0,0,14]))
    B('kr_28_silnik',[],(-65,14,(0,0,-22),150),extra={'m':(mot,'rest'),'k':(KO,'new'),'s':JG(suw((0,-21.2,-48),(0,-21.2,0),(0,1,0),False,34,6,22))},labels={'k':'koło: policz zęby (M51)',(0,0,24):'wał: średnica i kształt (M52)','m':'sam korpus, bez kołnierza i wału','s':'M53: długość korpusu'},compass=False,xray=False,size=(1240,900,270))
    # pasek 9 mm z zebami GT2
    pq=cq.Workplane('XY').box(60,.75,9,centered=False)
    for i in range(30): pq=pq.union(cq.Workplane('XY').center(1+2*i,.75).circle(.6).extrude(9).intersect(cq.Workplane('XY').box(62,1,9,centered=False).translate((-1,.55,0))))
    B('kr_29_pasek',[],(60,32,(30,0,4),70),extra={'p':(tm(pq),'new')},dims=[((62,1,0),(62,1,9),'M50a  9'),],labels={(20,1.3,5):'zęby',(40,.4,9):'M50b: grubość razem z zębem, ok. 1,4'},compass=False,xray=False,size=(1240,700,260))
    # os Z: szyna pionowa z wozkiem
    s=bb(0,0,0,20,20,200); r=bb(2.5,-10,0,17.5,0,200); w=bb(-6,-16,70,26,-4,128.8)
    for a_ in(-12.5,12.5):
        for c_ in(-12.5,12.5): w=w.cut(cq.Workplane('XZ',origin=(10+a_,-10,99.4+c_)).circle(1.5).extrude(9))
    J=trimesh.Trimesh(*PM['wozek_MGN15H_25x25'],process=False); J.apply_translation(-(J.bounds[0]+J.bounds[1])/2); J.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0])); J.apply_translation((10,-34,99.4))
    B('kr_30_wozekZ',[],(-62,20,(10,-10,100),190),extra={'sl':(tm(s),'rest'),'r':(tm(r),'rest'),'w':(tm(w),'new'),'j':JG(J)},dims=[((-14,-16,70),(-14,-16,128.8),'M60b')],arrows=[((10,-62,99.4),(10,-40,99.4))],labels={'j':'szablon wózka: ten, w który trafiają 4 otwory (M60a)',(26,-10,80):'wózek osi Z',(10,-10,150):'szyna Z, pionowa (M61: jej długość)','sl':'profil'},compass=False,xray=False,size=(1240,900,270))
    nk=bb(0,0,0,34,12,33).cut(cq.Workplane('XY',origin=(17,6,-1)).circle(4).extrude(40))
    for x in(7,27): nk=nk.cut(cq.Workplane('XZ',origin=(x,13,23)).circle(2.5).extrude(15))
    B('kr_31_klocek',[],(-68,18,(17,0,14),82),extra={'n':(tm(nk),'new')},dims=[((0,-4,-6),(34,-4,-6),'M63a  34'),((38,-4,0),(38,-4,33),'M63b  33'),((7,-2,14),(27,-2,14),'M63d  20'),((-4,0,33),(-4,12,33),'M63c')],labels={(17,6,33):'otwór śruby Tr8',(7,-0,23):'otwory mocujące'},compass=False,xray=False,size=(1240,800,260))
    kr=bb(0,0,0,20,6.4,10.2)
    for x in(5.25,14.75): kr=kr.cut(cq.Workplane('XZ',origin=(x,7,2.8)).circle(1.25).extrude(9))
    B('kr_32_krancowka',[],(-90,12,(10,0,4.5),42),extra={'k':(tm(kr),'new'),'d':(tm(bb(3,1,10.2,20,5,10.8)),'rest')},dims=[((5.25,-3,-3),(14.75,-3,-3),'M64a  9,5'),((0,-3,14),(20,-3,14),'M64b  20')],labels={'d':'dźwignia',(5.25,0,2.8):'otwory na śruby'},compass=False,xray=False,size=(1240,640,260))
    B('kr_33_stol',[],(-60,30,(155,155,0),470),extra={'p':(tm(bb(0,0,0,310,310,4)),'new'),'k1':(tm(bb(140,310,1,146,370,4)),'rest'),'k2':(tm(bb(164,310,1,170,370,4)),'rest')},colors={'k1':'#c0392b','k2':'#22272b'},dims=[((0,-14,4),(310,-14,4),'M66a  310'),((324,0,4),(324,310,4),'M66b  310')],labels={'p':'płyta grzewcza stołu',(143,365,4):'M65: miernik do dwóch przewodów grzałki, odłączonych od płyty głównej'},compass=False,xray=False,size=(1240,760,270))
    import glob
    for f in glob.glob('instrukcja/kr_*.png'):
        q=Image.open(f).convert('RGB'); a=np.asarray(q); r=np.nonzero((a<250).any((1,2)))[0]; t,b=max(r[0]-12,0),min(r[-1]+13,a.shape[0])
        if t>0 or b<a.shape[0]: q.crop((0,t,q.width,b)).quantize(96).save(f,optimize=True)
