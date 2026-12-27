# Partie druku na Bambu Lab P2S (256x256x256): uklad, projekty 3MF i ciecie w Bambu Studio 2.9 (CLI). python plyty.py [kod...]
import trimesh,numpy as np,json,os,sys,subprocess,glob,re,zipfile
sys.stdout.reconfigure(encoding='utf-8'); O='cache/plyty'; os.makedirs(O,exist_ok=True)
p2,oz,o4,px,kr,do,pr,el,ka,no_,tu='parts_v2/','os_Z/','os_Z_400/','pasek_X/','krancowki/','dodatki/','przyrzady/','elektronika/','kable/','nozki/','tuleje/'
T_='tak'; m_='male'; n_='nie'
# (kod, nazwa, material, wypelnienie %, warstwa, scianki, [(plik, szt, podpory)], stol)
PB=[
('A1','Szablony belki','PLA',15,.2,3,[(do+'szablon_belki_lewy',1,n_),(do+'szablon_belki_prawy',1,n_)]),
('A2','Zacisk paska','PLA',100,.12,3,[(px+'docisk_lewy',1,n_),(px+'docisk_prawy',1,n_),(px+'klin_paska',4,n_)]),
('A3','Narożnik ramy, pierwszy z czterech','PLA',40,.2,4,[(pr+'narozny_3x90',1,m_)]),
('A4','Uchwyt krańcówek','PLA',15,.2,3,[(kr+'uchwyt_krancowek_XY',1,T_)]),
('A5','Mocowanie FL','PLA',15,.2,3,[(p2+'FL_mocowanie',1,m_)]),
('A6','Komplet RL','PLA',15,.2,3,[(p2+'RL_sanie',1,m_),(p2+'RL_wspornik_zewn',1,T_),(p2+'RL_wspornik_wewn',1,m_)]),
('A7','Uchwyty gantry','PLA',15,.2,3,[(p2+'uchwyt_gantry_lewy_v2',1,T_),(p2+'uchwyt_gantry_prawy_v2',1,T_)]),
('A8','Tuleje do próby','PLA',100,.12,3,[(tu+'tuleja_1_6',4,n_),(tu+'tuleja_3_6',2,n_),(tu+'tuleja_17_3',2,n_),(tu+'tuleja_19_4',2,n_)]+[(tu+f'tuleja_{q}_{z}',2,n_) for q in('1_6','3_6','17_3','19_4') for z in('plus','minus')]),
('A9','Małe przymiary i szablon tulei','PLA',40,.2,4,[(pr+'wzorzec_szyn_Z_400',1,n_),(pr+'przymiar_kola_22.5',1,n_),(pr+'wzorzec_konca_szyny_Y_31.5',1,n_),(tu+'szablon_tulei',1,n_),(pr+'wzorzec_kuli_123.0',1,n_),(pr+'wzorzec_slupka_205.2',1,n_)]),
('A10','Narożniki ramy, pozostałe 3','PLA',40,.2,4,[(pr+'narozny_3x90',3,m_)]),
('A11','Wzorce wysokości i siodła','PLA',40,.2,4,[(pr+'wysokosc_X_100.00',2,n_),(pr+'wysokosc_Y_118.50',2,n_),(pr+'siodlo_szyny',2,n_)]),
('A12','Listwy rozstawu szyn, po przekątnej','PLA',40,.2,4,[(pr+'rozstaw_szyn_A',1,n_),(pr+'rozstaw_szyn_B',1,n_)]),
('P1','Małe przyrządy do pomiaru','PLA',40,.2,4,[(pr+'linijka_od_zera',1,n_),(pr+'sprawdzian_rolek',1,n_),(pr+'sprawdzian_rowka',1,n_),(pr+'wozek_MGN15H_25x25',1,n_),(pr+'wozek_MGN15C_25x20',1,n_),(pr+'wozek_MGN12H_20x20',1,n_),(pr+'wozek_MGN9H_15x16',1,n_)]),
('P2','Szablony belki','PLA',15,.2,3,[(do+'szablon_belki_lewy',1,n_),(do+'szablon_belki_prawy',1,n_)]),
('B1','Sanie, sprawdzenie skurczu','ASA',60,.2,6,[(p2+'RL_sanie',1,m_),(p2+'RR_sanie',1,m_)]),
('B2','Silniki Z1 i Z3','ASA',60,.2,6,[(oz+'Z_silnik_lewy',1,m_),(oz+'Z_silnik_prawy',1,m_)]),
('B3','Silnik Z2, łożyska Z','ASA',60,.2,6,[(oz+'Z_silnik_tyl',1,m_),(oz+'Z_lozysko_lewe',1,m_),(oz+'Z_lozysko_prawe',1,m_),(oz+'Z_lozysko_tyl',1,m_)]),
('B4','Uchwyty gantry, po pomiarze belki','ASA',70,.2,6,[(p2+'uchwyt_gantry_lewy_v2',1,T_),(p2+'uchwyt_gantry_prawy_v2',1,T_)]),
('B5','Przód XY lity: FR, T22, T23','ASA',100,.2,6,[(p2+'FR_mocowanie',1,m_),(p2+'t022_blok',1,T_),(p2+'t023_blok',1,m_)]),
('B6','FL, krańcówki, narożniki stołu','ASA',60,.2,6,[(p2+'FL_mocowanie',1,m_),(kr+'uchwyt_krancowek_XY',1,T_),(oz+'Z_naroznik_stolu',4,n_)]),
('B7','Ramiona Z i gniazda kul, lite','ASA',100,.2,6,[(o4+'Z_ramie_lewe_400',1,m_),(o4+'Z_ramie_prawe_400',1,m_),(o4+'Z_ramie_tyl_400',1,m_),(oz+'Z_kula_lewa',1,m_),(oz+'Z_kula_prawa',1,m_),(oz+'Z_kula_tyl',1,m_)]),
('B8','Nóżki','ASA',60,.2,6,[(no_+'nozka_gorna',4,n_),(no_+'nozka_dolna',4,m_)]),
('B9','Tylne wsporniki RL i RR','ASA',60,.2,6,[(p2+'RL_wspornik_zewn',1,T_),(p2+'RL_wspornik_wewn',1,m_),(p2+'RR_wspornik_zewn',1,T_),(p2+'RR_wspornik_wewn',1,m_)]),
('B10','Zacisk paska i podkładki','ASA',100,.12,4,[(px+'docisk_lewy',1,n_),(px+'docisk_prawy',1,n_),(px+'klin_paska',4,n_),(do+'zderzak_przod',2,n_),(do+'tulejka_stolu',1,n_),(do+'plytka_ADXL',1,n_),(do+'podkladka_M5_0_4',10,n_),(do+'podkladka_M5_0_6',10,n_),(do+'podkladka_M5_1_0',10,n_)]),
('B11','Kable','ASA',100,.2,6,[(do+'prowadnica_wiazki_PTFE',1,n_),(ka+'stol_petla_staly',1,m_),(ka+'stol_petla_ruchomy',1,m_),(ka+'wiazka_glowica',1,m_),(ka+'kotwa_opaski',25,n_),(ka+'oslona_rowka_200',4,n_)]),
('B12','Uchwyty zasilaczy','ASA',40,.2,4,[(el+'zasilacz_wspornik_L',2,m_),(el+'zasilacz_wspornik_P',2,m_),(el+'zasilacz_dystans_20',2,n_)]),
('B13','Płyta wentylatorów, Pi, półka 5 V','ASA',40,.2,4,[(el+'wentylatory_4x4010',1,n_),(el+'plytka_Raspberry_Pi4',1,n_),(el+'zasilacz_5V_polka',1,n_)]),
('B14','Taca Octopus','ASA',40,.2,4,[(el+'taca_Octopus_Max_EZ',1,m_)]),
('C1','Wkładki nóżek i zderzaki','TPU',100,.2,4,[(no_+'nozka_wkladka_TPU',4,n_),(do+'zderzak_tyl_TPU',4,n_)]),
]
BED=256; GAP=12; E=9
def pack(items,bed):       # polki; items: (plik,podpory,w,h)
    items=sorted(items,key=lambda t:-min(t[2],t[3]) if max(t[2],t[3])<bed-2*E else -999); pl=[]
    def orient(w,h,rw): return [(w,h,0),(h,w,1)]
    for f,s,w,h in items:
        ok=False
        for P in pl+[None]:
            if P is None: P={'sh':[],'it':[]}; pl.append(P)
            best=None
            for a,b,r in((w,h,0),(h,w,1)):
                for i,(y,hh,x) in enumerate(P['sh']):
                    if x+a<=bed-E and b<=hh+.01 and (best is None or hh-b<best[0]): best=(hh-b,i,a,b,r)
            if best: _,i,a,b,r=best; y,hh,x=P['sh'][i]; P['it'].append((f,s,x,y,a,b,r)); P['sh'][i]=(y,hh,x+a+GAP); ok=True
            else:
                y=max([q[0]+q[1]+GAP for q in P['sh']] or [E]); c=[(b,a,r) for a,b,r in((w,h,0),(h,w,1)) if a<=bed-2*E and y+b<=bed-E]
                if c: b,a,r=min(c); P['sh'].append((y,b,E+a+GAP)); P['it'].append((f,s,E,y,a,b,r)); ok=True
            if ok: break
        assert ok,f
    return pl

