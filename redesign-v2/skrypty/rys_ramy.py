import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Polygon
A='#b9c0c7'; O='#f0852b'; B='#2166ac'
fig,x=plt.subplots(2,3,figsize=(17,11.5),dpi=110); x=x.ravel()
def pr(a,x0,y0,w,h,c=A): a.add_patch(R((x0,y0),w,h,fc=c,ec='#444',lw=.8))
def dim(a,p,q,t,off=(0,0),c=B): a.annotate('',p,q,arrowprops=dict(arrowstyle='<->',color=c,lw=1.8)); a.text((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1],t,color=c,fontsize=13,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=1))
def ring(a,W,H,l=490):
    for X in(0,W-20): pr(a,X,0,20,H)
    for Y in(0,H-20): pr(a,20,Y,W-40,20)
a=x[0]; ring(a,530,530)
for X,Y,s,t in((0,0,1,1),(530,0,-1,1),(0,530,1,-1),(530,530,-1,-1)): a.add_patch(Polygon([(X-8*s,Y-8*t),(X+90*s,Y-8*t),(X+90*s,Y),(X,Y),(X,Y+90*t),(X-8*s,Y+90*t)],fc=O,ec='#444'))
dim(a,(0,0),(530,530),'749,5',(60,-10)); dim(a,(0,530),(530,0),'749,5',(-60,-10)); a.set_title('1–3. Pierścień dolny i górny (z góry)\n4 narożniki od zewnątrz, przekątne równe do 0,5 mm')
a=x[1]; ring(a,530,620); dim(a,(0,0),(530,620),'815,7',(70,0)); dim(a,(0,620),(530,0),'815,7',(-70,0)); a.set_title('4. Każdy z czterech boków\nprzekątne równe do 0,5 mm')
a=x[2]; ring(a,530,620); pr(a,20,480,490,20)
for X in(24,476): pr(a,X,500,30,100,O)
dim(a,(265,500),(265,600),'100,00',(62,0)); dim(a,(340,0),(340,500),'500 do góry profilu',(0,0)); a.set_title('5. Środkowy profil przedni i tylny\nwzorzec wysokosc_X_100.00')
a=x[3]; ring(a,530,620); pr(a,20,461.5,490,20)
for X in(24,476): pr(a,X,481.5,30,118.5,O)
dim(a,(265,481.5),(265,600),'118,50',(62,0)); dim(a,(340,0),(340,481.5),'481,5 do góry profilu',(0,0)); a.set_title('6. Środkowy profil lewy i prawy\nwzorzec wysokosc_Y_118.50')
a=x[4]
for X in(0,510): pr(a,X,0,20,530); pr(a,X+2.5,68.6,15,400,'#5b6470')
for X in(0,510):
    for Y in(120,390): pr(a,X-4,Y,28,24,O)
dim(a,(70,468.6),(70,500),'31,5',(38,0)); a.plot([20,85],[468.6]*2,c=B,lw=.8); a.plot([20,85],[500]*2,c=B,lw=.8); pr(a,-3,500,26,30,'#8f979f'); pr(a,507,500,26,30,'#8f979f'); a.text(265,265,'szyny MGN15\nna górze profili',ha='center',fontsize=12); a.set_title('7–8. Szyny Y (z góry, tył na górze)\nsiodła centrują szynę, M3 od środka na zewnątrz')
a=x[5]
for X in(0,510): pr(a,X,0,20,530); pr(a,X+2.5,68.6,15,400,'#5b6470')
for Y,al in((90,1),(250,.45),(425,.45)): a.add_patch(R((-6,Y),542,22,fc=O,ec='#444',alpha=al))
dim(a,(10,160),(520,160),'510,1 między osiami'); a.annotate('',(265,415),(265,125),arrowprops=dict(arrowstyle='->',lw=2.5,color='#555')); a.set_title('9. Równoległość szyn\nlistwa rozstaw_szyn: przód, środek, tył bez siły')
for a in x: a.set_aspect('equal'); a.autoscale_view(); a.margins(.04); a.axis('off')
fig.suptitle('Skręcanie ramy z przyrządami (wymiary w mm; pomarańczowe: wydruki)',fontsize=16); fig.tight_layout(); fig.savefig('raport/skrecanie_ramy.png')
