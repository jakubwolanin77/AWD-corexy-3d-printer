import json,sys,math
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
def iso(ax,items,az=-55,el=28,only=None):
    a,e=math.radians(az),math.radians(el)
    R=np.array([[-math.sin(a),math.cos(a),0],[-math.sin(e)*math.cos(a),-math.sin(e)*math.sin(a),math.cos(e)],[math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]])
    P=[];D=[];C=[]
    for (v,f),col in items:
        if not f: continue
        v=np.array(v)@R.T; t=v[np.array(f)]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1); n=n/np.maximum(l,1e-9)[:,None]
        s=.45+.55*np.clip(np.abs(n@np.array([.35,.5,.79])),0,1); k=n[:,2]>0
        P+=list(t[k][:,:,:2]); D+=list(t[k][:,:,2].mean(1)); c=np.array(matplotlib.colors.to_rgb(col)); C+=list(c[None]*s[k][:,None])
    o=np.argsort(D); pc=PolyCollection([P[i] for i in o],facecolors=[C[i] for i in o],edgecolors=[C[i] for i in o],linewidths=.2); ax.add_collection(pc); ax.set_aspect('equal'); ax.autoscale_view(); ax.axis('off')
def sheet(T,names,fn,ttl,views={}):
    n=len(names); c=min(4,n); r=-(-n//c); fig,x=plt.subplots(r,c,figsize=(4.6*c,4.3*r),dpi=110); x=np.atleast_1d(x).ravel()
    for a in x: a.axis('off')
    for a,k in zip(x,names): iso(a,[(T[k],'#e08a3c')],*views.get(k,(-55,28))); a.set_title(k.split('|')[-1],fontsize=11)
    fig.suptitle(ttl); fig.tight_layout(); fig.savefig(fn); print(fn)
if __name__=='__main__':
    w=sys.argv[1]
    if w=='xy':
        T=json.load(open('cache/parts_mesh_v2.json'))
        sheet(T,[k for k in T if k.startswith('Mocowania')],'czesci_xy.png','Mocowania XY v2',{'Mocowania|FL_mocowanie':(35,20),'Mocowania|FR_mocowanie':(140,20)})
        col={'Rama':'#b8bec4','Szyny':'#6b7280','Mocowania':'#e08a3c','Gantry':'#7fb3d5','Silniki':'#555a66','Rolki':'#2e7d32','Paski':'#111111'}
        fig,x=plt.subplots(1,2,figsize=(18,9),dpi=110)
        for a,(az,el) in zip(x,((-60,35),(130,35))):
            iso(a,[(m,col[k.split('|')[0]]) for k,m in T.items() if not(k.startswith('Rama') and max(p[2] for p in m[0])<470) and not(k.startswith('Rama') and min(p[2] for p in m[0])>590)],az,el)
        x[0].set_title('Od przodu z prawej'); x[1].set_title('Od tyłu z lewej'); fig.suptitle('Złożenie XY (górny pierścień ramy ukryty)'); fig.tight_layout(); fig.savefig('zlozenie_xy.png')
    if w=='jigs':
        T=json.load(open('cache/jigs_mesh.json')); sheet(T,list(T),'przyrzady/przyrzady.png','Przyrządy do ramy',{'narozny_3x90':(35,30)})

    if w=='z':
        T=json.load(open('cache/z_mesh_400.json')); T.update({k:v for k,v in json.load(open('cache/z_mesh.json')).items() if k.startswith('Z|') and 'ramie' not in k}); sheet(T,[k for k in T if k.startswith('Z|') and 'praw' not in k],'os_Z/czesci_Z.png','Oś Z v2 (prawe części to lustro lewych)')
        fig,x=plt.subplots(1,2,figsize=(18,9),dpi=110)
        for a,(az,el) in zip(x,((-60,18),(120,18))): iso(a,[(m,'#e08a3c' if 'NEW' in k else '#b8bec4' if 'rofile' in k.lower() or 'Body' in k and 'rama' not in k else '#7fb3d5' if 'rama' in k or 'stol' in k else '#555a66') for k,m in T.items() if k.startswith('ASM') and 'XY' not in k],az,el)
        fig.suptitle('Oś Z w połowie skoku'); fig.tight_layout(); fig.savefig('os_Z/zlozenie_Z.png')
    if w=='pasek':
        T=json.load(open('cache/clamp_mesh.json')); sheet(T,list(T),'pasek_X/zacisk.png','Zacisk paska X',{k:(60,25) for k in T})