BS='D:/Bambu Studio/bambu-studio.exe'; R='D:/Bambu Studio/resources/profiles/BBL/'; PRJ='druk'; [os.makedirs(f'{PRJ}/{q}',exist_ok=True) for q in('PLA','ASA','TPU','profile','POMIARY')]
FIL={'PLA':'Generic PLA @BBL P2S','ASA':'Generic ASA @BBL P2S','TPU':'Generic TPU @BBL P2S'}; MACH='Bambu Lab P2S 0.4 nozzle'; PROC={.2:'0.20mm Standard @BBL P2S',.12:'0.12mm High Quality @BBL P2S'}
def flat(d,n):
    j=json.load(open(glob.glob(glob.escape(R+d)+'/**/'+glob.escape(n)+'.json',recursive=True)[0],encoding='utf-8')); b=flat(d,j['inherits']) if j.get('inherits') else {}; b.update(j); return b
def ustaw(code,name,mat,inf,lay,wal,sup):
    mc=flat('machine',MACH); mc['curr_bed_type']='Textured PEI Plate'; prc=flat('process',PROC[lay]); fi=flat('filament',FIL[mat])
    if mat=='PLA': nm='AWD PLA zacisk paska' if lay==.12 else 'AWD PLA prototyp' if inf==15 else 'AWD PLA przyrzady'
    elif mat=='ASA': nm='AWD ASA zacisk paska' if lay==.12 else 'AWD ASA lite 100' if inf==100 else 'AWD ASA lekkie 40' if inf==40 else 'AWD ASA gantry 70' if inf==70 else 'AWD ASA konstrukcja'
    else: nm='AWD TPU'
    dif={'sparse_infill_density':f'{inf}%','sparse_infill_pattern':'gyroid' if inf<100 else 'zig-zag','wall_loops':str(wal)}
    if mat!='PLA' or inf>15: dif.update({'top_shell_layers':'7','bottom_shell_layers':'7'})
    if mat=='ASA': dif.update({'brim_type':'outer_only','brim_width':'5'})
    dif={k:v for k,v in dif.items() if prc.get(k)!=v}; ver='.'.join(str(int(x)) if n<3 else x for n,x in enumerate('02.09.00.74'.split('.')))
    json.dump({'from':'User','inherits':PROC[lay],'name':nm,'print_settings_id':nm,'version':ver,**dif},open(f'{PRJ}/profile/{nm}.json','w',encoding='utf-8'),indent=4,ensure_ascii=False)
    sysp={k:prc.get(k) for k in dif}; prc.update({**dif,'inherits':PROC[lay],'name':nm,'from':'User','print_settings_id':nm}); prc['enable_support']='1' if sup else '0'; prc['support_type']='normal(auto)'; prc['curr_bed_type']='Textured PEI Plate'; P=[]
    for n,j in(('m',mc),('p',prc),('f',fi)): f=f'{O}/{code}_{n}.json'; json.dump(j,open(f,'w',encoding='utf-8')); P.append(f)
    return P
