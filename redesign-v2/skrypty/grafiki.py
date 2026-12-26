# Grafiki do instrukcji, liczone z finalnego modelu CAD (cache/final_mesh.json). .venv-cad/Scripts/python.exe grafiki.py [nr ...]
# Nowa czesc: pomaranczowa i kreskowana (czytelna w druku cz-b), reszta szara, czesc zaslonieta przeswituje.
import json,math,os,sys,numpy as np,trimesh,pyrender,matplotlib
from PIL import Image,ImageDraw,ImageFont
sys.stdout.reconfigure(encoding='utf-8')
O='instrukcja'; os.makedirs(O,exist_ok=True); T=json.load(open('cache/final_mesh.json')); J=json.load(open('cache/jigs_mesh.json'))
FD=os.path.join(os.path.dirname(matplotlib.__file__),'mpl-data/fonts/ttf/'); F=lambda s,b=0: ImageFont.truetype(FD+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
M={}
for k,(v,f) in T.items():
    if f: M[k.split('|',1)[1].replace('NEW ','')]=(k.split('|')[0],trimesh.Trimesh(v,f,process=False))
def sel(*p): return [k for k in M if any(k.startswith(q) for q in p)]
def grp(*g): return [k for k in M if M[k][0] in g]
def tr(m,t): m=m.copy(); m.apply_translation(t); return m
def jig(n,R=None,t=(0,0,0)):
    m=trimesh.Trimesh(*J[n],process=False); A=np.eye(4)
    if R is not None: A[:3,:3]=R
    A[:3,3]=t; m.apply_transform(A)
    if R is not None and np.linalg.det(np.array(R))<0: m.invert()
    return m
def rz(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return [[c,-s,0],[s,c,0],[0,0,1]]
def screw(p,d,L,off=0,D=8.5,H=5,ds=5):     # p: pod lbem, d: kierunek od czesci na zewnatrz
    p=np.array(p,float); d=np.array(d,float); A=trimesh.geometry.align_vectors([0,0,1],d)
    h=trimesh.creation.cylinder(D/2,H,sections=24); h.apply_translation([0,0,H/2]); s=trimesh.creation.cylinder(ds/2,L,sections=16); s.apply_translation([0,0,-L/2]); hx=trimesh.creation.cylinder(2.2,.4,sections=6); hx.apply_translation([0,0,H])
    m=trimesh.util.concatenate([h,s]); m.apply_transform(A); m.apply_translation(p+d*off); return m
W0,H0,MX=1100,1000,270        # rysunek i marginesy na opisy
RR=pyrender.OffscreenRenderer(W0,H0)
def mat(c): return pyrender.MetallicRoughnessMaterial(baseColorFactor=[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)]+[1],metallicFactor=.05,roughnessFactor=.85,doubleSided=True)
def fig(name,title,new,view,rest=(),move=(0,0,0),screws=(),labels={},extra={},colors={},arrow=True,note='',hatch=True,arrows=(),xray=True,texts=(),rev=False,fine=()):
    """new/rest: nazwy czesci; view=(az,el,cel,szer); screws=[(tekst,[(p,d),..],L,odsuniecie,fiL?)]; extra={nazwa:(siatka,'new'|'jig'|'rest')}"""
    az,el,tgt,w=view; a,e=math.radians(az),math.radians(el); d=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)])
    up=np.array([0,0,1.]) if abs(el)<89 else np.array([0,1.,0]); x=np.cross(up,d); x/=np.linalg.norm(x); y=np.cross(d,x); tgt=np.array(tgt,float); sc=W0/w
    px=lambda p: np.array([W0/2+np.dot(np.array(p)-tgt,x)*sc,H0/2-np.dot(np.array(p)-tgt,y)*sc])
    P=np.eye(4); P[:3,0]=x; P[:3,1]=y; P[:3,2]=d; P[:3,3]=tgt+d*2500
    keep=dict(M)
    for k in fine:           # drobna siatka prosto z pliku STEP (podzialka, kody)
        import cadquery as cq
        v,f=cq.importers.importStep(f'parts_v2/{k}.step').val().tessellate(.03,.2); M[k]=(M[k][0],trimesh.Trimesh([q.toTuple() for q in v],f,process=False))
    items=[]                     # (klucz,siatka,rodzaj,kolor)
    mv=lambda k: np.array(move[k] if isinstance(move,dict) and k in move else (0,0,0) if isinstance(move,dict) else move,float)
    for k in rest:
        if k not in new: items.append((k,M[k][1],'rest',colors.get(k,'#d3d7db')))
    for k in new: items.append((k,tr(M[k][1],mv(k)),'new',colors.get(k,'#f0852b')))
    for k,(m,r) in extra.items(): items.append((k,m,r,colors.get(k,{'new':'#f0852b','jig':'#5aa9e6','rest':'#d3d7db'}[r])))
    lead=[]
    for i,s in enumerate(screws):
        t,pts,L,off=s[:4]; D,H,ds=s[4] if len(s)>4 else(8.5,5,5)
        for j,(p,q) in enumerate(pts): items.append((f'#{i}_{j}',screw(p,q,L,off,D,H,ds),'screw','#2b2f36')); lead.append((np.array(p,float),np.array(p,float)+np.array(q,float)*(off-L)))
    def scene(L):
        s=pyrender.Scene(bg_color=[255,255,255,255],ambient_light=[.42]*3); nm={}
        for i,(k,m,r,c) in enumerate(L):
            n=s.add(pyrender.Mesh.from_trimesh(m,smooth=False,material=mat(c))); nm[n]=((i+1)%256,(i+1)//256,0)
        s.add(pyrender.OrthographicCamera(xmag=w/2,ymag=w/2*H0/W0,znear=1,zfar=6000),pose=P)
        for da,de,I in((25,20,2.3),(-50,35,1.5),(150,40,.6)):
            a2,e2=a+math.radians(da),min(e+math.radians(de),1.5); q=np.array([math.cos(e2)*math.cos(a2),math.cos(e2)*math.sin(a2),math.sin(e2)]); B=np.eye(4); xx=np.cross([0,0,1.],q); xx/=np.linalg.norm(xx); B[:3,0]=xx; B[:3,1]=np.cross(q,xx); B[:3,2]=q; s.add(pyrender.DirectionalLight(intensity=I),pose=B)
        im,z=RR.render(s); sg,_=RR.render(s,flags=pyrender.RenderFlags.SEG,seg_node_map=nm); sg=sg[...,0].astype(int)+256*sg[...,1].astype(int); return im.astype(float),np.where(z>0,(6001-12000/np.maximum(z.astype(float),1e-6)+6001)/2,6000.),sg      # pyrender liczy glebokosc jak dla perspektywy
    kinds=np.array([0]+[{'rest':1,'new':2,'jig':3,'screw':4}[i[2]] for i in items])
    def edges(z,sg):
        E=np.zeros_like(sg,bool); E[:,1:]|=sg[:,1:]!=sg[:,:-1]; E[1:]|=sg[1:]!=sg[:-1]
        lx=np.abs(np.roll(z,1,1)+np.roll(z,-1,1)-2*z); ly=np.abs(np.roll(z,1,0)+np.roll(z,-1,0)-2*z); G=(np.maximum(lx,ly)>1.1/sc)&(sg>0); G[[0,-1]]=0; G[:,[0,-1]]=0; return E,G
    yy,xx=np.mgrid[0:H0,0:W0]; stripe=((xx+yy)%16)<3; stripe2=((xx-yy)%16)<3
    def deco(im,z,sg):
        K=kinds[sg]
        if hatch: im[(K==2)&stripe]*=.72
        im[(K==3)&stripe2]*=.7
        E,G=edges(z,sg); im[G]*=.5; im[E]=im[E]*.12
        N=np.isin(K,(2,3)); B=N&~(np.roll(N,2,0)&np.roll(N,-2,0)&np.roll(N,2,1)&np.roll(N,-2,1)); im[B]=[20,20,20]; return im,K
    im,z,sg=scene(items); im,K=deco(im,z,sg); vis=sg.copy()
    if xray and any(i[2]!='rest' for i in items):
        idx=[i for i,t in enumerate(items) if t[2]!='rest']; im2,z2,sg2=scene([items[i] for i in idx]); mp=np.array([0]+[i+1 for i in idx]); sg2=mp[sg2]; im2,_=deco(im2,z2,sg2); hid=(sg2>0)&(K==1); im[hid]=im[hid]*.55+im2[hid]*.45; vis=np.where(hid,sg2,vis)
    C=Image.new('RGB',(W0+2*MX,H0+70),'white'); C.paste(Image.fromarray(np.clip(im,0,255).astype('uint8')),(MX,70)); D=ImageDraw.Draw(C); D.rectangle([0,0,W0+2*MX,58],fill='#1f2933'); D.text((18,11),title,font=F(31,1),fill='white')
    off=np.array([MX,70]); q2=lambda p: tuple(px(p)+off)
    for p,s in lead:
        A,B=np.array(q2(p)),np.array(q2(s)); n=max(int(np.hypot(*(B-A))/9),1)
        for i in range(0,n,2): D.line([tuple(A+(B-A)*i/n),tuple(A+(B-A)*(i+1)/n)],fill='#111',width=2)
    def arr(A,B,w=9):
        A,B=np.array(A,float),np.array(B,float); L=np.hypot(*(B-A));
        if L<25: return
        u=(B-A)/L; n=np.array([-u[1],u[0]]); h=min(32,L*.5)
        for ww,c in((w+7,'white'),(w,'#111')):
            g=(ww-w)/2; D.line([tuple(A),tuple(B-u*h*.8)],fill=c,width=int(ww)); D.polygon([tuple(B+u*g*1.5),tuple(B-u*(h+g)+n*(h*.55+g*1.4)),tuple(B-u*(h+g)-n*(h*.55+g*1.4))],fill=c)
    if arrow:
        G={}
        for k in new:
            m=mv(k)
            if np.linalg.norm(m)>1: G.setdefault(tuple(m),[]).append(k)
        for m,ks in G.items():
            v=np.concatenate([M[k][1].vertices for k in ks]); c=(v.min(0)+v.max(0))/2; a_=np.array(q2(c+np.array(m))); b_=np.array(q2(c)); A1=a_+(b_-a_)*1.0 if np.hypot(*(b_-a_))>70 else a_+(b_-a_)/max(np.hypot(*(b_-a_)),1)*70; arr(*((A1,a_) if rev else (a_,A1)))
    for p0,p1 in arrows: arr(q2(p0),q2(p1))
    # opisy: numerowane kolka w miejscu czesci, tekst na marginesie
    pts=[]; nk={i[0]:n+1 for n,i in enumerate(items)}
    L=list(labels.items())+[(f'#{i}',s[0]) for i,s in enumerate(screws) if s[0]]
    for k,t in L:
        if isinstance(k,tuple): c=np.array(q2(k)); pts.append([c,t]); continue
        ids=[n for q,n in nk.items() if (q.startswith(k+'_') if k[0]=='#' else q.startswith(k))]; m=np.isin(vis,ids); ys,xs=np.nonzero(m)
        if not len(ys): print('  NIEWIDOCZNE',name,k); continue
        i=np.argmin((xs-np.median(xs))**2+(ys-np.median(ys))**2); pts.append([np.array([xs[i],ys[i]])+off,t])
    left=sorted([p for p in pts if p[0][0]<MX+W0/2],key=lambda p:p[0][1]); right=sorted([p for p in pts if p[0][0]>=MX+W0/2],key=lambda p:p[0][1])
    while len(left)>len(right)+2: i=max(range(len(left)),key=lambda i:left[i][0][0]); right.append(left.pop(i)); right.sort(key=lambda p:p[0][1])
    while len(right)>len(left)+2: i=min(range(len(right)),key=lambda i:right[i][0][0]); left.append(right.pop(i)); left.sort(key=lambda p:p[0][1])
    f=F(23); n=0
    def wrap(t,wd):
        out=[]
        for ln in t.split('\n'):
            c=''
            for w_ in ln.split(' '):
                if D.textlength(c+' '+w_,font=f)>wd and c: out.append(c); c=w_
                else: c=(c+' '+w_).strip()
            out.append(c)
        return out
    for S,sd in((left,0),(right,1)):
        if not S: continue
        B=[wrap(t,MX-22) for _,t in S]; hs=[28*len(b)+16 for b in B]; ys=[]; y0=80
        for (c,_),h in zip(S,hs): y_=max(y0,c[1]-h/2); ys.append(y_); y0=y_+h+10
        ov=max(0,y0-(H0+62));
        for i in range(len(ys)-1,-1,-1):
            lim=(H0+62 if i==len(ys)-1 else ys[i+1]-10)-hs[i]; ys[i]=min(ys[i],lim)
        for (c,_),b,h,y_ in zip(S,B,hs,ys):
            x0=6 if sd==0 else MX+W0+6; x1=x0+MX-12; e_=(x1,y_+h/2) if sd==0 else(x0,y_+h/2)
            D.line([e_,tuple(c)],fill='white',width=7); D.line([e_,tuple(c)],fill='#111',width=3); D.ellipse([c[0]-7,c[1]-7,c[0]+7,c[1]+7],fill='white',outline='#111',width=3)
            D.rectangle([x0,y_,x1,y_+h],fill='#fffbe9',outline='#111',width=2)
            for i,ln in enumerate(b): D.text((x0+8,y_+6+28*i),ln,font=f,fill='#111')
    for p,t in texts: c=q2(p); f2=F(24,1); w_=D.textlength(t,font=f2); D.rectangle([c[0]-w_/2-6,c[1]-17,c[0]+w_/2+6,c[1]+17],fill='white',outline='#111',width=2); D.text((c[0]-w_/2,c[1]-15),t,font=f2,fill='#111')
    if note: f3=F(24,1); w_=D.textlength(note,font=f3); D.rectangle([MX+12,H0+22,MX+30+w_,H0+62],fill='white',outline='#111',width=2); D.text((MX+21,H0+27),note,font=f3,fill='#111')
    M.clear(); M.update(keep)
    C.quantize(200,dither=0).save(f'{O}/{name}.png',optimize=True); print(name,os.path.getsize(f'{O}/{name}.png')//1024,'KB'); sys.stdout.flush()
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); nX,nY,nZ=(-1,0,0),(0,-1,0),(0,0,-1)
top=['Profile2020_027 Body158','Profile2020_028 Body159','Profile2020_029 Body160','Profile2020_030 Body161']; rama=grp('Rama'); rb=[k for k in rama if k not in top]; kat=grp('Katowniki')
szY=['szyna L','szyna P']; szZ=['szyna Z L','szyna Z P','szyna Z T']; silZ=['Z_silnik_lewy','Z_silnik_prawy','Z_silnik_tyl','silnik Z L','silnik Z P','silnik Z T']
gan=grp('Ruch Y'); FLs=['FL_mocowanie','silnik FL','kolo FL','kolnierz FL','sruby M3 FL']; FRs=['silnik FR','kolo FR','kolnierz FR']; loz=sel('Z_lozysko','lozysko'); ram=sel('Z_ramie','wozek Z','nakretka','kolki'); tr8=sel('sruba Tr8','sprzeglo'); noz=sel('nozka_','stopa_')
RLs=['RL_sanie','silnik RL','kolo RL','kolnierz RL','sruby M3 RL']; RRs=[k.replace('RL','RR') for k in RLs]; RLw=['RL_wspornik_zewn','RL_wspornik_wewn']; RRw=['RR_wspornik_zewn','RR_wspornik_wewn']; kr=grp('Krancowki')+sel('zderzak','prowadnica'); st=[k for k in grp('Ruch Z') if k not in ram]; gl=grp('Ruch XY'); pas=sel('pasek dol','pasek gora','pasek RL','pasek RR','pasek FL','pasek FR'); pl=grp('Plaskowniki'); ele=grp('Elektronika','Elektronika wzory'); kab=grp('Kable')
gan0=[k for k in gan if not k.startswith('pasek')]
B1=rama+kat+szY; B2=B1+szZ; B3=B2+silZ; B4=B3+gan0; B5=B4+FLs+['t022_blok','t022']; B6=B5+['FR_mocowanie','t023_blok','t023']+FRs+['sruby M3 FR']; B7=B6+loz+ram+tr8+noz; B8=B7+RLw+RLs+RRw+RRs+kr; B9=B8+st+gl; ALL=B9+pl+ele+kab+pas
no=lambda L,*x: [k for k in L if not any(k.startswith(q) for q in x)]
S=[]
def step(*a,**k): S.append((a,k))
C0=(255,-255,300)
cor=lambda sx,sy,sz,p: jig('narozny_3x90',[[sx,0,0],[0,sy,0],[0,0,sz]],p)
bot=[k for k in rama if M[k][1].bounds[1][2]<25]; post=[k for k in rama if M[k][1].bounds[1][2]>400 and M[k][1].bounds[0][2]<5]
step('01_rama_dol','1. Dolny pierścień i słupki: narożniki narozny_3x90',bot+post,(-125,28,(255,-255,275),1000),extra={'j0':(cor(1,1,1,(-10,-520,0)),'jig'),'j1':(cor(-1,1,1,(520,-520,0)),'jig'),'j2':(cor(1,-1,1,(-10,10,0)),'jig'),'j3':(cor(-1,-1,1,(520,10,0)),'jig')},colors={k:'#d3d7db' for k in rama},labels={'j0':'narozny_3x90, 4 szt., od zewnątrz','Profile2020_9 Body004':'słupek 620 mm','Profile2020_6 Body008':'profil 490 mm',(255,-255,10):'przekątne 749,5 mm, różnica najwyżej 0,5 mm','Profile2020_014':'słupek środkowy 500 mm: razem z tylnym profilem (krok 2)'},hatch=False,note='Śruby M5 + nakrętki T, klucz 4 mm')
hx=lambda x,s: jig('wysokosc_X_100.00',rz(-90 if s>0 else 90),(x,-510.1,500))
step('02_wzorce_wysokosci','2. Wysokość profili środkowych: wzorce 100,00 i 118,50 mm',rama,(-125,18,(255,-255,480),760),extra={'a0':(hx(10,1),'jig'),'a1':(hx(500,-1),'jig'),'b0':(jig('wysokosc_Y_118.50',None,(0,-500,481.5)),'jig'),'b1':(jig('wysokosc_Y_118.50',None,(510.1,-500,481.5)),'jig')},colors={k:'#d3d7db' for k in rama},labels={'a1':'wysokosc_X_100.00: przód i tył','b0':'wysokosc_Y_118.50: lewy i prawy','Profile2020_2 Body013':'góra profilu 500 mm od dołu ramy','Profile2020_5 Body009':'góra profilu 481,5 mm od dołu ramy'},hatch=False,note='Wzorzec między górnym a środkowym profilem, przy obu słupkach')
sd=lambda x,y: jig('siodlo_szyny',None,(x,y,481.5)); A_=jig('rozstaw_szyn_A',None,(0,-300,489.6)); B_=jig('rozstaw_szyn_B',rz(180),(510.1,-270,489.6))
step('03_szyny_Y','3. Szyny Y na górze profili',szY,(-118,38,(255,-255,480),700),rest=no(rama,*top),extra={'s0':(sd(0,-420),'jig'),'s1':(sd(0,-130),'jig'),'r0':(A_,'jig'),'r1':(B_,'jig')},labels={'szyna L':'szyna lewa: baza, 31,5 mm od tylnego słupka','szyna P':'szyna prawa: dopasuj do lewej','s0':'siodlo_szyny ×2: centruje szynę','r0':'rozstaw_szyn_A','r1':'rozstaw_szyn_B: sprawdź przód, środek, tył'},screws=[('M3x10 + nakrętka T M3, od środka na zewnątrz',[((x,y,492),Z) for x in(0,510.1) for y in(-341,-241,-181)],10,24,(5.5,3,3))],note='Osie szyn 510,1 mm, listwa wchodzi bez siły')
bl=trimesh.load('przyrzady/wzorzec_szyn_Z_400.stl'); bz=lambda R,t: (lambda m:(m.apply_transform(np.block([[np.array(R,float),np.array(t,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]])),m)[1])(bl.copy())
step('04_szyny_Z','4. Szyny Z na klocku wzorzec_szyn_Z_400',szZ,(-125,16,(255,-255,250),760),rest=no(rama,*top)+szY,extra={'k0':(bz([[0,0,1],[1,0,0],[0,1,0]],(10,-519,20)),'jig'),'k1':(bz([[0,0,1],[1,0,0],[0,1,0]],(485,-519,20)),'jig'),'k2':(bz([[0,1,0],[0,0,1],[1,0,0]],(206,-46,0)),'jig')},move={'szyna Z L':(60,0,0),'szyna Z P':(-60,0,0),'szyna Z T':(0,-60,0)},labels={'szyna Z L':'szyna Z1, lewa','szyna Z P':'szyna Z3, prawa','szyna Z T':'szyna Z2, tył','k0':'klocek wysokością 39,5 mm na dolnym profilu','k2':'klocek wysokością 63 mm na blacie'},note='Rama stoi na płaskim blacie, bez nóżek. Potem wyjmij klocek')
sz=[('M5x14 + 2 podkładki, od góry, 10 szt.',[((x,-510.1,29),Z) for x in(38,88,472,422)]+[((x,y,29),Z) for x in(0,510.1) for y in(-485,-420)]+[((x,0,29),Z) for x in(246,276)],14,45),('',[((18.2,y,10),X) for y in(-468,-416)]+[((491.9,y,10),nX) for y in(-468,-416)],14,30,(9.5,2.75,5))]
step('05_silniki_Z','5. Mocowania silników Z: Z1, Z2, Z3',silZ,(-90,48,(255,-260,30),640),rest=[k for k in bot+post if k!='x']+szZ,move={**{k:(0,0,0) for k in silZ}},screws=sz,labels={'Z_silnik_lewy':'Z1 lewy','Z_silnik_prawy':'Z3 prawy','Z_silnik_tyl':'Z2 tył: jeszcze 2 × M5x14 w słupek','silnik Z L':'silnik Z od dołu, M3x10 ×4'},arrows=[((150,-300,20),(80,-400,20)),((360,-300,20),(430,-400,20)),((260,-260,20),(260,-150,20))],note='Bok od środka: 4 × M5x14 z łbem kulistym, klucz 3 mm')
step('06_gantry','6. Gantry na wózkach Y (uchwyty po pomiarze belki)',gan0,(-125,35,(255,-240,500),600),rest=no(rama,*top)+szY,move=(0,0,55),labels={'uchwyt L':'uchwyt gantry lewy: M3x16 ×4, na razie lekko','uchwyt P':'uchwyt gantry prawy: dokręć od razu','belka':'belka karbonowa z szyną X','rolka gantry Body186':'rolki w uchwycie: 2 z każdej strony'},note='Uchwytów nie drukuj, dopóki nie zmierzysz belki')
hidF=no(rama,*top)
step('07_FL','7. Przód lewy: FL z silnikiem',FLs,(-160,28,(0,-470,510),260),rest=hidF+szY+kat,move=(-70,30,0),screws=[('M5x14 + 1 podkładka: 2 szt. w profil przedni od góry',[((x,-510.2,508.5),Z) for x in(17.5,31)],14,0),('M5x16 + 2 podkładki: 4 szt. z zewnątrz',[((-20.5,y,471.5),nX) for y in(-490,-476.5)]+[((-20.5,-510.1,z),nX) for z in(491.5,523.5)],16,75)],labels={'FL_mocowanie':'FL','silnik FL':'silnik z kołem, M3x12 ×4'},note='33 mm za miejscem, potem do przodu. Klucz 4 mm')
step('08_t022','8. Przód lewy: T22 z rolką',['t022_blok','t022'],(35,30,(5,-465,510),230),rest=no(B4,'szyna X','belka','rolka')+FLs,move=(65,0,0),labels={'t022_blok':'T22','t022':'rolka Ø18: oś M5x40, podkładki do wysokości kół'},note='2 × M5x14 od góry, 1 × M5x16 ISO 7380 w słupek')
step('09_FR','9. Przód prawy: FR, T23, silnik',['FR_mocowanie','t023_blok','t023']+FRs+['sruby M3 FR'],(-145,24,(500,-470,510),280),rest=no(hidF,'x')+szY+kat,move={'FR_mocowanie':(70,0,30),'t023_blok':(-75,0,0),'t023':(-75,0,0),**{k:(-60,0,75) for k in FRs},'sruby M3 FR':(0,0,-45)},labels={'FR_mocowanie':'1. FR: z prawej, 30 mm wyżej i opuść','t023_blok':'2. T23 od środka: M5x12 ×2 + M5x14','silnik FR':'3. silnik FR z kołem od środka','sruby M3 FR':'4. M3x12 ×4 od dołu'},note='FR: M5x14 ×3 z zewnątrz, M5x20 + 4 podkładki ×2 od środka')
step('10_lozyska_Z','10. Górne łożyska śrub Z',loz,(-90,30,(255,-300,430),640),rest=hidF+szZ+['FL_mocowanie','FR_mocowanie','t022_blok','t023_blok'],move={**{k:(50,50,0) for k in('Z_lozysko_lewe','lozysko L')},**{k:(-50,50,0) for k in('Z_lozysko_prawe','lozysko P')},**{k:(55,0,0) for k in('Z_lozysko_tyl','lozysko T')}},labels={'Z_lozysko_lewe':'Z1','Z_lozysko_prawe':'Z3: dopiero po T23','Z_lozysko_tyl':'Z2','lozysko T':'łożysko 608'},screws=[('M5x14 + 1 podkładka: po 2 z przodu',[((x,-491.5,z),Y) for x in(0,510.1) for z in(409,444)],14,75)],note='Tył: 2 × M5x14 + 2 podkładki. Na razie lekko')
step('11_ramiona_Z','11. Ramiona Z z wózkami i nakrętkami',ram,(-90,38,(255,-300,270),620),rest=[k for k in hidF if M[k][1].bounds[0][2]<400 and M[k][1].bounds[1][2]<=621]+szZ+silZ,labels={'Z_ramie_lewe':'Z1','Z_ramie_prawe':'Z3','Z_ramie_tyl':'Z2','wozek Z L':'wózek MGN15H: M3x10 + 2 podkładki ×4','nakretka P':'nakrętka Tr8: M5x30 ×2','kolki L':'kołki Ø5×20 wklejone'},note='Śruba M3 może wejść w wózek najwyżej 4 mm')
step('12_sruby_Tr8','12. Śruby Tr8 400 mm od góry, potem sprzęgła',tr8,(-125,14,(255,-255,330),900),rest=B2+silZ+loz+ram,move={k:(0,0,150) for k in sel('sruba Tr8')},labels={'sruba Tr8 L':'Tr8x8, 400 mm ×3','sprzeglo P':'sprzęgło 5/8: śruba stoi na wale silnika','lozysko T':'przez łożysko i nakrętkę'},note='Potrzeba 41 cm wolnego miejsca nad łożyskiem')
step('13_nozki','13. Nóżki',sel('nozka_FL','stopa_FL'),(-125,-22,(20,-490,-20),230),rest=[k for k in B3],move=(0,0,-45),labels={'nozka_FL':'nozka_gorna (N)','stopa_FL':'nozka_dolna + wkładka z gumy lub TPU, M5x45 i 2 nakrętki'},note='4 × M5x16 + 2 podkładki na nóżkę. Regulacja ok. 10 mm')
RLp=[((-5.74+q*40.4,-41.15+w*12+4,523.92+22.1),Z) for q in(-1,1) for w in(-1,1)]; RLn=[((-5.74+q*31.9,.6,523.92+15),Y) for q in(-1,1)]
step('14_RL_wsporniki','14. Tył lewy: wsporniki RL Z i RL W',RLw,(145,24,(-5,-25,505),230),rest=hidF+szY+kat,move={'RL_wspornik_zewn':(-60,0,0),'RL_wspornik_wewn':(60,0,0)},labels={'RL_wspornik_zewn':'RL Z (zewnętrzny)','RL_wspornik_wewn':'RL W (wewnętrzny)'},note='M5x14 + 2 podkładki: 8 na stronę. Prawa strona tak samo: RR Z, RR W')
step('15_sanie','15. Tył lewy: sanie RL z silnikiem',RLs,(-140,34,(-5,-35,540),230),rest=hidF+szY+kat+RLw,move=(0,-75,0),screws=[('blokada: M5x35 + podkładka ×4, od góry',RLp,35,60),('naciąg: M5x45 ×2, od tyłu',RLn,45,45)],labels={'RL_sanie':'RL, strzałka do przodu drukarki','silnik RL':'silnik z kołem, M3x12 ×4'},note='Nakrętki M5 wciśnij w gniazda wcześniej')
step('16_krancowki','16. Krańcówki, zderzaki, prowadnica wiązki',kr,(-60,32,(120,-60,520),420),rest=no(rama,'Profile2020_027','Profile2020_029')+szY+RLw,labels={'uchwyt_krancowek_XY':'XY: M5x14 + 2 podkładki ×2','przelacznik_X':'krańcówka X','przelacznik_Y':'krańcówka Y','zderzak_tyl_TPU_0':'zderzak_tyl_TPU ×4','prowadnica_wiazki_PTFE':'prowadnica wiązki'},note='Krańcówki: M2,5x16 ×4. Przód szyn: zderzak_przod ×2')
st0=[k for k in st if 'docisk' not in k]
step('17_stol','17. Stół na trzech kulach',st0,(-120,30,(255,-290,310),560),rest=[k for k in rb if M[k][1].bounds[0][2]<400]+szZ+ram+tr8,move={k:(0,0,110) for k in st0},labels={'stol':'stół 310×310','rama stolu Body038':'rama stołu 2020','Z_kula_lewa':'Z_kula_lewa: M5x12 i szpilka docisku'},note='Szpilki docisku załóż przed opuszczeniem ramy')
step('18_docisk','18. Docisk stołu przy każdej kuli',['docisk L','Z_kula_lewa','kula L'],(-60,-12,(112,-415,270),120),rest=['Z_ramie_lewe','kolki L','rama stolu Body038','rama stolu Body041','naroznik 0'],labels={'docisk L':'szpilka M5 65 mm, od dołu: sprężyna, podkładka, nakrętka samohamowna','Z_kula_lewa':'Z_kula_lewa','kula L':'kula Ø10','Z_ramie_lewe':'ramię Z1'},note='Każda sprężyna ustawiona na 4 kg',arrow=False)
step('19_glowica','19. Głowica na wózku X',gl,(-70,18,(256,-255,540),260),rest=gan0,move=(0,-60,0),labels={'plyta glowicy':'płyta głowicy','docisk_lewy':'docisk_lewy','docisk_prawy':'docisk_prawy: M3x8 ISO 7380 ×4 na docisk'},note='Najpierw dociski, potem dmuchawy. Paski zakładasz w kroku 24')
step('20_plaskowniki','20. Płaskowniki 20×3: boki i tył',pl,(-125,22,(255,-255,270),980),rest=B8,labels={'plaskownik_L_A':'lewy: 2 × 679 mm, otwory co 659','plaskownik_L_B':'drugi na podkładkach 3 mm','plaskownik_P_A':'prawy A: 679 mm (659)','plaskownik_P_B':'prawy B: 653 mm (633), przód niżej','plaskownik_T':'tył: 679 mm (659)'},note='M5x12 ×10, pod każdym łbem lub dystansem razem 4 podkładki',arrow=False)
step('21_petla_stolu','21. Pętla kabli stołu',kab[:0]+sel('stol_petla'),(-140,20,(195,-80,240),300),rest=st0+[k for k in rb if M[k][1].bounds[0][1]>-35]+sel('przewod_stol'),colors={k:'#4a7fb5' for k in sel('przewod')},labels={'stol_petla_staly':'stol_petla_staly: M5x12 ×2 w słupek','stol_petla_ruchomy':'stol_petla_ruchomy: M5x12 ×2 w ramę stołu','przewod_stol':'kable stołu: 350 mm ruchome'},note='Przejedź całe Z ręką: pętla nie może nic dotykać')
el1=['taca_Octopus_Max_EZ','plytka_Raspberry_Pi4','zasilacz_5V_polka','dy24','dy48','zw24L','zw24P','zw48L','zw48P']
step('22_elektronika_uchwyty','22. Uchwyty elektroniki z tyłu',el1,(62,16,(255,20,270),680),rest=rama+[k for k in pl if '_T' in k],move={k:(0,55,0) for k in el1 if k[:2]!='dy'},labels={'taca_Octopus_Max_EZ':'OCTOPUS: M5x12 ×4','plytka_Raspberry_Pi4':'PI: M5x12 ×2','zasilacz_5V_polka':'5V: M5x14 ×2 + 3 podkładki pod spodem','zw24L':'PSU L: M5x30 ×2 przez dystans','zw24P':'PSU P: M5x14 ×2','zw48L':'PSU L: M5x35 ×2 + 3 podkładki pod spodem','zw48P':'PSU P: M5x20 ×2 + 3 podkładki pod spodem','dy24':'zasilacz_dystans_20 ×2'},note='Najpierw dystanse, potem tylny płaskownik, potem uchwyty')
step('23_elektronika','23. Elektronika i trasy kabli (widok od tyłu)',grp('Elektronika wzory')+['wentylatory_4x4010'],(90,0,(255,20,270),640),rest=rama+el1+[k for k in pl if '_T' in k],labels={'atrapa_Octopus':'Octopus, zasilanie od strony zasilaczy','wentylatory_4x4010':'FAN: 4 × M5x16','atrapa_PSU24':'zasilacz 24 V, taśma 20 mm','atrapa_PSU48':'zasilacz 48 V','atrapa_PSU5':'zasilacz 5 V, opaski','atrapa_Pi':'Pi: karta SD na zewnątrz, USB do środka',(110,16,469):'górą tacy: silniki 48 V',(110,16,330):'dołem tacy: głowica i sygnały',(470,20,110):'230 V tylko w tym rogu'},note='Opaski w szczelinach tacy. 230 V zrób z elektrykiem',arrow=False)
AA=['pasek RL-gantry','pasek FR-gantry','pasek dol lewy','pasek dol przod','pasek X 1']; BB=['pasek FL-gantry','pasek RR-gantry','pasek gora prawy','pasek gora przod','pasek X 2']
kol=sel('kolo','t022','t023','rolka'); kol=[k for k in kol if 'blok' not in k]
def thick(k,g=2.2):
    m=M[k][1]; v=m.vertices; c=v.mean(0); u=np.linalg.svd((v-c)[:,:2],full_matrices=False)[2][0]; t=(v[:,:2]-c[:2])@u; L=t.max()-t.min(); b=trimesh.creation.box((L,2*g,v[:,2].max()-v[:,2].min()))
    R=np.eye(4); R[:2,0]=u; R[:2,1]=[-u[1],u[0]]; R[:3,3]=[*(c[:2]+u*(t.max()+t.min())/2),(v[:,2].max()+v[:,2].min())/2]; b.apply_transform(R); return b
bx={('A ' if k in AA else 'B ')+k:(thick(k),'new' if k in AA else 'jig') for k in AA+BB}
step('24_paski','24. Bieg pasków, widok z góry (przód na dole)',[],(-90,90,(255,-262,520),620),rest=kol+['belka karbonowa','plyta glowicy'],extra=bx,labels={'kolo RL':'silnik RL (pętla A)','kolo RR':'silnik RR (pętla B)','kolo FL':'silnik FL (pętla B)','kolo FR':'silnik FR (pętla A)','t022':'T22 (pętla A)','t023':'T23 (pętla B)','A pasek dol przod':'pętla A, dolna, wys. 516 mm: RL, T22, FR','B pasek gora przod':'pętla B, górna, wys. 533 mm: RR, T23, FL','rolka gantry Body186':'rolki gantry z tyłu: grzbiet paska','rolka gantry Body188':'rolki gantry z przodu: strona zębata'},note='Na belce pętle biegną jedna nad drugą, końce w zacisku głowicy',xray=False,arrow=False)

rod=lambda p,d,L: screw(p,d,.1,0,4.4,L,.5)
keys=lambda P,L=70: {f'key{i}':(rod(np.array(p,float)+np.array(d,float)*5,d,L),'jig') for i,(p,d) in enumerate(P)}
RLall=RLw+RLs; serw=no(ALL,'przewod','wiazka',*top,'taca','went','atrapa','plytka')
step('S1_naciag','S1. Naciąg paska: wszystko jednym kluczem 4 mm',RLs[:1],(128,40,(-5,-20,545),250),rest=no(serw,'RL_sanie'),extra=keys(RLp[:]+RLn,55),screws=[('1. poluzuj 4 śruby blokady (M5x35) od góry',RLp,35,0),('2. dokręcaj obie śruby naciągu po równo, od tyłu',RLn,45,0)],labels={'RL_sanie':'sanie: skala 1 mm z boku','silnik RL':'silnik RL (pętla A)'},note='3. Zmierz 50 Hz na przednim odcinku. 4. Dokręć blokadę',arrow=False)
step('S2_podzialka','S2. Podziałka naciągu z boku sań',['RL_sanie'],(180,8,(-52,-32,525),64),rest=no(serw,'RL_sanie','plask','leb','dyst'),labels={'RL_sanie':'rowek na saniach = wskaźnik','RL_wspornik_zewn':'kreski co 1 mm: parzyste 0–8 u góry, nieparzyste niżej'},note='Zapisz odczyt RL i RR, zanim ruszysz pasek',arrow=False,hatch=False,xray=False,fine=('RL_sanie','RL_wspornik_zewn'))
kl=sel('klin'); hd=['plyta glowicy','docisk_lewy','docisk_prawy']
step('S3_klin_paska','S3. Zacisk paska: kliny wysuwasz na boki',kl,(-68,14,(256,-255,523),135),rest=hd+['pasek X 1','pasek X 2','belka karbonowa','szyna X'],rev=True,move={k:((-32,0,0) if '_0_' in k else (32,0,0)) for k in kl},colors={'pasek X 1':'#6b7178','pasek X 2':'#6b7178'},labels={'klin_0_522':'klin_paska: przetnij opaskę 2,5 mm i wysuń','docisk_lewy':'docisk zostaje przykręcony','pasek X 1':'pasek: zęby do przodu, do docisku'},note='Głowicy nie zdejmujesz (tu ukryta, żeby było widać zacisk)')
step('S4_rolka_T23','S4. Wymiana rolki T23: oś wychodzi do góry',['t023'],(25,32,(515,-485,530),190),rest=[k for k in serw if k!='t023'],rev=True,move=(0,0,50),labels={'t023':'rolka: wykręć oś M5x40 od góry, nakrętka zostaje w szczelinie','t023_blok':'T23 zostaje na miejscu'},note='T22: odkręć 3 śruby i wymień rolkę na stole (krok 8)')
step('S5_silnik_FR','S5. Wymiana silnika FR',FRs+['sruby M3 FR'],(-150,26,(495,-460,530),230),rest=[k for k in serw if k not in FRs+['sruby M3 FR']],rev=True,move={**{k:(-60,0,0) for k in FRs},'sruby M3 FR':(0,0,-40)},labels={'silnik FR':'2. silnik z kołem wyjmij do środka','sruby M3 FR':'1. odkręć M3x12 ×4 od dołu'},note='FL: najpierw T22. RL i RR: sanie wysuń do przodu (krok 15)')
wp=[((203-bx,71.7,345+by),Y) for bx,by in((-3.5,109),(168.5,109),(-3.5,-11),(168.5,-11))]
step('S6_plyta_wentylatorow','S6. Dostęp do elektroniki: płyta wentylatorów',['wentylatory_4x4010','atrapa_went4010'],(60,22,(110,40,390),340),rest=[k for k in rb]+el1+['atrapa_Octopus','atrapa_Pi'],rev=True,move=(0,60,0),screws=[('M5x16 ×4, klucz 4 mm',wp,16,85)],labels={'wentylatory_4x4010':'FAN','atrapa_Octopus':'sterowniki zostają w płycie','atrapa_Pi':'Pi: karta SD od lewej strony drukarki'},note='Najpierw wyłącz zasilanie i odczekaj, aż zgasną diody')
if __name__=='__main__':
    for a,k in S:
        if len(sys.argv)<2 or any(a[0].startswith(q) for q in sys.argv[1:]): fig(*a,**k)
