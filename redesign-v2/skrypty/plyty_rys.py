# Rysunek kazdej partii: czesci, zasieg podpor z G-code, nazwy. .venv-cad/Scripts/python.exe plyty_rys.py [kod...]
import os
import json,zipfile,re,sys,math,numpy as np,trimesh,pyrender
from PIL import Image,ImageDraw,ImageFont
from rys import mat
sys.stdout.reconfigure(encoding='utf-8'); X=json.load(open('cache/plyty/plyty.json')); O='instrukcja/druk'; os.makedirs(O,exist_ok=True)
F=lambda s: ImageFont.truetype('.venv-cad/Lib/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf',s)
def obrot(t,m,bed):      # slicer moze obrocic partie o 90 st.: znajdz obrot, w ktorym obrys zgadza sie z modelem
    from scipy.spatial import cKDTree
    on=False; P=[]; x=y=z=0.
    for l in t.splitlines():
        if l.startswith('; FEATURE:'): on='uter wall' in l; continue
        if l[:3] in('G0 ','G1 ','G2 ','G3 '):
            a=dict(re.findall(r'([XYZE])(-?\d*\.?\d+)',l)); x=float(a.get('X',x)); y=float(a.get('Y',y)); z=float(a.get('Z',z))
            if on and 'E' in a and float(a['E'])>0 and .5<z<1.7: P.append((x,y))
    s=m.section([0,0,1],[0,0,1.0]); K=cKDTree(np.vstack([np.vstack([np.linspace(d[i,:2],d[i+1,:2],1+int(np.hypot(*(d[i+1,:2]-d[i,:2]))/.5)) for i in range(len(d)-1)]) for d in s.discrete])); P=np.array(P)-bed/2; best=None
    for q in range(4):
        c,s_=[(1,0),(0,1),(-1,0),(0,-1)][q]; e=np.median(K.query(P@np.array([[c,s_],[-s_,c]])+bed/2)[0]); best=min(best or (9e9,0,0),(e,c,s_))
    assert best[0]<.6,best; return np.array([[best[1],best[2]],[-best[2],best[1]]])
