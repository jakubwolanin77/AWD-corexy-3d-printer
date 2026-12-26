# Symulacja ruchu na zlozenie_v2.FCStd: siatka X/Y/Z, zakresy do pierwszego styku, luzy. freecadcmd symulacja.py
import sys,os,traceback,time; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
sys.stdout.reconfigure(encoding='utf-8'); t0=time.time()
def P(*a): print('>>',*a)
X0,Y0=99.9,-441.5; NX,NY=256.9,-274.42; NOZ=491.70; DY=(-158.4,137.3)
S350=os.environ.get('SRUBA')=='350'   # domyslnie sruby Tr8 400 mm
SONDA=20.0      # zachowawczy obrys BLTouch: 20 mm poza glowice z obu stron w X
def bb(s): b=s.BoundBox; return [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]
def gap(a,b,d=(0,0,0)): return max(max(b[i]-(a[i+3]+d[i]),(a[i]+d[i])-b[i+3]) for i in range(3))
OUT={'luzy':{},'kolizje':[],'mapa':[]}
try:
    doc=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); G={}
    for g in doc.Objects:
        if g.TypeId=='App::DocumentObjectGroup': G[g.Label]={o.Label:o.Shape for o in g.Group}
    ST={}
    for g in('Rama','Szyny','Mocowania','Silniki','Rolki','Paski','Os Z stale','Krancowki','Dodatki','Katowniki'):
        for k,s in G[g].items(): ST[k]=(s,bb(s))
    MY={k:(s,bb(s)) for k,s in G['Ruch Y'].items()}; MX={}
    for k,s in G['Ruch XY'].items():
        if 'solid' in k or 'Blower' in k or '14HR' in k or 'housing' in k or 'Part 50' in k: s=box(*bb(s))      # pudelka: wynik zachowawczy
        elif 'needle' in k or 'insert' in k or 'screw' in k or 'idler' in k or 'shaft' in k or 'thumb' in k: continue
        MX[k]=(s,bb(s))
    MZ={k:(s,bb(s)) for k,s in G['Ruch Z'].items()}
    BG={k:ST.pop(k) for k in list(ST) if k.startswith('pasek') and k.endswith('gantry')}
    def paski(dy):   # odcinki kolo-gantry koncza sie na rolce, ktora jedzie z gantry
        r={}
        for k,(s,b) in BG.items(): c=list(b); c[4 if k[6:8] in('FR','FL') else 1]+=dy; r[k]=(box(*c),c)
        return r
    skipY=lambda m,o:(m.startswith('wozek') and o.startswith(('szyna','zderzak'))) or ('pasek' in o and m.startswith(('rolka','pasek X'))) or (m.startswith('uchwyt') and o=='przelacznik_Y')
    skipX=lambda m,o:(o in('belka karbonowa','szyna X') or o.startswith('pasek X'))
    skipZ=lambda m,o:(m.startswith('wozek Z') and o.startswith('szyna Z')) or (m.startswith('nakretka') and o.startswith('sruba'))
    def check(M,S,d,tag,lim=6,skip=lambda m,o:False,rec=True):
        hitn=[]
        for m,(s,b) in M.items():
            for o,(q,c) in S.items():
                if skip(m,o): continue
                g=gap(b,c,d)
                if g>=min(lim,OUT['luzy'].get((m,o),(lim,))[0]) and g>0: continue
                t=s.copy(); t.translate(V(*d)); 
                v=t.common(q).Volume if g<0 else 0
                if v>.3: hitn.append((m,o,round(v,1))); 
                elif rec:
                    e=t.distToShape(q)[0]
                    if e<OUT['luzy'].get((m,o),(lim,))[0]: OUT['luzy'][(m,o)]=(round(e,2),tag)
        if rec: OUT['kolizje']+=[(tag,)+h for h in hitn]
        return hitn
    part=os.environ.get('CZ','A')
    ys=[DY[0]]+[round(DY[0]+(DY[1]-DY[0])*i/15,2) for i in range(1,15)]+[DY[1]]
    if part=='A':
        n=0
        for dy in ys:
            check(MY,{**ST,**paski(dy)},(0,dy,0),'Y=%.0f'%(NY+dy-Y0),skip=skipY); n+=1
            S2={**ST,**{k:(None,None) for k in()}}
            MYt={}
            for k,(s,b) in MY.items(): t=s.copy(); t.translate(V(0,dy,0)); MYt[k]=(t,bb(t))
            for x in[0]+list(range(20,320,20))+[319]:
                if x==0 and dy!=DY[1]: x=1
                check(MX,ST,(X0+x-NX,dy,0),'X=%d Y=%.0f'%(x,NY+dy-Y0),lim=4,skip=lambda m,o:o.startswith('przelacznik')); check(MX,paski(dy),(X0+x-NX,dy,0),'X=%d Y=%.0f'%(x,NY+dy-Y0),lim=4); n+=1
                check(MX,MYt,(X0+x-NX,dy,0),'X=%d Y=%.0f'%(x,NY+dy-Y0),lim=4,skip=skipX)
        P('polozen XY',n)
    if part=='B':   # mapa: skrajne X do styku dla kazdego Y; takze z obrysem sondy
        hb=[min(b[0] for _,b in MX.values()),min(b[1] for _,b in MX.values()),max(b[3] for _,b in MX.values()),max(b[4] for _,b in MX.values())]
        z0=min(b[2] for _,b in MX.values()); h=MX[[k for k in MX if 'solid' in k][0]][1]
        sond={'sonda L':[h[0]-SONDA,h[1],NOZ+2,h[0],h[4],NOZ+45],'sonda P':[h[3],h[1],NOZ+2,h[3]+SONDA,h[4],NOZ+45]}
        P('obrys glowicy wzgledem dyszy X %.1f..%.1f Y %.1f..%.1f'%(hb[0]-NX,hb[2]-NX,hb[1]-NY,hb[3]-NY))
        MS={**MX,**{k:(box(*v),v) for k,v in sond.items()}}
        for dy in ys:
            row=[round(NY+dy-Y0,1)]; MYt={}
            for k,(s,b) in MY.items(): t=s.copy(); t.translate(V(0,dy,0)); MYt[k]=(t,bb(t))
            OBS={k:v for k,v in {**ST,**paski(dy),**MYt}.items() if not(k in('belka karbonowa','szyna X') or k.startswith(('pasek X','przelacznik'))) }
            for M in(MX,MS):
                for sg in(-1,1):
                    lim=None
                    for i in range(0,80):
                        x=(0 if sg<0 else 300)+sg*i*2
                        r=check(M,OBS,(X0+x-NX,dy,0),'',rec=False)
                        if r: lim=(x-sg*2,r[0][0],r[0][1]); break
                    row.append(lim or (x,'brak styku',''))
            OUT['mapa'].append(row); P(row)
    if part=='C':
        m0=MZ['stol'][1][5]; tops=[NOZ-.2]+[round(NOZ-20*i,1) for i in range(1,15 if S350 else 17)]+[205.7 if S350 else 162.7,NOZ+1.3]
        for zt in tops: check(MZ,ST,(0,0,zt-m0),'stol z=%.0f mm pod dysza'%(NOZ-zt),skip=skipZ)
        P('polozen Z',len(tops))
        # stol u gory i caly ruch glowicy / gantry; takze trzpien BLTouch 5 mm pod dysza
        d=NOZ-.2-m0; Mt={}
        for k,(s,b) in MZ.items():
            if b[5]+d>NOZ-45: t=s.copy(); t.translate(V(0,0,d)); Mt[k]=(t,bb(t))
        pins={'trzpien %+d'%ox:(box(NX+ox-7,NY-14,NOZ+2,NX+ox+7,NY+14,NOZ+40),None) for ox in(-20,20)}; pins={k:(s,bb(s)) for k,(s,_) in pins.items()}
        for dy in ys:
            check(MY,Mt,(0,dy,0),'stol pod dysza, Y=%.0f'%(NY+dy-Y0),lim=8)
            for x in range(0,320,40): check({**{k:v for k,v in MX.items() if v[1][2]<NOZ+12},**pins},{k:v for k,v in Mt.items() if k!='stol'},(X0+x-NX,dy,0),'stol pod dysza X=%d Y=%.0f'%(x,NY+dy-Y0),lim=4)
        # wysuniety trzpien przechodzi nad stalymi czesciami wokol stolu
        pin={'trzpien wysuniety %+d'%ox:(box(NX+ox-2,NY-2,NOZ-5,NX+ox+2,NY+2,NOZ),None) for ox in(-20,20)}; pin={k:(s,bb(s)) for k,(s,_) in pin.items()}
        for dy in ys:
            for x in range(0,320,20): check(pin,ST,(X0+x-NX,dy,0),'X=%d Y=%.0f'%(x,NY+dy-Y0),lim=4)
    for h in OUT['kolizje'][:25]: P('KOLIZJA',h)
    P(part,'kolizji',len(OUT['kolizje']),'czas %.0f s'%(time.time()-t0))
    for k,v in sorted(OUT['luzy'].items(),key=lambda e:e[1][0])[:32]: P('LUZ',v[0],'|',*k,'|',v[1])
    json.dump({'luzy':[[a,b,c,d] for (a,b),(c,d) in OUT['luzy'].items()],'kolizje':OUT['kolizje'],'mapa':OUT['mapa']},open(os.path.join(W,'cache','sym_%s.json'%part),'w'))
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
