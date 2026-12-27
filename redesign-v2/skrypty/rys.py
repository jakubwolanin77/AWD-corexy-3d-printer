# Silnik rysunkow instrukcji: widoki i przekroje z finalnego modelu CAD (cache/final_mesh.json). Uzywa go instrukcja13.py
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
def lam(t,wd,f,D):      # slowa; za dlugie nazwy plikow lamane na podkresleniu
    o=[]
    for w in t.split(' '):
        while D.textlength(w,font=f)>wd and '_' in w[1:-1]:
            i=max([i for i,c in enumerate(w[:-1]) if c=='_' and i and D.textlength(w[:i+1],font=f)<=wd] or [w.index('_',1)]); o.append(w[:i+1]); w=w[i+1:]
        o.append(w)
    return o
def rz(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return [[c,-s,0],[s,c,0],[0,0,1]]
def screw(p,d,L,off=0,D=8.5,H=5,ds=5):     # p: pod lbem, d: kierunek od czesci na zewnatrz
    p=np.array(p,float); d=np.array(d,float); A=trimesh.geometry.align_vectors([0,0,1],d)
    h=trimesh.creation.cylinder(D/2,H,sections=24); h.apply_translation([0,0,H/2]); s=trimesh.creation.cylinder(ds/2,L,sections=16); s.apply_translation([0,0,-L/2]); hx=trimesh.creation.cylinder(2.2,.4,sections=6); hx.apply_translation([0,0,H])
    m=trimesh.util.concatenate([h,s]); m.apply_transform(A); m.apply_translation(p+d*off); return m
W0,H0,MX=1160,1180,290        # rysunek i marginesy na opisy; TB: pasek tytulu (0 = bez)
TB=0
RR=pyrender.OffscreenRenderer(W0,H0)
def mat(c): return pyrender.MetallicRoughnessMaterial(baseColorFactor=[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)]+[1],metallicFactor=.05,roughnessFactor=.85,doubleSided=True)
def fig(name,title,new,view,rest=(),move=(0,0,0),screws=(),labels={},extra={},colors={},arrow=True,note='',hatch=True,arrows=(),xray=True,texts=(),rev=False,fine=(),size=None,lens=(),compass=True,mark=None,dims=()):
    """new/rest: nazwy czesci; view=(az,el,cel,szer); screws=[(tekst,[(p,d),..],L,odsuniecie,fiL?)]; extra={nazwa:(siatka,'new'|'jig'|'rest')}"""
    global W0,H0,MX,RR
    old=(W0,H0,MX); W0,H0,MX=size or old; RR.viewport_width,RR.viewport_height=W0,H0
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
    def scene(L,P=P,w=w):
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
    im,z,sg=scene(items); im,K=deco(im,z,sg); vis=sg.copy(); LZ=[]
    for lp,lw,lc in lens:
        P2=P.copy(); P2[:3,3]=np.array(lp,float)+d*2500; q_=sc; sc=W0/lw; i2,z2,s2=scene(items,P2,lw); i2,_=deco(i2,z2,s2); sc=q_; LZ.append((lp,lw,lc,i2))
    if xray and any(i[2]!='rest' for i in items):
        idx=[i for i,t in enumerate(items) if t[2]!='rest']; im2,z2,sg2=scene([items[i] for i in idx]); mp=np.array([0]+[i+1 for i in idx]); sg2=mp[sg2]; im2,_=deco(im2,z2,sg2); hid=(sg2>0)&(K==1); im[hid]=im[hid]*.55+im2[hid]*.45; vis=np.where(hid,sg2,vis)
    C=Image.new('RGB',(W0+2*MX,H0+TB),'white'); C.paste(Image.fromarray(np.clip(im,0,255).astype('uint8')),(MX,TB)); D=ImageDraw.Draw(C)
    off=np.array([MX,TB]); q2=lambda p: tuple(px(p)+off)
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
    while len(left)>len(right)+1: i=max(range(len(left)),key=lambda i:left[i][0][0]); right.append(left.pop(i)); right.sort(key=lambda p:p[0][1])
    while len(right)>len(left)+1: i=min(range(len(right)),key=lambda i:right[i][0][0]); left.append(right.pop(i)); left.sort(key=lambda p:p[0][1])
    f=F(27); n=0
    def wrap(t,wd):
        out=[]
        for ln in t.split('\n'):
            c=''
            for w_ in lam(ln,wd,f,D):
                if D.textlength(c+' '+w_,font=f)>wd and c: out.append(c); c=w_
                else: c=(c+' '+w_).strip()
            out.append(c)
        return out
    for S,sd in((left,0),(right,1)):
        if not S: continue
        B=[wrap(t,MX-22) for _,t in S]; hs=[33*len(b)+14 for b in B]; ys=[]; y0=TB+8
        for (c,_),h in zip(S,hs): y_=max(y0,c[1]-h/2); ys.append(y_); y0=y_+h+10
        
        for i in range(len(ys)-1,-1,-1):
            lim=((H0+TB-(185 if compass and sd==1 else 8)) if i==len(ys)-1 else ys[i+1]-10)-hs[i]; ys[i]=min(ys[i],lim)
        for (c,_),b,h,y_ in zip(S,B,hs,ys):
            x0=6 if sd==0 else MX+W0+6; x1=x0+MX-12; e_=(x1,y_+h/2) if sd==0 else(x0,y_+h/2)
            D.line([e_,tuple(c)],fill='white',width=7); D.line([e_,tuple(c)],fill='#111',width=3); D.ellipse([c[0]-7,c[1]-7,c[0]+7,c[1]+7],fill='white',outline='#111',width=3)
            D.rectangle([x0,y_,x1,y_+h],fill='#fffbe9',outline='#111',width=2)
            for i,ln in enumerate(b): D.text((x0+8,y_+5+33*i),ln,font=f,fill='#111')
    for p,t in texts: c=q2(p); f2=F(24,1); w_=D.textlength(t,font=f2); D.rectangle([c[0]-w_/2-6,c[1]-17,c[0]+w_/2+6,c[1]+17],fill='white',outline='#111',width=2); D.text((c[0]-w_/2,c[1]-15),t,font=f2,fill='#111')
    for lp,lw,lc,i2 in LZ:      # lupa: kolo z powiekszeniem i kolko w miejscu zrodla
        R_=int(min(W0,H0)*.235); s0=np.array(q2(lp)); cc=np.array([MX+(R_+8 if 'L' in lc else W0-R_-8),TB+(R_+8 if 'G' in lc else H0-R_-8)]); L_=Image.fromarray(np.clip(i2,0,255).astype('uint8')); cx,cy_=W0//2,H0//2; h_=int(min(W0,H0)/2); L_=L_.crop((cx-h_,cy_-h_,cx+h_,cy_+h_)).resize((2*R_,2*R_)); mk=Image.new('L',(2*R_,2*R_),0); ImageDraw.Draw(mk).ellipse([0,0,2*R_-1,2*R_-1],fill=255)
        r0=lw*sc/2*(min(W0,H0)/W0); D.ellipse([s0[0]-r0,s0[1]-r0,s0[0]+r0,s0[1]+r0],outline='#111',width=4); u=(cc-s0)/max(np.hypot(*(cc-s0)),1); D.line([tuple(s0+u*r0),tuple(cc-u*R_)],fill='#111',width=4); C.paste(L_,(int(cc[0]-R_),int(cc[1]-R_)),mk); D.ellipse([cc[0]-R_,cc[1]-R_,cc[0]+R_,cc[1]+R_],outline='#111',width=6)
    for a_,b_,t,*fr in dims:        # wymiar miedzy dwoma punktami
        A,B=np.array(q2(a_)),np.array(q2(b_)); u=(B-A)/max(np.hypot(*(B-A)),1); n_=np.array([-u[1],u[0]])
        for w_,c in((9,'white'),(4,'#0b57a4')): D.line([tuple(A),tuple(B)],fill=c,width=w_)
        for e_,k_ in((A,1),(B,-1)): D.polygon([tuple(e_),tuple(e_+u*k_*26+n_*10),tuple(e_+u*k_*26-n_*10)],fill='#0b57a4')
        f2=F(30,1); w_=D.textlength(t,font=f2); c=A+(B-A)*(fr[0] if fr else .5); hz=abs(u[0])>.7
        if not fr and np.hypot(*(B-A))<(w_+70 if hz else 95): c=c+(np.array([0,-44]) if hz else np.array([w_/2+30,0]))      # krotki wymiar: opis obok linii
        D.rectangle([c[0]-w_/2-8,c[1]-21,c[0]+w_/2+8,c[1]+21],fill='white',outline='#0b57a4',width=3); D.text((c[0]-w_/2,c[1]-18),t,font=f2,fill='#0b57a4')
    if compass:                 # gdzie jest przod drukarki
        v=np.array([np.dot([0,-1,0],x),-np.dot([0,-1,0],y)]); l=np.hypot(*v); bx_=np.array([MX+W0+MX/2,H0+TB-95]) if not getattr(fig,'cl',0) else np.array([MX/2,H0+TB-95]); D.ellipse([bx_[0]-74,bx_[1]-74,bx_[0]+74,bx_[1]+74],fill='white',outline='#111',width=3); f2=F(21,1)
        if l>.25: v=v/l; arr(tuple(bx_-v*58),tuple(bx_+v*62),10); t='PRZÓD'
        else: t='WIDOK Z PRZODU' if np.dot([0,-1,0],d)>0 else 'WIDOK Z TYŁU'
        for i,q_ in enumerate(t.split(' Z ') if 'WIDOK' in t else [t]):
            q_=('Z '+q_) if i else q_; w_=D.textlength(q_,font=f2); yy_=bx_[1]+(-24+26*i if l<=.25 else (52 if v[1]<.3 else -78)); D.rectangle([bx_[0]-w_/2-4,yy_,bx_[0]+w_/2+4,yy_+26],fill='white'); D.text((bx_[0]-w_/2,yy_),q_,font=f2,fill='#111')
    if mark: 
        ok=mark=='ok'; c='#137333' if ok else '#b3261e'; D.rectangle([MX,TB,MX+W0-1,TB+H0-1],outline=c,width=10); D.rectangle([MX,TB,MX+W0,TB+76],fill=c); D.text((MX+92,TB+12),'DOBRZE' if ok else 'ŹLE',font=F(44,1),fill='white')
        if ok: D.line([(MX+22,TB+40),(MX+40,TB+58),(MX+72,TB+18)],fill='white',width=11)
        else: D.line([(MX+24,TB+16),(MX+70,TB+60)],fill='white',width=11); D.line([(MX+70,TB+16),(MX+24,TB+60)],fill='white',width=11)
    M.clear(); M.update(keep)
    C.quantize(200,dither=0).save(f'{O}/{name}.png',optimize=True); print(name,os.path.getsize(f'{O}/{name}.png')//1024,'KB'); sys.stdout.flush(); W0,H0,MX=old
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); nX,nY,nZ=(-1,0,0),(0,-1,0),(0,0,-1)
top=['Profile2020_027 Body158','Profile2020_028 Body159','Profile2020_029 Body160','Profile2020_030 Body161']; rama=grp('Rama'); rb=[k for k in rama if k not in top]; kat=grp('Katowniki')
szY=['szyna L','szyna P']; szZ=['szyna Z L','szyna Z P','szyna Z T']; silZ=['Z_silnik_lewy','Z_silnik_prawy','Z_silnik_tyl','silnik Z L','silnik Z P','silnik Z T']
gan=grp('Ruch Y'); FLs=['FL_mocowanie','silnik FL','kolo FL','kolnierz FL','sruby M3 FL']; FRs=['silnik FR','kolo FR','kolnierz FR']; loz=sel('Z_lozysko','lozysko'); ram=sel('Z_ramie','wozek Z','nakretka','kolki'); tr8=sel('sruba Tr8','sprzeglo'); noz=sel('nozka_','stopa_')
RLs=['RL_sanie','silnik RL','kolo RL','kolnierz RL','sruby M3 RL']; RRs=[k.replace('RL','RR') for k in RLs]; RLw=['RL_wspornik_zewn','RL_wspornik_wewn']; RRw=['RR_wspornik_zewn','RR_wspornik_wewn']; kr=grp('Krancowki')+sel('zderzak','prowadnica'); st=[k for k in grp('Ruch Z') if k not in ram]; gl=grp('Ruch XY'); pas=sel('pasek dol','pasek gora','pasek RL','pasek RR','pasek FL','pasek FR'); pl=grp('Plaskowniki'); ele=grp('Elektronika','Elektronika wzory'); kab=grp('Kable')
gan0=[k for k in gan if not k.startswith('pasek')]
B1=rama+kat+szY; B2=B1+szZ; B3=B2+silZ; B4=B3+gan0; B5=B4+FLs+['t022_blok','t022']; B6=B5+['FR_mocowanie','t023_blok','t023']+FRs+['sruby M3 FR']; B7=B6+loz+ram+tr8+noz; B8=B7+RLw+RLs+RRw+RRs+kr; B9=B8+st+gl; ALL=B9+pl+ele+kab+pas
no=lambda L,*x: [k for k in L if not any(k.startswith(q) for q in x)]

