# Wszystkie rysunki instrukcji. .venv-cad/Scripts/python.exe rysunki13.py [prefiks ...]
from kroki_rys import *
FG={}
def A(name,old=None,**o):
    a,k=OLD[old] if old else ((None,'',[],None),{}); k={**k,**o}; new=k.pop('new',a[2]); view=k.pop('view',a[3] if len(a)>3 else None); k.pop('note',None); FG[name]=lambda: fig(name,'',new,view,**k)
def C_(name,*a,**k): FG[name]=lambda: przekroj(name,*a,**k)
bxm=lambda x0,y0,z0,x1,y1,z1: (lambda m:(m.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]),m)[1])(trimesh.creation.box((x1-x0,y1-y0,z1-z0)))
def at(m,R,t): m=m.copy(); E=np.eye(4); E[:3,:3]=R; E[:3,3]=t; m.apply_transform(E); return m
def cat(*m): return trimesh.util.concatenate(m)
gr={k:'#d3d7db' for k in rama}; tul=lambda *n: [f'tul_{i:02d}' for i in n]
PRZ=lambda n: step_mesh(f'przyrzady/{n}.step')
tylko=lambda f: [k for k in M if f(M[k][1].bounds)]
# --- okladka
colr={k:{'Rama':'#c3c9ce','Mocowania':'#f0852b','Silniki':'#55606b','Szyny':'#8a949e','Ruch Y':'#f7b87f','Ruch XY':'#5aa9e6','Ruch Z':'#f3cf6b','Os Z stale':'#9fd0a8','Plaskowniki':'#c9a0dc','Elektronika':'#8fc1ea','Elektronika wzory':'#6f7c88','Nozki':'#f0852b','Kable':'#4a7fb5'}.get(M[k][0],'#d3d7db') for k in M}
A('00_calosc',new=[],view=(-125,24,(255,-255,300),940),rest=list(M),colors=colr,arrow=False,labels={(255,-510,610):'A. Rama i szyny: kroki 1–4',(0,-477,585):'C. Napęd XY: kroki 6–9 i 14–16',(85,-437,25):'B. Oś Z: kroki 5 i 10–12',(300,-300,328):'D. Stół: kroki 17–18',(256,-300,560):'E. Głowica: krok 19',(-10,-250,250):'F. Płaskowniki i nóżki: kroki 13 i 20',(-10,-60,440):'G. Elektronika i kable z tyłu: kroki 21–23',(255,-462,533):'H. Paski: krok 24'})
A('00_tyl',new=[],view=(52,22,(255,-255,300),940),rest=list(M),colors=colr,arrow=False,labels={(300,30,400):'płyta Octopus i wentylatory',(110,40,110):'zasilacz 24 V',(110,40,230):'zasilacz 48 V',(-6,5,560):'naciąg paska pętli B',(516,5,545):'naciąg paska pętli A'} and {'wentylatory_4x4010':'płyta wentylatorów FAN','atrapa_PSU24':'zasilacz 24 V','atrapa_PSU48':'zasilacz 48 V','atrapa_PSU5':'zasilacz 5 V','plaskownik_T':'tylny płaskownik','RL_wspornik_zewn':'RL: naciąg pętli A','RR_wspornik_zewn':'RR: naciąg pętli B','atrapa_Pi':'Raspberry Pi'})
# --- 1-4 rama
def cor_(b,z): return cor(1 if b[0] else -1,1 if b[1] else -1,1 if z else -1,(-10 if b[0] else 520,-520 if b[1] else 10,0 if z else 620))
J4=lambda z: {f'j{i}':(cor_(b,z),'jig') for i,b in enumerate(((1,1),(0,1),(1,0),(0,0)))}
post4=[k for k in post if k!='Profile2020_014 Body014']
A('01a',new=bot,view=(-125,28,(255,-255,250),980),rest=post4,labels={'Profile2020_6 Body008':'4 profile 490 mm tworzą dolny pierścień',post4[0]:'4 słupki 620 mm'},arrow=False,colors={k:'#d3d7db' for k in post4})
A('01b',new=[],view=(-125,28,(255,-255,250),980),rest=bot+post4,extra=J4(1),labels={'j0':'1. dociśnij narożnik z zewnątrz do obu profili i słupka','j1':'2. przykręć go do profili','j2':'3. dopiero teraz dokręć kątownik ramy'},arrow=False,colors=gr)
A('01c',new=[],view=(-90,89,(255,-255,10),640),rest=bot+post4,colors={k:'#7d868e' for k in rama},dims=[((-10,-520,30),(520,10,30),'749,5 mm'),((-10,10,30),(520,-520,30),'749,5 mm')],labels={(-10,-520,20):'mierz po zewnętrznych narożach',(520,-300,20):'różnica przekątnych: najwyżej 0,5 mm'},arrow=False)
gora=[k for k in top]
A('01d',new=gora,view=(-125,24,(255,-255,320),1000),rest=bot+post4,extra=J4(0),dims=[((-10,-520,20),(-10,10,600),'815,7 mm')],labels={'j0':'te same 4 narożniki, teraz u góry',top[2]:'4 profile 490 mm u góry',(-10,-255,310):'przekątne czterech boków: 815,7 mm, różnica najwyżej 0,5 mm'},arrow=False,xray=False)
A('02a','02_wzorce_wysokosci',new=['Profile2020_2 Body013','Profile2020_4 Body011'],rest=[k for k in rama if k not in('Profile2020_5 Body009','Profile2020_3 Body012','Profile2020_014 Body014')],extra={'a0':(hx(10,1),'jig'),'a1':(hx(500,-1),'jig')},labels={'a1':'wysokosc_X_100.00 przy obu słupkach','Profile2020_2 Body013':'przedni profil środkowy; tylny ustaw tak samo'},dims=[((255,-520,500),(255,-520,600),'100,00')],colors={**gr,'Profile2020_2 Body013':'#f0852b','Profile2020_4 Body011':'#f0852b'},arrow=False)
A('02b','02_wzorce_wysokosci',new=['Profile2020_5 Body009','Profile2020_3 Body012'],rest=[k for k in rama if k!='Profile2020_014 Body014'],view=(-155,18,(255,-255,500),760),extra={'b0':(jig('wysokosc_Y_118.50',None,(0,-500,481.5)),'jig'),'b1':(jig('wysokosc_Y_118.50',None,(510.1,-500,481.5)),'jig'),'b2':(jig('wysokosc_Y_118.50',rz(180),(0,-10,481.5)),'jig')},labels={'b0':'wysokosc_Y_118.50 przy obu słupkach','Profile2020_5 Body009':'lewy profil środkowy; prawy ustaw tak samo'},dims=[((-10,-255,481.5),(-10,-255,600),'118,50')],colors={**gr,'Profile2020_5 Body009':'#f0852b','Profile2020_3 Body012':'#f0852b'},arrow=False)
ws=at(PRZ('wzorzec_slupka_205.2'),np.eye(3),(10,-30,150)); wsr=screw((206.2,-10,156),X,16,4,8.5,5,5)
A('02c',new=['Profile2020_014 Body014'],view=(-62,24,(200,-30,230),560),rest=[k for k in rama if M[k][1].bounds[0][1]>-35 or M[k][1].bounds[1][1]>0],extra={'w0':(ws,'jig'),'w1':(wsr,'jig')},labels={'w0':'wzorzec_slupka_205.2 między lewym tylnym słupkiem a środkowym','Profile2020_014 Body014':'słupek środkowy 500 mm, przed tylnym profilem'},dims=[((10,-32,200),(215.2,-32,200),'205,2')],colors={'Profile2020_014 Body014':'#f0852b'},arrow=False)
mk=at(PRZ('wzorzec_konca_szyny_Y_31.5'),[[0,-1,0],[1,0,0],[0,0,1]],(7.5,-41.5,481.5))
A('03a','03_szyny_Y',new=['szyna L'],view=(-150,38,(10,-200,485),470),extra={'k':(mk,'jig'),'s0':(sd(0,-420),'jig'),'s1':(sd(0,-130),'jig')},screws=[('M3x10 + nakrętka T M3, od środka szyny na zewnątrz',[((0,y,492),Z) for y in(-341,-241,-181)],10,24,(5.5,3,3))],labels={'k':'wzorzec_konca_szyny_Y_31.5 między słupkiem a szyną','s0':'siodlo_szyny ×2: stawia szynę na środku profilu','szyna L':'szyna lewa, 400 mm'},lens=[((0,-30,488),70,'PG')],arrow=False)
A('03b','03_szyny_Y',new=['szyna P'],rest=no(rama,*top)+['szyna L'],extra={'r0':(A_,'jig'),'r1':(B_,'jig')},screws=[],labels={'szyna P':'szyna prawa, na razie luźna','r0':'rozstaw_szyn_A','r1':'rozstaw_szyn_B: ma wejść bez siły z przodu, w środku i z tyłu'},dims=[((0,-440,492),(510.1,-440,492),'510,1')],arrow=False)
A('03c',new=['zderzak_przod_lewy','zderzak_przod_prawy'],view=(-140,40,(20,-440,490),190),rest=hidF+szY,labels={'zderzak_przod_lewy':'zderzak_przod: za końcem szyny, po jednym na stronę'},screws=[('M3x16 z niskim łbem + nakrętka T M3',[((0,-421,496),Z)],16,28,(6,2,3))],move=(0,0,18))
Zb=[k for k in bot+post if k!='x']
A('04a','04_szyny_Z',new=['szyna Z L','szyna Z P'],rest=Zb,view=(-118,20,(255,-400,230),680),extra={k:v for k,v in OLD['04_szyny_Z'][1]['extra'].items() if k!='k2'}|{'s0':(at(PRZ('siodlo_szyny'),[[0,0,1],[1,0,0],[0,1,0]],(9.95,-510.35,300)),'jig')},labels={'k0':'klocek stoi na dolnym profilu wysokością 39,5 mm','szyna Z L':'szyna Z1, stoi na klocku','szyna Z P':'szyna Z3','s0':'siodlo_szyny ustawia szynę na środku słupka'},dims=[((14,-503,20),(14,-503,59.5),'39,5')])
A('04b','04_szyny_Z',new=['szyna Z T'],rest=Zb,view=(-70,22,(225,-60,230),560),extra={'k2':OLD['04_szyny_Z'][1]['extra']['k2'],'s0':(at(PRZ('siodlo_szyny'),[[1,0,0],[0,0,-1],[0,1,0]],(225.16,-30.04,300)),'jig')},labels={'k2':'klocek stoi na blacie wysokością 63 mm','szyna Z T':'szyna Z2 na środkowym słupku','s0':'siodlo_szyny'},dims=[((205,-46,0),(205,-46,63),'63')])
# --- 5 silniki Z
mz=['Z_silnik_lewy','silnik Z L']; m3z=[((74.1+a*15.5,-436.9+b*15.5,46),Z) for a in(-1,1) for b in(-1,1)]
A('05a',new=['silnik Z L'],rest=['Z_silnik_lewy'],view=(-50,40,(50,-450,15),240),move={'silnik Z L':(0,0,-70)},screws=[('M3x10 + podkładka ×4, przez płytę od góry w silnik',m3z,10,28,(5.5,3,3))],labels={'silnik Z L':'silnik Z, wał do góry','Z_silnik_lewy':'Z1 (tak samo Z2 i Z3)'})
szl=OLD['05_silniki_Z'][1]['screws']
A('05b','05_silniki_Z',new=['Z_silnik_lewy','Z_silnik_prawy','silnik Z L','silnik Z P'],view=(-90,45,(255,-430,30),620),rest=[k for k in Zb if k!='Profile2020_014 Body014']+['szyna Z L','szyna Z P'],move={},screws=[('od góry: M5x14 + 2 podkładki, 4 na mocowanie',[p for p in szl[0][1] if p[0][1]<-300],14,45),('',szl[1][1],14,30,(9.5,2.75,5))],labels={'Z_silnik_lewy':'Z1','Z_silnik_prawy':'Z3',(24,-442,10):'od środka w bok: M5x14 z łbem kulistym + 2 podkładki ×2, klucz 3 mm'},arrows=[((160,-300,20),(95,-385,20)),((350,-300,20),(415,-385,20))])
A('05c','05_silniki_Z',new=['Z_silnik_tyl','silnik Z T'],view=(-60,32,(250,-60,40),330),rest=Zb+['szyna Z T'],move={},screws=[('od góry: M5x14 + 2 podkładki ×2',[((x,0,29),Z) for x in(246,276)],14,45),('',[((x,-18.2,10),nY) for x in(246,276)],14,20)],labels={'Z_silnik_tyl':'Z2',(261,-30,10):'z przodu, od spodu mocowania: M5x14 + 2 podkładki ×2 w tylny dolny profil'},arrows=[((330,-190,20),(290,-140,20))])
# --- 6 gantry i stosy
def stos(n,plane,right,x,y,win,part,ro,tu,lab,dm,ax): C_(n,plane,*ax,[(M[part][1],'#f3c9a4','///')]+[(m,'#cfd6dc','xx') for m in ro]+[(m,'#555b62','') for m in x]+[(M[t][1],'#8fc1ea','' if M[t][1].extents[0]<8 else '||||') for t in tu],win,labels=lab,dims=dm)
hol=lambda k: (lambda b: cyl(b[1][0]-b[0][0],b[1][2]-b[0][2],(b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,b[0][2],5.2))(M[k][1].bounds)
os_=lambda x,y,z0,L,H=5: cat(cyl(5,L,x,y,z0),)
G1,G2,G3,G4=(7.5,-247.25),(7.5,-260.7),(498.8,-247.2),(498.85,-260.65); xax=((1,0,0),(0,-1,0))
def g5(xy,z0,z1): return cat(cyl(5,z1-z0+5,*xy,z0),cyl(8.5,5,*xy,z0-5)),hexn(*xy,z1+.2)
b1,n1=g5(G1,506.65,550.15); b2,n2=g5(G2,506.65,550.15); b3,n3=g5(G3,503.5,550.15); b4,n4=g5(G4,503.5,550.15)
rr=[hol(f'rolka gantry Body{i}') for i in(186,189)]; rp=[hol(f'rolka gantry Body{i}') for i in(183,188)]
C_('06a',(7.5,-254,526),(1,0,0),(0,-1,0),[(M['uchwyt L'][1],'#f3c9a4','///'),(rr[0],'#cfd6dc','xx'),(rr[1],'#cfd6dc','xx')]+[(m,'#555b62','') for m in(b1,b2,n1,n2)]+[(M[t][1],'#8fc1ea','') for t in tul(*range(8,15))],(-33,33,-32,33),labels=[((-10.5,6),'G1, tył: tuleja 19,4 nad rolką'),((-10.7,-17.2),'podkładka 1 mm przy każdym wydruku'),((-13,-10),'G1: rolka 13,5 mm na dole'),((10,-8),'G2, przód: tuleja 17,3 pod rolką'),((13,6),'G2: rolka 12 mm u góry'),((10,14.4),'tuleja 3,6 nad rolką G2')])
C_('06b',(498.82,-254,526),(1,0,0),(0,-1,0),[(M['uchwyt P'][1],'#f3c9a4','///'),(rp[0],'#cfd6dc','xx'),(rp[1],'#cfd6dc','xx')]+[(m,'#555b62','') for m in(b3,b4,n3,n4)]+[(M[t][1],'#8fc1ea','') for t in tul(*range(15,22))],(-33,33,-35,32),labels=[((-10.5,-10),'G3, tył: tuleja 19,4 pod rolką'),((-13,6),'G3: rolka 13,5 mm u góry'),((-10.7,13.7),'podkładka 1 mm przy każdym wydruku'),((10,4),'G4, przód: tuleja 17,3 nad rolką'),((13,-10),'G4: rolka 12 mm na dole'),((10,-18),'tuleja 3,6 pod rolką G4')])
A('06c','06_gantry',new=['uchwyt L','uchwyt P']+sel('rolka gantry')+tul(*range(8,22)),rest=no(rama,*top)+szY+['wozek L','wozek P'],move=(0,0,55),labels={'uchwyt P':'1. prawy uchwyt dokręć od razu','uchwyt L':'2. lewy na razie lekko: M3x16 + 2–3 podkładki','wozek L':'wózek MGN15H'},arrow=False,arrows=[((x,-254,640),(x,-254,600)) for x in(7.5,498.8)])
A('06d','06_gantry',new=['belka karbonowa','szyna X'],rest=no(rama,*top)+szY+['wozek L','wozek P','uchwyt L','uchwyt P']+sel('rolka gantry'),move=(0,-70,0),labels={'belka karbonowa':'belka z szyną X: równy luz ok. 1 mm z obu końców','uchwyt L':'na końcu dokręć lewy uchwyt'})
# --- 7 kolo i FL
def silnik_xy(): return cat(bxm(-21.15,-21.15,-48,21.15,21.15,0),cyl(22,2,0,0,0)),cyl(5,24,0,0,0)
def kolo(up=True):
    p=[(16,7.25,2.5),(16,1,9.75),(12.4,10.5,10.75),(16,1.25,21.25)]; m=[cyl(d,h,0,0,z,5) for d,h,z in p]
    for i in range(20): a=2*math.pi*i/20; t=bxm(6,-.55,10.75,6.55,.55,21.25); t.apply_transform(trimesh.transformations.rotation_matrix(a,[0,0,1])); m.append(t)
    m=cat(*m)
    if not up: m=at(m,[[1,0,0],[0,-1,0],[0,0,-1]],(0,0,25))
    return m
ms,mv=silnik_xy(); pk=PRZ('przymiar_kola_22.5'); vs=(-120,24,(0,0,-6),82)
sm=dict(size=(800,900,230),compass=False,arrow=False)
A('07a_ok',new=[],view=vs,extra={'m':(ms,'rest'),'w':(mv,'rest'),'k':(kolo(),'new'),'p':(pk,'jig')},labels={'k':'piasta z wkrętami do silnika','p':'przymiar stoi na czole silnika, koło dotyka jego wargi'},mark='ok',**sm)
A('07a_zle',new=[],view=vs,extra={'m':(ms,'rest'),'w':(mv,'rest'),'k':(kolo(False),'new')},labels={'k':'zęby przy silniku: pasek będzie na złej wysokości'},mark='zle',**sm)
A('07b',new=['silnik FL','kolo FL','kolnierz FL'],rest=['FL_mocowanie'],view=(-150,30,(0,-478,545),230),move=(0,0,60),screws=[('M3x12 + podkładka ×4, od dołu',[((7.5+a*15.5,-477+b*15.5,537.4),nZ) for a in(-1,1) for b in(-1,1)],12,28,(5.5,3,3))],labels={'FL_mocowanie':'FL','silnik FL':'silnik z kołem, wał w dół'},fine=('FL_mocowanie',))
A('07c','07_FL',fine=('FL_mocowanie',),labels={'FL_mocowanie':'FL','silnik FL':'silnik jest już przykręcony'})
# --- 8 T22, 9 FR T23
x2,y2=-8.5,-455.95; bt=cat(cyl(5,40,x2,y2,531.6-40),cyl(8.5,5,x2,y2,531.6)); nt=hexn(x2,y2,497.4); cat_=cat
C_('08a',(x2,y2,514),(0,1,0),(1,0,0),[(M['t022_blok'][1],'#f3c9a4','///'),(hol('t022'),'#cfd6dc','xx'),(bt,'#555b62',''),(nt,'#777d84','')]+[(M[t][1],'#8fc1ea','') for t in tul(0,1,2,3)],(-20,24,-22,25),labels=[((-3.1,8.7),'tuleja 1,6'),((3,8.7),'tuleja 1,6') ,((4.5,10),'podkładka 1 mm'),((7,2),'rolka 12 mm'),((-4.5,-6.2),'podkładka 1 mm'),((3,-5),'tuleja 1,6'),((-3,20),'oś M5x40 od góry'),((-3.4,-14.5),'nakrętka M5 w kieszeni')][:1]+[((4.5,10),'podkładka 1 mm'),((-7,2),'rolka 12 mm'),((-4.7,-6.2),'podkładka 1 mm'),((3.1,-5),'tuleja 1,6'),((-3,20),'oś M5x40 od góry, 0,5 Nm'),((-3.4,-14.5),'nakrętka M5 w kieszeni')],dims=[((13,-6.73),(13,10.58),'17,3')])
A('08b','08_t022',labels={'t022_blok':'T22 od środka drukarki','t022':'rolka ze stosem z kroku 8a'},screws=[('M5x14 + 1 podkładka ×2, od góry',[((0,y,490.5),Z) for y in(-484.2,-471.5)],14,58),('M5x16 z łbem kulistym w słupek, klucz 3 mm',[((0,-487,516.5),Y)],16,45,(9.5,2.75,5))],fine=('t022_blok',),rest=no(B4,'szyna X','belka','rolka','uchwyt')+FLs)
A('09a','09_FR',new=['FR_mocowanie'],view=(-40,22,(505,-470,500),270),rest=no(hidF,'x')+szY+kat,move=(70,0,30),labels={'FR_mocowanie':'FR bez silnika: z prawej, 30 mm wyżej, potem opuść'},fine=('FR_mocowanie',),screws=[])
x3,y3=518.9,-489.15; b3t=cat(cyl(5,40,x3,y3,548.75-40),cyl(8.5,5,x3,y3,548.75)); n3t=hexn(x3,y3,514.1)
C_('09b',(x3,y3,531),(0,1,0),(-1,0,0),[(M['t023_blok'][1],'#f3c9a4','///'),(hol('t023'),'#cfd6dc','xx'),(b3t,'#555b62',''),(n3t,'#777d84','')]+[(M[t][1],'#8fc1ea','') for t in tul(4,5,6,7)],(-22,33,-24,25),labels=[((-7,2),'rolka 12 mm'),((3,8.3),'tuleja 1,6'),((-4.7,9.7),'podkładka 1 mm'),((4.7,-6.5),'podkładka 1 mm'),((-3,-5.2),'tuleja 1,6'),((3,20.3),'oś M5x40 od góry, 0,5 Nm'),((-3.4,-15),'nakrętka M5 w szczelinie')],dims=[((13.5,-7.05),(13.5,10.25),'17,3')])
A('09c','09_FR',new=['t023_blok','t023'],view=(-160,24,(500,-470,510),270),rest=no(hidF,'x')+szY+kat+['FR_mocowanie'],labels={'t023_blok':'T23 od środka; szparę przy słupku wypełnij podkładkami','t023':'rolka ze stosem z kroku 9b','FR_mocowanie':'FR'},move=(-75,0,0),fine=('t023_blok','FR_mocowanie'))
A('09d','09_FR',new=FRs+['sruby M3 FR'],rest=no(hidF,'x')+szY+kat+['FR_mocowanie','t023_blok','t023'],labels={'silnik FR':'silnik z kołem od środka, z góry','sruby M3 FR':'M3x12 + podkładka ×4 od dołu'})
# --- 10-12
A('10','10_lozyska_Z',labels={'Z_lozysko_lewe':'Z1','Z_lozysko_prawe':'Z3: dopiero po T23','Z_lozysko_tyl':'Z2: 2 × M5x14 + 2 podkładki','lozysko T':'łożysko 608 wciśnij na dno gniazda'},screws=[('M5x14 + 1 podkładka: po 2 z przodu',[((x,-491.5,z),Y) for x in(0,510.1) for z in(409,444)],14,75)])
kz=M['kolki L'][1]; arm=M['Z_ramie_lewe'][1]
A('11a',new=['kolki L'],rest=['Z_ramie_lewe'],view=(-35,42,(80,-455,265),190),move=(0,0,40),labels={'kolki L':'2 kołki Ø5×20 na ramię, klej epoksydowy','Z_ramie_lewe':'ramię Z1'},lens=[((114.2,-426.5,281),42,'LG')])
A('11b',new=['nakretka L'],rest=['Z_ramie_lewe','kolki L'],view=(55,34,(76,-460,265),190),move=(0,45,0),screws=[('M5x30 ×2 + nakrętka; podkładki: przód 1, tył 2',[((74.1+a*10,-442.9-10,253 if 0 else 252.8),nY) for a in(-1,1)],30,40)],labels={'nakretka L':'nakrętka Tr8x8','Z_ramie_lewe':'ramię'})
A('11c','11_ramiona_Z',labels={'Z_ramie_lewe':'Z1','Z_ramie_prawe':'Z3','Z_ramie_tyl':'Z2','wozek Z L':'wózek MGN15H: M3x10 + 2 podkładki ×4'})
A('12a','12_sruby_Tr8',labels={'sruba Tr8 L':'śruba Tr8x8, 400 mm: od góry przez łożysko w nakrętkę','sprzeglo P':'sprzęgło 5/8'})
sx,sy=74.1,-436.9
C_('12b',(sx,sy,62),(0,1,0),(1,0,0),[(M['silnik Z L'][1],'#9aa3ab',''),(M['Z_silnik_lewy'][1],'#f3c9a4','///'),(cyl(5,24,sx,sy,40),'#555b62',''),(cat(cyl(23.2,12.5,sx,sy,51.5,5.1)),'#cfd6dc','xx'),(cat(cyl(23.2,12.5,sx,sy,64,8.1)),'#cfd6dc','xx'),(cyl(8,40,sx,sy,64),'#8fc1ea','||')],(-36,36,-34,36),labels=[((0,2),'tu śruba STOI na wale silnika'),((2,25),'śruba Tr8'),((1.5,-14),'wał silnika Ø5'),((9,8),'sprzęgło: górny wkręt na śrubie'),((9,-6),'dolny wkręt na wale'),((-15,-28),'silnik Z')],arrows=[((-28,32),(-28,14))])
# --- 13 nozki
ng,nd,nw=(step_mesh(f'nozki/{n}.step') for n in('nozka_gorna','nozka_dolna','nozka_wkladka_TPU')); c23=np.array([23,23,0])
A('13a',new=[],view=(-125,12,(23,23,42),200),extra={'w':(at(nw,np.eye(3),(3,3,-22)),'jig'),'d':(at(nd,[[1,0,0],[0,-1,0],[0,0,-1]],(0,46,16)),'new'),'s':(cat(cyl(5,45,23,23,40),cyl(8.5,5,23,23,-6+41)),'rest') ,'n1':(hexn(23,23,92),'rest'),'n2':(hexn(23,23,104),'rest')},labels={'w':'wkładka: guma 3 mm albo TPU, wklejona od spodu','d':'nozka_dolna','s':'M5x45 od spodu','n1':'nakrętka: blokuje śrubę w stopie','n2':'druga nakrętka: kontra'},compass=False,arrow=False,colors={'s':'#3a4048','n1':'#7d858d','n2':'#7d858d'})
A('13b','13_nozki',labels={'nozka_FL':'nozka_gorna (N), nakrętka M5 wciśnięta od spodu','stopa_FL':'stopa z kroku 13a: wkręć w nakrętkę'},screws=[('M5x16 + 2 podkładki ×4',[((-10+a,-520.1+b,-54),nZ) for a,b in((10,61),(10,40),(61,10),(40,10))],16,24)])
# --- 14-16
A('14a',new=[],rest=RLw,view=(-150,-28,(-5,-28,510),150),extra={f'n{i}':(hexn(p[0][0],p[0][1],485),'new') for i,p in enumerate(RLp)},labels={'n0':'4 nakrętki M5: wciśnij od spodu, zanim przykręcisz wsporniki','RL_wspornik_zewn':'RL Z','RL_wspornik_wewn':'RL W'},arrows=[((p[0][0],p[0][1],487),(p[0][0],p[0][1],503)) for p in RLp],arrow=False)
A('14b','14_RL_wsporniki',fine=('RL_wspornik_zewn','RL_wspornik_wewn'),labels={'RL_wspornik_zewn':'RL Z, od zewnątrz','RL_wspornik_wewn':'RL W, od środka'})
rrw=['RR_wspornik_zewn','RR_wspornik_wewn']
A('14c','14_RL_wsporniki',new=rrw,view=(35,24,(515,-25,505),230),move={'RR_wspornik_zewn':(60,0,0),'RR_wspornik_wewn':(-60,0,0)},fine=tuple(rrw),labels={'RR_wspornik_zewn':'RR Z, od zewnątrz','RR_wspornik_wewn':'RR W, od środka'})
A('15a',new=['silnik RL','kolo RL','kolnierz RL'],rest=['RL_sanie'],view=(-150,32,(-5,-45,550),200),move=(0,0,50),extra={f'n{i}':(at(hexn(0,0,0),[[1,0,0],[0,0,1],[0,-1,0]],(p[0][0],-62-10,p[0][2]-0)),'jig') for i,p in enumerate(RLn)} if 0 else {},screws=[('M3x12 + podkładka ×4, od dołu',[((-5.74+a*15.5,-41.15+b*15.5,523),nZ) for a in(-1,1) for b in(-1,1)],12,22,(5.5,3,3))],labels={'RL_sanie':'sanie RL; 2 nakrętki M5 naciągu wciśnij w gniazda','silnik RL':'silnik z kołem, wał w dół'},fine=('RL_sanie',))
A('15b_ok','15_sanie',screws=[],size=(800,900,230),labels={'RL_sanie':'strzałka na saniach patrzy do przodu'},mark='ok',fine=('RL_sanie',),view=(-140,42,(-5,-50,540),200))
def obr(k): m=M[k][1].copy(); c=[-5.74,-41.15,0]; m.apply_translation([-q for q in c]); m.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[0,0,1])); m.apply_translation(c); m.apply_translation([0,-75,0]); return m
def zle():
    f=step_mesh('parts_v2/RL_sanie.step',.03); old=M['RL_sanie']; M['RL_sanie']=(old[0],f); ex={k:(obr(k),'new') for k in RLs}; M['RL_sanie']=old
    fig('15b_zle','',[],(-140,42,(-5,-50,540),200),rest=hidF+szY+kat+RLw,extra=ex,labels={'RL_sanie':'strzałka do tyłu: nakrętki naciągu są po złej stronie'},mark='zle',size=(800,900,230),arrow=False)
