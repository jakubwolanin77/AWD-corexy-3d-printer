import json,glob,numpy as np,cadquery as cq,os; os.environ.setdefault('PYOPENGL_PLATFORM','')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from mpl_toolkits.mplot3d.art3d import Poly3DCollection
T=json.load(open('cache/zlozenie_mesh.json')); C=json.load(open('cache/krzywe.json'))
new={os.path.basename(f)[:-5]:cq.importers.importStep(f).val().tessellate(.3) for f in glob.glob('cache/swiat/*.step')}
def draw(fn,ele,az,lim,sel,tit):
    fig=plt.figure(figsize=(12,11)); ax=fig.add_subplot(projection='3d',proj_type='ortho'); L=np.array([1,-.6 if az<0 else .8,1.2]); L=L/np.linalg.norm(L)
    def ad(v,f,c,a=1):
        v=np.array(v); t=v[np.array(f)]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; s=.45+.55*abs(n@L); col=np.c_[np.outer(s,matplotlib.colors.to_rgb(c)),np.full(len(s),a)]; ax.add_collection3d(Poly3DCollection(t,facecolors=col,linewidths=0))
    for k,(v,f) in T.items():
        if sel(k): ad(v,f,'#c9ccd1' if k.startswith('Rama') else '#8b919b')
    for k,(v,f) in new.items():
        c='#2c7a4b' if k in('atrapa_Octopus','atrapa_Pi') else '#55585f' if k.startswith('atrapa') else '#e07b1f'; ad([(p.x,p.y,p.z) for p in v],f,c)
    for c in C:
        p=np.array(c['p'])
        if c['d'][0]==0: ax.plot(*p.T,color='#1f5fbf' if c['typ']=='glowica' else '#b3202c',lw=2)
    ax.set_xlim(*lim[0]);ax.set_ylim(*lim[1]);ax.set_zlim(*lim[2]);ax.set_box_aspect([np.ptp(q) for q in lim]);ax.view_init(ele,az);ax.set_axis_off();ax.set_title(tit);fig.tight_layout();fig.savefig(fn,dpi=110);plt.close(fig)
draw('raport/elektronika_tyl.png',12,70,((-60,560),(-200,120),(0,640)),lambda k:k.startswith('Rama') or 'RL_' in k or 'RR_' in k or 'silnik R' in k,'Elektronika za tyłem ramy, widok z tyłu')
draw('raport/kable_ruch.png',8,-20,((-60,560),(-530,120),(0,900)),lambda k:k.startswith(('Rama','Ruch Z','Ruch XY','Dodatki|prow','Os Z')),'Łuk głowicy (niebieski) i pętla stołu (czerwona)')