# ---------- przekroje ----------
import matplotlib; matplotlib.use('Agg')
from matplotlib.path import Path; from matplotlib.patches import PathPatch
import matplotlib.pyplot as plt
plt.rcParams['hatch.linewidth']=.6
def przekroj(name,o,n,right,items,win,labels=(),size=(1160,1180,290),dims=(),scale_txt=1,arrows=()):
    """items: (siatka, kolor, kreskowanie); win: (u0,u1,v0,v1) wokol o; labels: ((u,v),tekst)"""
    w,h,mx=size; right=np.array(right,float); n=np.array(n,float); up=np.cross(n,right); up=up if up[2]>=0 else -up; o=np.array(o,float); u0,u1,v0,v1=win; k=min(w/(u1-u0),h/(v1-v0)); fg=plt.figure(figsize=((w+2*mx)/200,h/200),dpi=200); ax=fg.add_axes([0,0,1,1]); ax.set_xlim(0,w+2*mx); ax.set_ylim(0,h); ax.axis('off')
    cx,cy=mx+w/2-(u0+u1)/2*k,h/2-(v0+v1)/2*k; q=lambda u,v:(cx+u*k,cy+v*k)
    from matplotlib.patches import Rectangle; clip=Rectangle((mx,0),w,h,transform=ax.transData,fill=False,lw=0); ax.add_patch(clip)
    for m,c,ha in items:
        m=trimesh.Trimesh(m.vertices,m.faces,process=True); s=m.section(plane_origin=o+n*.013,plane_normal=n)
        if s is None: continue
        V_,C_=[],[]
        for d in s.discrete:
            p=np.array([[np.dot(a-o,right),np.dot(a-o,up)] for a in d]); V_+= [q(*a) for a in p]; C_+=[Path.MOVETO]+[Path.LINETO]*(len(p)-2)+[Path.CLOSEPOLY]
        if V_: g=PathPatch(Path(V_,C_),fc=c,ec='#111',lw=.9,hatch=ha); ax.add_patch(g); g.set_clip_path(clip)
    L=sorted([(q(*p),t) for p,t in labels],key=lambda a:-a[0][1]); a=[l for l in L if l[0][0]<mx+w/2]; b=[l for l in L if l[0][0]>=mx+w/2]
    while len(a)>len(b)+1: i=max(range(len(a)),key=lambda i:a[i][0][0]); b.append(a.pop(i)); b.sort(key=lambda z:-z[0][1])
    while len(b)>len(a)+1: i=min(range(len(b)),key=lambda i:b[i][0][0]); a.append(b.pop(i)); a.sort(key=lambda z:-z[0][1])
    im=Image.new('RGB',(4,4)); D=ImageDraw.Draw(im); f=F(27)
    def wrap(t):
        o_,c=[],''
        for w_ in lam(t,mx-24,f,D):
            if D.textlength(c+' '+w_,font=f)>mx-24 and c: o_.append(c); c=w_
            else: c=(c+' '+w_).strip()
        return o_+[c]
    O_=[]
    for S,sd in((a,0),(b,1)):
        B=[wrap(t) for _,t in S]; hs=[33*len(z)+14 for z in B]; ys=[]; y0=8
        for (p,_),hh in zip(S,hs): y=max(y0,h-p[1]-hh/2); ys.append(y); y0=y+hh+10
        for i in range(len(ys)-1,-1,-1): ys[i]=min(ys[i],(h-8 if i==len(ys)-1 else ys[i+1]-10)-hs[i])
        O_+=[(p,z,hh,y,sd) for (p,_),z,hh,y in zip(S,B,hs,ys)]
    fg.savefig('cache/_p.png',dpi=200); plt.close(fg); C=Image.open('cache/_p.png').convert('RGB'); D=ImageDraw.Draw(C); iy=lambda p:(p[0],h-p[1])
    for p0,p1,t in dims:
        A,B=np.array(iy(q(*p0))),np.array(iy(q(*p1))); u=(B-A)/np.hypot(*(B-A)); n_=np.array([-u[1],u[0]]); D.line([tuple(A),tuple(B)],fill='#0b57a4',width=4)
        for e_,s_ in((A,1),(B,-1)): D.polygon([tuple(e_),tuple(e_+u*s_*20+n_*8),tuple(e_+u*s_*20-n_*8)],fill='#0b57a4')
        f2=F(27,1); w_=D.textlength(t,font=f2); c=(A+B)/2+(np.array([w_/2+16,0]) if abs(u[1])>.7 else np.array([0,-26])); D.rectangle([c[0]-w_/2-6,c[1]-18,c[0]+w_/2+6,c[1]+18],fill='white',outline='#0b57a4',width=2); D.text((c[0]-w_/2,c[1]-16),t,font=f2,fill='#0b57a4')
    for p0,p1 in arrows:
        A,B=np.array(iy(q(*p0))),np.array(iy(q(*p1))); u=(B-A)/np.hypot(*(B-A)); n_=np.array([-u[1],u[0]]); D.line([tuple(A),tuple(B-u*24)],fill='#111',width=9); D.polygon([tuple(B),tuple(B-u*32+n_*18),tuple(B-u*32-n_*18)],fill='#111')
    for p,z,hh,y,sd in O_:
        x0=6 if sd==0 else mx+w+6; x1=x0+mx-12; e_=(x1,y+hh/2) if sd==0 else(x0,y+hh/2); c=iy(p)
        D.line([e_,c],fill='white',width=7); D.line([e_,c],fill='#111',width=3); D.ellipse([c[0]-7,c[1]-7,c[0]+7,c[1]+7],fill='white',outline='#111',width=3); D.rectangle([x0,y,x1,y+hh],fill='#fffbe9',outline='#111',width=2)
        for i,ln in enumerate(z): D.text((x0+8,y+5+33*i),ln,font=f,fill='#111')
    C.quantize(200,dither=0).save(f'{O}/{name}.png',optimize=True); print(name,'przekroj'); sys.stdout.flush()