FG['15b_zle']=zle
A('15c','15_sanie',move=(0,0,0),screws=[('1. blokada: M5x35 + podkładka ×4, od góry, luźno',RLp,35,45),('2. naciąg: M5x45 ×2, od tyłu, luźno',RLn,45,40)],view=(140,36,(-5,-25,545),240),labels={'RL_sanie':'sanie wsunięte do oporu, wskaźnik na 0'},fine=('RL_sanie','RL_wspornik_zewn'))
A('16a','16_krancowki',new=grp('Krancowki'),view=(-60,30,(35,-60,500),170),rest=no(rama,'Profile2020_027','Profile2020_029')+szY+RLw,labels={'uchwyt_krancowek_XY':'uchwyt XY na boku lewego profilu Y: M5x14 + 2 podkładki ×2','przelacznik_X':'krańcówka X: M2,5x16 ×2','przelacznik_Y':'krańcówka Y: M2,5x16 ×2'})
A('16b','16_krancowki',new=sel('zderzak_tyl','prowadnica'),view=(-60,38,(200,-40,560),520),rest=no(rama,'Profile2020_027','Profile2020_029')+szY+RLw+RRw,labels={'zderzak_tyl_TPU_1':'zderzak_tyl_TPU ×4: przyklej przy tylnych wspornikach','prowadnica_wiazki_PTFE':'prowadnica wiązki: M5x12 + 1 podkładka ×2'})
# --- 17-18 stol
FB=291.6; P1=np.array([114.2,-426.5]); Q1=(114.2,-408.5); rs=sel('rama stolu'); nz_=sel('naroznik'); kul=sel('Z_kula'); ku=sel('kula L','kula P','kula T'); ko=sel('kolki'); ra=sel('Z_ramie')
def szp(x,y,sz=0,rod_=1): return {'pr'+str(x):(cyl(5,60,x,y,236.1),'new'),'po1'+str(x):(cyl(10,1,x,y,FB-8.5,5.3),'jig'),'na1'+str(x):(hexn(x,y,FB-12.5),'jig'),'sp'+str(x):(spring(x,y,243.8-sz,260.8-sz,10,1.2,6),'new'),'po2'+str(x):(cyl(10,1,x,y,242.8-sz,5.3),'jig'),'na2'+str(x):(hexn(x,y,237.8-sz,5),'jig')}
kP=np.array([[*Q1],[395.9,-408.5],[272.15,-146.5]]); arrow_k=lambda: None
def rowki():       # 3 rowki V z gory: kierunki rozszerzania
    CEN=np.array([254.18,-333.2]); ar=[]
    for q in((114.2,-426.5),(395.9,-426.5),(254.15,-146.5)): q=np.array(q); d=(q-CEN)/np.hypot(*(q-CEN)); ar+= [((*(q+d*14),300),(*(q+d*58),300))]
    fig('17a','',ku,(-90,58,(255,-300,280),430),rest=ko+ra,labels={'kula L':'kula lewa w rowku Z1','kula P':'kula prawa w rowku Z3','kula T':'kula tylna w rowku Z2',(254,-333,280):'wszystkie rowki celują w ten punkt: środek stołu zostaje na miejscu'},arrows=ar,arrow=False,colors={**{k:'#3f474e' for k in ko},**{k:'#c3c9ce' for k in ra}})