def podpory(k,mm,bed,c=1.6):
    c_,pl_=k.rsplit('_',1); z=zipfile.ZipFile(X[c_]['plik']+'.gcode.3mf'); t=z.read(f'Metadata/plate_{pl_}.gcode').decode('utf8','ignore'); x=y=zz=0.; on=False; S=set(); Q=np.eye(2)
    for l in t.splitlines():
        if l.startswith('; FEATURE:'): on='upport' in l; continue
        if l[:3] in('G1 ','G0 ','G2 ','G3 '):
            a=dict(re.findall(r'([XYZE])(-?\d*\.?\d+)',l)); nx,ny=float(a.get('X',x)),float(a.get('Y',y)); zz=float(a.get('Z',zz))
            if on and 'E' in a and float(a['E'])>0 and('X' in a or 'Y' in a):
                n=int(math.hypot(nx-x,ny-y)/1)+1
                for i in range(n+1): w=(np.array([x+(nx-x)*i/n,y+(ny-y)*i/n])-bed/2)@Q+bed/2; S.add((int(w[0]//c),int(w[1]//c),int((zz-.05)//c)))
            x,y=nx,ny
    if not S: return None,0
    A=np.array(sorted(S)); I=np.eye(4); B=[]
    from itertools import groupby      # slupki w Z laczone w jeden prostopadloscian
    for (i,j),g in groupby(A.tolist(),lambda q:(q[0],q[1])):
        g=[q[2] for q in g]; s=p=g[0]
        for q in g[1:]+[10**6]:
            if q>p+1: b=trimesh.creation.box((c,c,(p-s+1)*c)); b.apply_translation(((i+.5)*c,(j+.5)*c,(s+p+1)/2*c)); B.append(b); s=q
            p=q
    return trimesh.util.concatenate(B),len(S)
def rys(k,it,bed,PX=1300):
    m0=trimesh.load(f'cache/plyty/{k}.stl',force='mesh'); m0.merge_vertices(); sup,n=podpory(k,m0,bed); H=m0.bounds[1][2]
    a,e=math.radians(-68),math.radians(48); d=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); x=np.cross([0,0,1],d); x/=np.linalg.norm(x); y=np.cross(d,x)
    cor=np.array([[i,j,h] for i in(0,bed) for j in(0,bed) for h in(-3,0)]+[[*m0.bounds[1]]]+[[m0.bounds[0][0],m0.bounds[1][1],H]]); u,v=cor@x,cor@y; c0,c1=(u.min()+u.max())/2,(v.min()+v.max())/2; w=(u.max()-u.min())*1.03; h=(v.max()-v.min())*1.05; PY=int(PX*h/w)
    P=np.eye(4); P[:3,0]=x; P[:3,1]=y; P[:3,2]=d; P[:3,3]=x*c0+y*c1+d*900
    s=pyrender.Scene(bg_color=[255]*4,ambient_light=[.42]*3); bb=trimesh.creation.box((bed,bed,3)); bb.apply_translation((bed/2,bed/2,-1.55)); G=[]
    for q in range(0,bed+1,20):
        for r in(0,1): g=trimesh.creation.box((bed,.5,.1) if r else (.5,bed,.1)); g.apply_translation((bed/2,q,0) if r else (q,bed/2,0)); G.append(g)
    for m,cl in((bb,'#e6e9ec'),(trimesh.util.concatenate(G),'#b9c0c6'),(m0,'#f0852b'))+(((sup,'#7fb8ea'),) if sup else ()): s.add(pyrender.Mesh.from_trimesh(m,smooth=False,material=mat(cl)))
    s.add(pyrender.OrthographicCamera(xmag=w/2,ymag=h/2,znear=1,zfar=2500),pose=P)
    for da,de,I in((25,20,2.3),(-50,35,1.5),(150,40,.6)):
        a2,e2=a+math.radians(da),min(e+math.radians(de),1.5); q=np.array([math.cos(e2)*math.cos(a2),math.cos(e2)*math.sin(a2),math.sin(e2)]); B=np.eye(4); xx=np.cross([0,0,1.],q); xx/=np.linalg.norm(xx); B[:3,0]=xx; B[:3,1]=np.cross(q,xx); B[:3,2]=q; s.add(pyrender.DirectionalLight(intensity=I),pose=B)
    R=pyrender.OffscreenRenderer(PX*2,PY*2); im,z=R.render(s); R.delete(); im=im.astype(float); z=np.where(z>0,2501-5000/np.maximum(z,1e-6),0) if False else z
    g=(np.abs(np.roll(z,1,0)+np.roll(z,-1,0)-2*z)+np.abs(np.roll(z,1,1)+np.roll(z,-1,1)-2*z)); g=g>1.6; im[g]*=.3
    I_=Image.fromarray(im.clip(0,255).astype('uint8')).resize((PX,PY),Image.LANCZOS); D=ImageDraw.Draw(I_); f=F(20); seen={}; pr=lambda q:(PX/2+(q@x-c0)/w*PX,PY/2-(q@y-c1)/h*PY); used=[]
    names=[q[0] for q in it]
    for (n_,s_,b) in it:
        seen[n_]=seen.get(n_,0)+1
        if names.count(n_)>4 and seen[n_]!=(names.count(n_)+1)//2: continue
        b=np.array(b); X_,Y_=pr(np.array([(b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,b[1][2]])); t=n_.split('/')[-1]+(f' ×{names.count(n_)}' if names.count(n_)>4 else ''); L=D.textlength(t,font=f)+10; bx=[min(max(X_-L/2,2),PX-L-2),Y_-14]
        while any(abs(bx[1]-q[1])<30 and bx[0]<q[0]+q[2] and q[0]<bx[0]+L for q in used): bx[1]+=6
        used.append((*bx,L)); 
        if abs(bx[1]-Y_+14)>20: D.line((X_,Y_,bx[0]+L/2,bx[1]+14),fill='#111',width=2)
        D.rectangle((bx[0],bx[1],bx[0]+L,bx[1]+28),fill='#fffde8',outline='#333'); D.text((bx[0]+5,bx[1]+2),t,fill='#111',font=f)
    X_,Y_=pr(np.array([bed/2,0,0])); t=f'przód stołu {bed} × {bed} mm, kratka 20 mm'; D.text((X_-D.textlength(t,font=f)/2,PY-26),t,fill='#444',font=f)
    I_.quantize(128).save(f'{O}/{k}.png',optimize=True); print(k,len(it),'podpory' if sup else 'bez podpor',n,flush=True); return bool(sup)
if __name__=='__main__':
    r=json.load(open('cache/plyty/podp.json')) if os.path.exists('cache/plyty/podp.json') else {}
    for c,v in X.items():
        for i,p in enumerate(v['plates']):
            k=f'{c}_{i+1}'
            if sys.argv[1:] and k not in sys.argv[1:] or not os.path.exists(X[c]['plik']+'.gcode.3mf'): continue
            r[k]=rys(k,p,v['bed'])
    json.dump(r,open('cache/plyty/podp.json','w'))