def cyl(d,h,x,y,z,di=0):
    m=trimesh.creation.annulus(di/2,d/2,h,sections=48) if di else trimesh.creation.cylinder(d/2,h,sections=48); m.apply_translation([x,y,z+h/2]); return m
def hexn(x,y,z,h=4,af=8,di=5):
    m=trimesh.creation.cylinder(af/2/math.cos(math.pi/6),h,sections=6); m.apply_translation([x,y,z+h/2]); return m
def spring(x,y,z0,z1,D=10,dw=1.2,n=7):
    N=n*24; P_=[]
    for i in range(N+1): t=i/N; a=2*math.pi*n*t; P_.append((x+(D-dw)/2*math.cos(a),y+(D-dw)/2*math.sin(a),z0+dw/2+(z1-z0-dw)*t))
    c=[(dw/2*math.cos(a),dw/2*math.sin(a)) for a in np.linspace(0,2*math.pi,8,endpoint=False)]; V_,F_=[],[]
    for i,p in enumerate(P_):
        a=2*math.pi*n*i/N; r_=np.array([math.cos(a),math.sin(a),0])
        for u,v in c: V_.append(np.array(p)+r_*u+np.array([0,0,v]))
    for i in range(N):
        for j in range(8): a=i*8+j; b=i*8+(j+1)%8; F_+=[[a,b,b+8],[a,b+8,a+8]]
    return trimesh.Trimesh(V_,F_,process=False)