FG['17a']=rowki
d1=np.array([.832,.555,0]); n1_=np.array([-.555,.832,0])
C_('17b',(114.2,-426.5,283),d1,n1_,[(M['Z_ramie_lewe'][1],'#dfe3e7','///'),(M['kolki L'][1],'#555b62',''),(M['Z_kula_lewa'][1],'#f3c9a4','\\\\\\'),(M['rama stolu Body038'][1],'#cfd6dc','xx'),(M['kula L'][1],'#8fc1ea','')],(-22,22,-16,20),labels=[((0,-3),'kula Ø10, wklejona w Z_kula'),((-5.3,-7),'kołek Ø5 wklejony w ramię'),((5.3,-7),'drugi kołek: kula dotyka obu'),((-8,4),'Z_kula'),((9,14),'rama stołu'),((-9,-12),'ramię Z'),((0,-13.5),'puste gniazdo po magnesie: nic tu nie wkładaj')])
A('17c',new=nz_,view=(-125,40,(254,-287,300),470),rest=rs,move={},screws=[('M5x12 + podkładka ×8, po 2 na narożnik',[((124.3+44-10,-416.4+7,300),Y),((124.3+7,-416.4+34,300),X)],12,20)],labels={'naroznik 0':'Z_naroznik_stolu ×4, w każdym rogu od środka','rama stolu Body038':'4 profile: rama 300 × 300 mm'},dims=[((104.2,-436.6,313),(404.2,-136.6,313),'424,3')],arrow=False)
fl=lambda m: at(m,[[1,0,0],[0,1,0],[0,0,1]],(0,0,0)); wk=at(PRZ('wzorzec_kuli_123.0'),np.eye(3),(104.14,-156.55,283.55))
A('17d',new=kul,view=(-60,-32,(254,-290,290),470),rest=rs+nz_,extra={'g':(wk,'jig')}|{k:(M[k][1],'new') for k in ku},labels={'Z_kula_lewa':'Z_kula_lewa: równo z rogiem ramy','Z_kula_prawa':'Z_kula_prawa: równo z rogiem ramy','g':'wzorzec_kuli_123.0: od boku ramy do Z_kula_tyl','Z_kula_tyl':'Z_kula_tyl na środku tylnego profilu'},arrow=False,lens=[((114.2,-426.5,283),56,'PG')])
C_('17e',(114.2,-415,290),(1,0,0),(0,-1,0),[(M['Z_kula_lewa'][1],'#f3c9a4','\\\\\\'),(M['rama stolu Body038'][1],'#cfd6dc','xx'),(M['rama stolu Body041'][1],'#cfd6dc',''),(M['kula L'][1],'#8fc1ea',''),(cyl(5,60,*Q1,236.1),'#555b62',''),(cyl(10,1,*Q1,FB-8.5,5.3),'#777d84',''),(hexn(*Q1,FB-12.5),'#777d84','')],(-26,30,-32,24),labels=[((11.5,-7),'kula'),((-6.5,-25),'szpilka M5, 65 mm'),((-2.5,-9.3),'nakrętka M5: dokręca Z_kula do profilu'),((-3.8,-6.4),'podkładka'),((3,-2),'Z_kula'),((16,10),'przedni profil ramy stołu')])
A('17f','17_stol',new=[k for k in st0 if k not in('stol',)],move=(0,0,95),labels={'rama stolu Body038':'opuść ramę prosto w dół na 3 kule','Z_kula_lewa':'szpilki przechodzą przez otwory w ramionach','Z_ramie_lewe':'ramiona na tej samej wysokości'},extra={k:(tr(v[0],(0,0,95)),v[1]) for i in range(3) for k,v in szp(*kP[i]).items() if k[:2] in('pr','na') and 'na2' not in k})
C_('17g',(114.2,-415,268),(1,0,0),(0,-1,0),[(M['Z_ramie_lewe'][1],'#dfe3e7','///'),(M['Z_kula_lewa'][1],'#f3c9a4','\\\\\\'),(M['rama stolu Body038'][1],'#cfd6dc','xx'),(M['kula L'][1],'#8fc1ea',''),(M['kolki L'][1],'#555b62','')]+[(m,c,'') for (k,(m,_)),c in zip(szp(*Q1).items(),['#555b62','#777d84','#777d84','#c0392b','#777d84','#777d84'])],(-34,36,-36,36),labels=[((-9.5,-14),'sprężyna ściśnięta siłą 40 N'),((-8,-24.7),'podkładka'),((-7,-27.5),'nakrętka samohamowna: nią ustawiasz długość'),((14,-2),'ramię Z'),((11.5,13.5),'kula leży na kołkach'),((14,33),'rama stołu')],dims=[((-17,-24.2),(-17,-7.2),'L')])
hx_=(134.4,-406.4); hs_=[(134.4,-406.4),(374,-406.4),(134.4,-166.6),(374,-166.6)]
tu_=step_mesh('dodatki/tulejka_stolu.step')
C_('17h_ok',(134.4,-406.4,312),(0,1,0),(1,0,0),[(M['naroznik 0'][1],'#f3c9a4','///'),(tr(M['stol'][1],(-.5,.1,0)),'#f3cf6b','xx'),(cat(cyl(3,30,*hx_,298.5),),'#555b62',''),(cyl(5.5,1.6,*hx_,328),'#555b62',''),(at(tu_,np.eye(3),(*hx_,305.1)),'#8fc1ea',''),(spring(*hx_,311.2,324.8,8,1.1,5),'#c0392b',''),(hexn(*hx_,299.5,3,5.5),'#777d84','')],(-14,24,-18,20),labels=[((9,14.4),'płyta grzewcza'),((-4,6),'sprężyna'),((1.9,-4),'tulejka_stolu: śruba bez luzu'),((9,-4),'Z_naroznik_stolu'),((1,-11),'nakrętka M3 od dołu')],size=(800,900,230))
C_('17h_ruch',(134.4,-406.4,312),(0,1,0),(1,0,0),[(M['naroznik 0'][1],'#f3c9a4','///'),(tr(M['stol'][1],(-.5,.1,0)),'#f3cf6b','xx'),(cat(cyl(3,30,*hx_,298.5),),'#555b62',''),(cyl(5.5,1.6,*hx_,328),'#555b62',''),(spring(*hx_,311.2,324.8,8,1.1,5),'#c0392b',''),(hexn(*hx_,299.5,3,5.5),'#777d84','')],(-14,24,-18,20),labels=[((9,14.4),'płyta grzewcza'),((-4,6),'sprężyna'),((2,-4),'otwór Ø5: ok. 1 mm luzu na rozszerzanie'),((9,-4),'Z_naroznik_stolu')],size=(800,900,230))
ex={}
for q in hs_: ex[f'sp{q}']=(spring(*q,340,354,8,1.1,5),'jig'); ex[f'sr{q}']=(cat(cyl(3,25,*q,392),cyl(5.5,2,*q,417)),'rest')
ex['tu']=(at(tu_,np.eye(3),(*hx_,322)),'jig')
A('17i',new=['stol'],view=(-125,26,(254,-287,340),480),rest=rs+nz_,move=(0,0,45),extra=ex,colors={**{k:'#3a4048' for k in ex if k[:2]=='sr'},'stol':'#f3cf6b'},labels={'stol':'płyta grzewcza 310 × 310','tu':'tulejka_stolu tylko tu: lewy przedni róg','sp'+str(hs_[1]):'4 sprężyny między ramą a płytą','sr'+str(hs_[1]):'4 śruby M3'},arrow=False)
def stos_stolu():       # rozstrzelony stos od ramienia do plyty
    U={'kolki L':20,'kula L':42,'Z_kula_lewa':62,'rama stolu Body038':95,'rama stolu Body041':95,'naroznik 0':95,'stol':150}; E={}
    for k,(m,r_) in szp(*Q1).items(): E[k]=(tr(m,(0,0,{'pr':-70,'po1':30,'na1':12,'sp':-85,'po2':-95,'na2':-105}[k[:3] if k[:2] in('po','na') else k[:2]])),'jig' if k[:2]!='sp' else 'new')
    E['tu']=(at(tu_,np.eye(3),(*hx_,435)),'jig'); E['ss']=(spring(*hx_,447,461,8,1.1,5),'new')
    kk=lambda p: [q for q in E if q.startswith(p)][0]
    fig('17z','',[],(-62,16,(150,-400,305),370),rest=['Z_ramie_lewe'],extra={**{k:(tr(M[k][1],(0,0,v)),'new' if k in('Z_kula_lewa','naroznik 0') else 'rest') for k,v in U.items()},**E},colors={'stol':'#f3cf6b','kula L':'#5aa9e6','kolki L':'#555b62'},labels={'stol':'9. płyta grzewcza','ss':'8. sprężyna płyty','tu':'7. tulejka (tylko lewy przód)','naroznik 0':'6. narożnik ramy stołu','rama stolu Body038':'5. rama stołu','Z_kula_lewa':'4. Z_kula','kula L':'3. kula Ø10','kolki L':'2. dwa kołki Ø5×20','Z_ramie_lewe':'1. ramię Z',kk('sp'):'sprężyna docisku',kk('pr'):'szpilka M5, 65 mm',kk('na2'):'nakrętka samohamowna'},arrow=False,xray=False,size=(1160,1360,290))
