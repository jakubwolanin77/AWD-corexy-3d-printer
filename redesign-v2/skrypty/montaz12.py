# Etap 12: montaz krok po kroku. Kazda czesc wsuwana (kroki 3 mm) przy juz zalozonych; dostep: leb fi 9 i klucz 4 mm (fi 5, dl. 60) z zewnatrz. freecadcmd montaz12.py
import sys,os,glob,traceback; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
sys.stdout.reconfigure(encoding='utf-8')
def pr(*a): print('>>',*a); sys.stdout.flush()
try:
    d=App.openDocument(os.path.join(W,'zlozenie_v2.FCStd')); S={}
    for G in d.Objects:
        if G.TypeId=='App::DocumentObjectGroup':
            for o in G.Group: S[o.Label.replace('NEW ','')]=(G.Label,o.Shape)
    for f in glob.glob(os.path.join(W,'cache','swiat','*.step')): s=Part.Shape(); s.read(f); S[os.path.basename(f)[:-5]]=('nowe',s)
    X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1); on={}
    def sel(*p): return [k for k in S if any(k.startswith(q) for q in p)]
    def put(ks): on.update({k:S[k][1] for k in ks})
    def hits(s,skip=()):
        r=[]
        for k,o in on.items():
            if k in skip: continue
            if s.BoundBox.intersect(o.BoundBox):
                v=s.common(o).Volume
                if v>1.5: r.append((k,round(v,1)))
        return r
    bad=0
    def krok(n,ks,path,ign=()):     # path: lista (wektor,dlugosc) od miejsca docelowego na zewnatrz
        global bad
        ks=[k for k in ks if k not in on]; 
        if not ks: pr('BRAK CZESCI',n); bad+=1; return
        base=V(0,0,0); start={k:dict(hits(S[k][1])) for k in ks}; res='wolne'
        for v,L in path:
            for i in range(1,int(L/3)+1):
                t=base+v*(3*i)
                for k in ks:
                    s=S[k][1].copy(); s.translate(t); h=[(a,q) for a,q in hits(s,ign) if q>start[k].get(a,0)+1.5]
                    if h: res='BLOKADA %s po %d mm w kierunku (%.0f,%.0f,%.0f): %s'%(k,3*i,v.x,v.y,v.z,h[:2]); break
                if res!='wolne': break
            if res!='wolne': break
            base=base+v*L
        w=[(k,start[k]) for k in ks if start[k]]
        if res!='wolne': bad+=1
        pr('%-44s %s%s'%(n,res,(' | styk w miejscu: %s'%w) if w else '')); put(ks)
    def klucz(n,own,pts,L=60):
        global bad
        for p,dr in pts:
            p=V(*p); dr=V(*dr); a=Part.makeCylinder(4.5,6,p,dr); b=Part.makeCylinder(2.5,L,p+dr*5,dr)
            ha=hits(a); hb=[q for q in hits(b)]
            if ha or hb: bad+=1; pr('   KLUCZ %s (%.0f,%.0f,%.0f): leb %s klucz %s'%(n,p.x,p.y,p.z,ha,hb))
        pr('   klucz %-38s %d srub sprawdzonych'%(n,len(pts)))
    # katowniki, ktore wchodza w nowe czesci
    cz=[k for k in S if S[k][0] in('Mocowania','Os Z stale','Dodatki','Krancowki','nowe')]; nk=[]
    for r in R:
        if len(r['parents'])>1 and r['parents'][1]=='Angle brackets' and 'orner' in r['label']:
            s=sh(r['name']).copy(); b=s.BoundBox; yb=455<b.Center.z<480 and (b.Center.x<9 or b.Center.x>502)
            if yb: s.translate(V(0,0,-18.5))
            c=[k for k in cz if S[k][1].BoundBox.intersect(s.BoundBox) and S[k][1].common(s).Volume>.5]
            b=s.BoundBox
            if c or 440<b.Center.z<505: nk.append((r['label'],'pod profil Y, 18.5 nizej' if yb else '',round(b.Center.x),round(b.Center.y),round(b.Center.z),c))
    for q in nk: pr('KATOWNIK do zdjecia/przeniesienia',q)
    KZ=('Corner038','Corner044','Corner045','Corner046','Corner047'); put(sel('Profile','Corner'))
    krok('szyny Y',sel('szyna L','szyna P'),[(Z,60),(Y,0)]); 
    krok('szyna Z lewa',['szyna Z L'],[(Y,60)]); krok('szyna Z prawa',['szyna Z P'],[(Y,60)]); krok('szyna Z tyl',['szyna Z T'],[(Y*-1,60)])
    krok('silnik Z lewy',['Z_silnik_lewy','silnik Z L'],[(Z,6),(X+Y,120)]); klucz('silnik Z lewy',0,[((x,-510.1,29),(0,0,1)) for x in(38,88)]+[((0,y,29),(0,0,1)) for y in(-485,-420)]); klucz('silnik Z lewy z boku, ISO 7380',0,[((18.2,y,10),(1,0,0)) for y in(-468,-416)],15)
    krok('silnik Z prawy',['Z_silnik_prawy','silnik Z P'],[(Z,6),(X*-1+Y,120)]); klucz('silnik Z prawy',0,[((x,-510.1,29),(0,0,1)) for x in(472,422)]+[((510.1,y,29),(0,0,1)) for y in(-485,-420)]); klucz('silnik Z prawy z boku, ISO 7380',0,[((491.9,y,10),(-1,0,0)) for y in(-468,-416)],15)
    krok('silnik Z tyl',['Z_silnik_tyl','silnik Z T'],[(Z,6),(Y*-1,150)]); klucz('silnik Z tyl',0,[((x,0,29),(0,0,1)) for x in(246,276)]+[((x,-19,10),(0,-1,0)) for x in(246,276)])
    krok('nozki',sel('nozka_','stopa_'),[(Z*-1,90)])
    # XY
    krok('uchwyty gantry na wozkach',sel('wozek L','wozek P','uchwyt L','uchwyt P','belka','szyna X','rolka gantry','pasek X'),[(Z,3)],ign=('szyna L','szyna P'))
    fl=['FL_mocowanie','silnik FL','kolo FL','kolnierz FL','sruby M3 FL']
    krok('FL z silnikiem',fl,[(Y,33),(X*-1,90)]); klucz('FL z zewnatrz',0,[((-20.5,y,471.5),(-1,0,0)) for y in(-490,-476.5)]+[((-20.5,-510.1,z),(-1,0,0)) for z in(491.5,523.5)]+[((x,-510.2,508.5),(0,0,1)) for x in(17.5,31)])
    krok('t022',['t022_blok','t022'],[(X,90)])
    krok('FR bez silnika',['FR_mocowanie'],[(Z,30),(X,90)]); klucz('FR z zewnatrz',0,[((528.5,y,471.5),(1,0,0)) for y in(-472,-440)]+[((528.5,-509.6,437),(1,0,0))])
    krok('t023',['t023_blok','t023'],[(X*-1,90)]); krok('silnik FR',['silnik FR','kolo FR','kolnierz FR'],[(X*-1,60)]); krok('sruby M3 silnika FR od dolu',['sruby M3 FR'],[(Z*-1,27)])
    for q,v in(('lewe',Y+X),('prawe',Y-X)): krok('gorne lozysko '+q,['Z_lozysko_'+q,'lozysko '+('L' if q=='lewe' else 'P')],[(v,60)])
    krok('gorne lozysko tyl',['Z_lozysko_tyl','lozysko T'],[(X,60)]); klucz('gorne lozyska przod',0,[((x,-491.5,z),(0,1,0)) for x in(0,510.1) for z in(409,444)])
    krok('ramie lewe + nakretka',['wozek Z L','Z_ramie_lewe','nakretka L','kolki L'],[(X+Y,30)],ign=('szyna Z L',)); krok('ramie prawe',['wozek Z P','Z_ramie_prawe','nakretka P'],[(X*-1+Y,30)],ign=('szyna Z P',)); krok('ramie tyl',['wozek Z T','Z_ramie_tyl','nakretka T','kolki T'],[(Y*-1,30)],ign=('szyna Z T',))
    krok('sruby Tr8 od gory przez lozysko i nakretke',sel('sruba Tr8'),[(Z,411)],ign=('nakretka L','nakretka P','nakretka T','lozysko L','lozysko P','lozysko T')); krok('sprzegla',sel('sprzeglo'),[(Z,3)],ign=tuple(sel('sruba Tr8')))
    for t in('RL','RR'):
        krok(t+' wspornik zewn.',[t+'_wspornik_zewn'],[(X*(-1 if t=='RL' else 1),60)]); krok(t+' wspornik wewn.',[t+'_wspornik_wewn'],[(X*(1 if t=='RL' else -1),60)])
        krok(t+' sanie z silnikiem',[t+'_sanie']+[k for k in S if k.endswith(' '+t) and S[k][0]=='Silniki'],[(Y*-1,60)],ign=('szyna L','szyna P'))
    krok('uchwyt krancowek',['uchwyt_krancowek_XY','przelacznik_X','przelacznik_Y'],[(X,60)]); klucz('uchwyt krancowek',0,[((18.6,y,471.5),(1,0,0)) for y in(-133.5,-72.5)])
    krok('zderzaki',sel('zderzak'),[(Z,3)]); krok('prowadnica wiazki',['prowadnica_wiazki_PTFE'],[(Y*-1,60)])
    # os Z ruchoma
    krok('stol z kulami i szpilkami (od gory)',[k for k in S if S[k][0]=='Ruch Z' and k not in on and 'docisk' not in k],[(Z,60)])
    put(['docisk L','docisk P','docisk T'])
    krok('glowica z plyta (paski zakladane pozniej)',[k for k in S if S[k][0]=='Ruch XY'],[(Y*-1,3)],ign=('szyna X','pasek X 1','pasek X 2'))
    # nowe
    g=lambda x,y:[((x,y,z),(1 if x>0 else -1,0,0)) for z in()]
    for b,s_ in(('L',-1),('P',1)):
        krok('plaskowniki bok '+b,sel('plaskownik_'+b,'leb_'+b,'dyst_'+b),[(X*s_,60)])
    x0,x1=-10-3.1-1,520.1+3.1+1
    zg={'L':(448,448),'P':(405,448)}
    krok('petla stolu, uchwyt staly',['stol_petla_staly'],[(X*-1,45)]); klucz('petla stala',0,[((209,-20,302+q),(-1,0,0)) for q in(-14,14)])
    krok('petla stolu, uchwyt ruchomy',['stol_petla_ruchomy'],[(Y,40)]); klucz('petla ruchoma',0,[((184+q,-130.4,302),(0,1,0)) for q in(-19.5,19.5)])
    krok('dystanse zasilaczy',sel('dy24','dy48'),[(Y,60)])
    krok('plaskownik tylny',['plaskownik_T','leb_T_0','leb_T_510'],[(Y,60)])
    krok('wsporniki zasilaczy',sel('zw24','zw48'),[(Y,60)]); klucz('wsporniki zasilaczy P',0,[((510.1,19.1+(z>200)*3,z+q),(0,1,0)) for z in(110,262) for q in(-26,26)]); klucz('wsporniki zasilaczy L',0,[((224.9,15.1+(z>200)*3,z+q),(0,1,0)) for z in(110,262) for q in(-26,26)])
    krok('polka 5 V',['zasilacz_5V_polka'],[(Y,60)]); klucz('polka 5V',0,[((510.1,20.1,395+q),(0,1,0)) for q in(-22,22)])
    krok('taca Octopus',['taca_Octopus_Max_EZ'],[(Y,60)]); klucz('taca',0,[((x,17.1,488.9),(0,1,0)) for x in(22,106,190)]+[((0,17.1,336),(0,1,0))])
    krok('plytka Pi',['plytka_Raspberry_Pi4'],[(Y,60)]); klucz('Pi',0,[((0,17.1,z),(0,1,0)) for z in(250,296)])
    krok('zasilacze i plyty',sel('atrapa_PSU','atrapa_Pi','atrapa_Oct'),[(Y,90)]); krok('wentylatory',sel('wentylatory_4x4010','atrapa_went'),[(Y,60)]); klucz('plyta wentylatorow',0,[((203-bx,71.7,345+by),(0,1,0)) for bx,by in((-3.5,109),(168.5,109),(-3.5,-11),(168.5,-11))])
    # serwis: naciag i blokada san przy KOMPLETNEJ drukarce, klucz 100 mm
    for t,x0,pb in(('RL',-5.74,523.92),('RR',512.04,540.6)):
        klucz('serwis: blokada san %s od gory'%t,0,[((x0+q*40.4,-41.15+w*12+4,pb+22.1),(0,0,1)) for q in(-1,1) for w in(-1,1)],50)
        klucz('serwis: naciag %s od tylu'%t,0,[((x0+q*31.9,.6,pb+15),(0,1,0)) for q in(-1,1)],100)
    krok('siodlo wiazki',['wiazka_glowica'],[(Z,60)])
    krok('paski (wolny koniec, wsuwane)',sel('pasek'),[(Z,0)])
    pr('niezalozone:',[k for k in S if k not in on]); pr('PROBLEMOW',bad)
except Exception: traceback.print_exc()
sys.stdout.flush(); os._exit(0)