def step_mesh(f,tol=.08):
    import cadquery as cq
    v,t=cq.importers.importStep(f).val().tessellate(tol,.25); return trimesh.Trimesh([q.toTuple() for q in v],t,process=False)
def mini(f,az=-125,el=28,px=230):      # miniatura czesci na pasek "potrzebne"
    out=f'{O}/mini/'+os.path.basename(f)[:-5]+'.png'; os.makedirs(O+'/mini',exist_ok=True)
    if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(f): return out
    m=step_mesh(f); lo,hi=m.bounds; a,e=math.radians(az),math.radians(el); d=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); x=np.cross([0,0,1],d); x/=np.linalg.norm(x); y=np.cross(d,x); c=(lo+hi)/2; q=m.vertices-c; w=2.12*max(abs(q@x).max(),abs(q@y).max()); P=np.eye(4); P[:3,0]=x; P[:3,1]=y; P[:3,2]=d; P[:3,3]=c+d*900
    R_=pyrender.OffscreenRenderer(px*2,px*2); s=pyrender.Scene(bg_color=[255]*4,ambient_light=[.42]*3); s.add(pyrender.Mesh.from_trimesh(m,smooth=False,material=mat('#f0852b'))); s.add(pyrender.OrthographicCamera(xmag=w/2,ymag=w/2,znear=1,zfar=2500),pose=P)
    for da,de,I in((25,20,2.3),(-50,35,1.5),(150,40,.6)):
        a2,e2=a+math.radians(da),min(e+math.radians(de),1.5); q=np.array([math.cos(e2)*math.cos(a2),math.cos(e2)*math.sin(a2),math.sin(e2)]); B=np.eye(4); xx=np.cross([0,0,1.],q); xx/=np.linalg.norm(xx); B[:3,0]=xx; B[:3,1]=np.cross(q,xx); B[:3,2]=q; s.add(pyrender.DirectionalLight(intensity=I),pose=B)
    im,z=R_.render(s); R_.delete(); im=im.astype(float); z=np.where(z>0,(901*0+2501-5000/np.maximum(z,1e-6))/1,0); g=(np.abs(np.roll(z,1,0)+np.roll(z,-1,0)-2*z)+np.abs(np.roll(z,1,1)+np.roll(z,-1,1)-2*z))>1.2*w/px; im[g]*=.25; Image.fromarray(im.clip(0,255).astype('uint8')).resize((px,px),Image.LANCZOS).quantize(64).save(out,optimize=True); return out
