# Obrazy calej drukarki z cache/final_mesh.json (pyrender). .venv-cad/Scripts/python.exe widoki.py
import json,numpy as np,trimesh,pyrender,math,os
T=json.load(open('cache/final_mesh.json')); O='raport/widoki_final'; os.makedirs(O,exist_ok=True)
C={'Rama':'#b9c0c7','Katowniki':'#8f979f','Szyny':'#5b6470','Mocowania':'#f0852b','Silniki':'#33373d','Rolki':'#d8dde2','Paski':'#101010','Os Z stale':'#5b6470','Ruch Y':'#f0852b','Ruch XY':'#4a90c2','Ruch Z':'#5b6470','Krancowki':'#1f9d55','Dodatki':'#1f9d55','Nozki':'#f0852b','Plaskowniki':'#7a8a99','Kable':'#2a6fbf','Elektronika':'#f0852b','Elektronika wzory':'#2c5d3f'}
def col(k):
    g,l=k.split('|',1)
    if l.startswith('NEW') or 'docisk' in l: return '#f0852b'
    if 'belka' in l: return '#23262a'
    if 'pasek' in l: return '#101010'
    if l=='stol': return '#d9a441'
    if l.startswith('rama stolu'): return '#b9c0c7'
    if l.startswith(('wozek','szyna','rolka')): return '#5b6470'
    if l.startswith('przelacznik'): return '#c0392b'
    if l.startswith('kolo'): return '#c9ced4'
    return C[g]
M={}
for k,(v,f) in T.items():
    if not f: continue
    m=trimesh.Trimesh(v,f,process=False); c=[int(col(k)[i:i+2],16)/255 for i in(1,3,5)]
    M[k]=pyrender.Mesh.from_trimesh(m,smooth=False,material=pyrender.MetallicRoughnessMaterial(baseColorFactor=[q**2.2 for q in c]+[1],metallicFactor=.1,roughnessFactor=.75))
r=pyrender.OffscreenRenderer(1600,1200)
def shot(name,tgt,az,el,w,skip=lambda k:False,ortho=True):
    s=pyrender.Scene(bg_color=[255,255,255,255],ambient_light=[.38]*3)
    for k,m in M.items():
        if not skip(k): s.add(m)
    a,e=math.radians(az),math.radians(el); d=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); up=np.array([0,0,1.]) if abs(el)<89 else np.array([0,1.,0])
    x=np.cross(up,d); x/=np.linalg.norm(x); y=np.cross(d,x); P=np.eye(4); P[:3,0]=x; P[:3,1]=y; P[:3,2]=d; P[:3,3]=np.array(tgt)+d*2000
    s.add(pyrender.OrthographicCamera(xmag=w/2*4/3,ymag=w/2,znear=1,zfar=5000),pose=P)
    for da,de,i in((25,20,2.6),(-50,35,1.6),(150,40,.7)):
        a2,e2=a+math.radians(da),min(e+math.radians(de),1.5); q=np.array([math.cos(e2)*math.cos(a2),math.cos(e2)*math.sin(a2),math.sin(e2)]); L=np.eye(4); xx=np.cross([0,0,1.],q); xx/=np.linalg.norm(xx); L[:3,0]=xx; L[:3,1]=np.cross(q,xx); L[:3,2]=q; s.add(pyrender.DirectionalLight(intensity=i),pose=L)
    im,_=r.render(s,flags=pyrender.RenderFlags.SHADOWS_DIRECTIONAL*0); from PIL import Image; Image.fromarray(im).save(f'{O}/{name}.png'); print(name)
c=(255,-255,310); top=lambda k:k.startswith('Rama') and k.split()[-1] in('Body001','Body003','Body005','Body008','Body011','Body013','Body158','Body159','Body160','Body161') and min(p[2] for p in T[k][0])>590
shot('01_izo_przod',c,-125,22,980); shot('02_izo_tyl',c,55,22,980)
shot('03_gora',c,-90,90,640,lambda k:top(k) or 'przewod' in k); shot('04_przod',c,-90,0,900); shot('05_bok',c,180,0,900)
hid=lambda k:top(k) or 'przewod' in k
shot('06_naroznik_RL',(20,-50,520),-150,40,210,hid); shot('07_naroznik_RR',(490,-50,520),-30,40,210,hid)
shot('08_naroznik_FL',(20,-470,510),200,30,210,hid); shot('09_naroznik_FR',(490,-470,510),-20,30,210,hid)
shot('10_os_Z',(255,-255,330),-125,-22,520,lambda k:k.startswith(('Ruch Y','Ruch XY','Paski','Mocowania','Silniki','Rolki','Katowniki','Dodatki','Krancowki','Plask')))
shot('11_elektronika',(255,0,300),70,12,640); shot('12_zacisk_paska',(256,-255,518),-60,25,110,lambda k:hid(k) or '4010' in k or 'product' in k or 'Dragon' in k); shot('13_nozka',(10,-500,-20),-130,15,190)