FG['17z']=stos_stolu
A('18a','18_docisk',new=['Z_kula_lewa','kula L'],view=(-60,-10,(112,-415,268),120),extra=szp(*Q1),labels={'sp'+str(Q1[0]):'sprężyna Ø10×25','na2'+str(Q1[0]):'nakrętka samohamowna M5','Z_ramie_lewe':'ramię Z1','Z_kula_lewa':'Z_kula_lewa'},rest=['Z_ramie_lewe','kolki L','rama stolu Body038','rama stolu Body041','naroznik 0'])
# --- 19-25
A('19a',new=['docisk_lewy','docisk_prawy'],rest=['plyta glowicy','belka karbonowa','szyna X','wozek X'],view=(-120,20,(256,-255,525),150),move=(0,-40,0),labels={'docisk_lewy':'docisk_lewy: M3x8 z łbem kulistym ×4','docisk_prawy':'docisk_prawy: tak samo','plyta glowicy':'płyta głowicy'},xray=True)
A('19b','19_glowica')
pL=[k for k in pl if any(q in k for q in('_L_','_P_'))]
A('20a','20_plaskowniki',new=[k for k in pl if '_T' not in k])
A('20b','20_plaskowniki',new=[k for k in pl if '_T' in k],view=(65,20,(255,-100,270),860),labels={'plaskownik_T':'tylny: od lewego słupka na dole do prawego u góry','leb_T_0':'M5x12 + 4 podkładki','leb_T_510':'rogi zetnij równo z krawędzią słupka'})
A('21','21_petla_stolu')
A('22a','22_elektronika_uchwyty',new=['dy24','dy48']+[k for k in pl if '_T' in k],rest=rama,move={'plaskownik_T':(0,60,0)},labels={'dy24':'1. zasilacz_dystans_20 ×2 na środkowym słupku','plaskownik_T':'2. potem tylny płaskownik'})
A('22b','22_elektronika_uchwyty',new=[k for k in el1 if k[:2]!='dy'],rest=rama+[k for k in pl if '_T' in k]+['dy24','dy48'],labels={k:v for k,v in OLD['22_elektronika_uchwyty'][1]['labels'].items() if k!='dy24'})
A('23','23_elektronika')
lb=OLD['24_paski'][1]['labels']
A('24a','24_paski',extra={k:v for k,v in bx.items() if k[0]=='A'},labels={'kolo RL':'2. koło RL','t022':'3. rolka T22','kolo FR':'4. koło FR','rolka gantry Body186':'1. tylna lewa rolka gantry (G1): grzbiet paska','rolka gantry Body188':'5. przednia prawa rolka gantry (G4): zęby','A pasek X 1':'początek i koniec: zacisk głowicy'})
A('24b','24_paski',extra={k:(v[0],'new') for k,v in bx.items() if k[0]=='B'},labels={'kolo RR':'2. koło RR','t023':'3. rolka T23','kolo FL':'4. koło FL','rolka gantry Body183':'1. tylna prawa rolka gantry (G3): grzbiet paska','rolka gantry Body189':'5. przednia lewa rolka gantry (G2): zęby','B pasek X 2':'początek i koniec: zacisk głowicy'})
def pas(sg):  # pasek X z zebami; sg=-1 zeby do przodu (GT2: grzbiet 0,63, zab 0,75, skok 2)
    m=[bxm(212,-254.4,510,240.5,-253.77,519.6)]; y=(-255.15,-254.4) if sg<0 else (-253.77,-253.02)
    return m+[bxm(x-.5,y[0],510,x+.5,y[1],519.6) for x in np.arange(213.2,240,2)]