def uruchom(F,lst,out,*extra):
    out=os.path.abspath(out); 
    if os.path.exists(out): os.remove(out)
    r=subprocess.run([BS,'--datadir',os.path.abspath(O+'/dane_bs'),'--load-settings',f'{F[0]};{F[1]}','--load-filaments',F[2],*(('--load-filament-ids','1') if 0 else ()),'--load-assemble-list',lst,'--curr-bed-type','Textured PEI Plate',*extra,'--export-3mf',out],capture_output=True,timeout=1500); return r.returncode,(r.stdout+r.stderr).decode('utf8','ignore')[-700:]
def gplyt(f):
    z=zipfile.ZipFile(f); si=z.read('Metadata/slice_info.config').decode(); o={}
    for g in sorted(n for n in z.namelist() if re.fullmatch(r'Metadata/plate_\d+\.gcode',n)):
        i=int(re.search(r'(\d+)',g).group(1)); t=z.read(g).decode('utf8','ignore'); q=[p for p in si.split('<plate>') if f'key="index" value="{i}"' in p][0]
        o[i]=(int(re.search(r'key="prediction" value="(\d+)"',q).group(1))/3600,float(re.search(r'key="weight" value="([\d.]+)"',q).group(1)),'support_used" value="true' in q,re.findall(r'warning msg="([^"]+)"',q))
    return o
