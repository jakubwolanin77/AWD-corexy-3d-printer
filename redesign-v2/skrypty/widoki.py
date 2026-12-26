# Obrazy calej drukarki z cache/zlozenie_mesh.json (pyrender). .venv-cad/Scripts/python.exe widoki.py
import json,numpy as np,trimesh,pyrender,math,os
T=json.load(open('cache/zlozenie_mesh.json')); O='raport/widoki'; os.makedirs(O,exist_ok=True)
C={'Rama':'#b9c0c7','Katowniki':'#8f979f','Szyny':'#5b6470','Mocowania':'#f0852b','Silniki':'#33373d','Rolki':'#d8dde2','Paski':'#101010','Os Z stale':'#5b6470','Ruch Y':'#f0852b','Ruch XY':'#4a90c2','Ruch Z':'#5b6470','Krancowki':'#1f9d55','Dodatki':'#1f9d55'}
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
shot('01_izo_przod_lewo',c,-125,25,900); shot('02_izo_tyl_prawo',c,50,25,900)
shot('03_z_gory',c,-90,90,620,lambda k:top(k)); shot('04_z_przodu',c,-90,0,700); shot('05_z_boku',c,0,0,700)
hid=lambda k:top(k)
shot('06_naroznik_RL',(25,-60,510),-60,35,190,hid); shot('07_naroznik_RR',(485,-60,510),-120,35,190,hid)
shot('08_naroznik_FL',(25,-460,510),60,35,190,hid); shot('09_naroznik_FR',(485,-460,510),120,35,190,hid)
shot('10_podparcie_stolu',(255,-255,330),-125,-22,480,lambda k:k.startswith(('Ruch Y','Ruch XY','Paski','Mocowania','Silniki','Rolki','Katowniki','Dodatki','Krancowki')))
shot('11_krancowki',(45,-110,495),-40,30,170,hid)