for nm,sg,l in(('24c_ok',-1,'zęby do przodu, w rowkach docisku'),('24c_zle',1,'grzbiet w rowkach: pasek się wyślizgnie')):
    C_(nm,(232,-254,518.6),(0,0,1),(1,0,0),[(M['docisk_lewy'][1],'#f3c9a4','///'),(M['plyta glowicy'][1],'#dfe3e7',''),(M['klin_0_522'][1],'#8fc1ea','\\\\\\')]+[(q,'#3a4048','') for q in pas(sg)],(-15,15,-8,14),labels=[((-14.2,.9 if sg<0 else .3),l),((3,-2.8),'docisk_lewy, od przodu'),((3,2.6),'klin_paska, od tyłu'),((-1,11),'płyta głowicy')],size=(800,700,230))
# nakretka T
prf=M['Profile2020_6 Body008'][1]
def tn(rot):
    m=cat(bxm(-5.3,-2.8,-3.2,5.3,2.8,0),bxm(-2.8,-2.8,0,2.8,2.8,1.2)); return at(m,rz(90 if rot else 0),(255,-510,18))
for nm,rot,l,mk_ in(('00t_ok',True,'nakrętka obrócona w poprzek rowka: trzyma','ok'),('00t_zle',False,'nakrętka wzdłuż rowka: wypadnie','zle')):
    A(nm,new=[],view=(-68,42,(255,-510,16),46),rest=['Profile2020_6 Body008'],extra={'t':(tn(rot),'new')},labels={'t':l},mark=mk_,size=(800,560,230),compass=False,arrow=False)