PNAZ={'A1':'1 Szablony belki','A2':'2 Zacisk paska','A3':'3 Naroznik ramy','A4':'4 Uchwyt krancowek','A5':'5 FL mocowanie','A6':'6 Komplet RL','A7':'7 Uchwyty gantry, po szablonie belki'}
for c_,n__,*_ in PB: PNAZ.setdefault(c_,f'{c_[1:]} {n__}')
import unicodedata
def asc(t): return re.sub(r'[^A-Za-z0-9]+','_',unicodedata.normalize('NFKD',t.replace('ł','l').replace('Ł','L')).encode('ascii','ignore').decode()).strip('_')
def main():
    X=json.load(open(O+'/plyty.json')) if os.path.exists(O+'/plyty.json') and sys.argv[1:] else {}
    for code,name,mat,inf,lay,wal,L in PB:
        if sys.argv[1:] and code not in sys.argv[1:]: continue
        it=[]; ms={}
        for f,n,s in L:
            m=trimesh.load(f+'.stl',force='mesh'); m.merge_vertices()
            if 'rozstaw_szyn' in f: m.apply_transform(trimesh.transformations.rotation_matrix(np.pi/4,[0,0,1]))
            m.apply_translation(-m.bounds[0]); ms[f]=m; it+=[(f,s,*m.extents[:2])]*n
        if code=='A12': P=[{'it':[(it[0][0],n_,5,33,0,0,0),(it[1][0],n_,33,5,0,0,0)]}]
        else: P=pack(it,BED)
        X[code]=dict(name=name,mat=mat,inf=inf,lay=lay,wal=wal,bed=BED,L=L,vol=sum(ms[f].volume*n for f,n,_ in L),plates=[]); plates=[]; od=f'{O}/obj/{code}'; os.makedirs(od,exist_ok=True)
        for i,q in enumerate(P):
            al=[]
            for f,s,x,y,a,b,r in q['it']:
                m=ms[f].copy()
                if r: m.apply_transform([[0,-1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]); m.apply_translation([-m.bounds[0][0],-m.bounds[0][1],0])
                m.apply_translation([x,y,0]); al.append((f,s,r,m))
            lo=np.min([m.bounds[0] for *_,m in al],0); hi=np.max([m.bounds[1] for *_,m in al],0); sh=(BED-(lo+hi))/2; [m.apply_translation([sh[0],sh[1],0]) for *_,m in al]; k=f'{code}_{i+1}'; trimesh.util.concatenate([m for *_,m in al]).export(f'{O}/{k}.stl')
            assert lo.min()>-.01 and (hi-lo).max()<=BED-8,k
            ob={}
            for f,s,r,m in al:
                p=f'{od}/{os.path.basename(f)}.stl' if not r else f'{od}/r90/{os.path.basename(f)}.stl'; os.makedirs(os.path.dirname(p),exist_ok=True)
                p0=p; ii=2
                while p in ob: p=p0[:-4]+f'_{ii}.stl'; ii+=1
                if (p) not in ob: c=m.copy(); c.apply_translation([-(c.bounds[0][0]+c.bounds[1][0])/2,-(c.bounds[0][1]+c.bounds[1][1])/2,0]); c.export(p); ob[p]=dict(path=os.path.abspath(p),count=0,filaments=[1],pos_x=[],pos_y=[],pos_z=[],assemble_index=[],print_params={'enable_support':'0' if s==n_ else '1'})
                o=ob[p]; o['count']=1; o['pos_x'].append(float((m.bounds[0][0]+m.bounds[1][0])/2)); o['pos_y'].append(float((m.bounds[0][1]+m.bounds[1][1])/2)); o['pos_z'].append(0.)
            for o in ob.values(): o['filaments']=[1]; o.pop('assemble_index')
            plates.append(dict(plate_name=PNAZ.get(code,f'{code} {i+1}/{len(P)} {name}'),need_arrange=False,objects=list(ob.values()))); X[code]['plates'].append([(f,s,m.bounds.tolist()) for f,s,r,m in al])
        lst=f'{O}/{code}_lista.json'; json.dump({'plates':plates},open(lst,'w')); F=ustaw(code,name,mat,inf,lay,wal,any(s!=n_ for _,_,s in L)); bn=f"{PRJ}/POMIARY/POMIARY_{asc(PNAZ[code])}" if code[0]=='P' else f"{PRJ}/{mat}/{mat}_{asc(PNAZ[code])}"; g=bn+'.gcode.3mf'
        r=uruchom(F,lst,g,'--slice','0'); 
        r2=uruchom(F,lst,bn+'.3mf'); X[code]['plik']=bn
        if not os.path.exists(g): print('BLAD',code,r,flush=True); continue
        X[code]['wyn']=gplyt(g); json.dump(X,open(O+'/plyty.json','w')); print(code,name,'plyt',len(P),X[code]['wyn'],flush=True)
if __name__=='__main__': main()