C_('00t_przekroj',(255,-510,16),(1,0,0),(0,-1,0),[(prf,'#cfd6dc','xx'),(bxm(250,-520+4.7,20,260,-500-4.7+0,26),'#f3c9a4','///'),(cyl(10,1,255,-510,26,5.3),'#777d84',''),(cat(cyl(5,12+0,255,-510,15.2),cyl(8.5,5,255,-510,27.2)),'#555b62',''),(bxm(252,-515.3,13.6,258,-504.7,17),'#8fc1ea','')],(-14,14,-12,18),labels=[((3,7),'część z wydruku'),((-4,10.6),'podkładka'),((-4.5,-1),'nakrętka T'),((8,-4),'profil 2020')],dims=[((7.5,-.8),(7.5,4),'4,5–5,2')],size=(800,700,230))
A('S2_podzialka','S2_podzialka',labels={'RL_sanie':'rowek na saniach = wskaźnik',(-52.2,-34,523.5):'kreski co 1 mm: 0, 2, 4, 6, 8 u góry; 1, 3, 5, 7 niżej'})
for n in('S1_naciag','S3_klin_paska','S4_rolka_T23','S5_silnik_FR','S6_plyta_wentylatorow'): A(n,n)
FG['S1b']=lambda: przekroj('S1b',(-5.74-31.9,-25,538),(1,0,0),(0,-1,0),[(M['RL_wspornik_zewn'][1],'#dfe3e7','///'),(M['RL_sanie'][1],'#f3c9a4','\\\\\\'),(cat(at(cyl(5,45,0,0,0),[[1,0,0],[0,0,1],[0,-1,0]],(-37.64,-44.4,538.92)),at(cyl(8.5,5,0,0,0),[[1,0,0],[0,0,1],[0,-1,0]],(-37.64,.6,538.92))),'#555b62',''),(at(hexn(0,0,0),[[1,0,0],[0,0,1],[0,-1,0]],(-37.64,-36.5,538.92)),'#777d84','')],(-38,42,-42,26),labels=[((-27,1),'śruba naciągu M5x45, łeb z tyłu'),((25,1),'sanie jadą do tyłu, gdy dokręcasz'),((-18,-20),'wspornik stoi'),((9.8,-1.5),'nakrętka M5 w gnieździe sań')])
if __name__=='__main__':
    import traceback
    for n,f in FG.items():
        if len(sys.argv)<2 or any(n.startswith(q) for q in sys.argv[1:]):
            try: f()
            except Exception: print('WYJATEK',n); traceback.print_exc()
