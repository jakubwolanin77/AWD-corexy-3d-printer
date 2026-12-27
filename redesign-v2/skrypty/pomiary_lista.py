# Lista pomiarow stanu obecnego (Etap 14): jedno zrodlo dla instrukcji pomiarowej, arkusza CSV/MD i pomiary.json
# (nr, co mierzyc, oczekiwane tekstem, wartosc modelu, tolerancja, jedn., konieczne, przyrzad, parametr skryptu, co gdy inaczej)
# parametr: nazwa zmiennej w skryptach = przebudowa automatyczna; None = decyzja albo zmiana reczna po wynikach
T=True; F=False
ZM='miara'; SU='suwmiarka'; LI='linijka od zera'; PR='poziom'
L=[
# ---- K. KONTROLA WYDRUKOW ----
('M0a','Linijka od zera: długość całkowita','130,0',130.,.3,'mm',F,SU,None,'przyrzad'),
('M0b','Szablon belki lewy: od rantu do kreski na końcu','50,0',50.,.2,'mm',T,SU,None,'przyrzad'),
('M0c','Szablon belki prawy: od rantu do kreski na końcu','50,0',50.,.2,'mm',T,SU,None,'przyrzad'),
# ---- A. RAMA ----
('M1a','Długość słupka lewego przedniego','620,0',620.,.5,'mm',F,ZM,None,'rama'),
('M1b','Długość słupka prawego przedniego','620,0',620.,.5,'mm',F,ZM,None,'rama'),
('M1c','Długość słupka lewego tylnego','620,0',620.,.5,'mm',F,ZM,None,'rama'),
('M1d','Długość słupka prawego tylnego','620,0',620.,.5,'mm',F,ZM,None,'rama'),
('M2a','Szerokość ramy, przód, góra','530,0',530.,1.,'mm',T,ZM,None,'rama'),
('M2b','Szerokość ramy, tył, góra','530,0',530.,1.,'mm',T,ZM,None,'rama'),
('M2c','Szerokość ramy, przód, dół','530,0',530.,1.,'mm',F,ZM,None,'rama'),
('M2d','Szerokość ramy, tył, dół','530,0',530.,1.,'mm',F,ZM,None,'rama'),
('M3a','Głębokość ramy, lewy bok, góra','530,0',530.,1.,'mm',T,ZM,None,'rama'),
('M3b','Głębokość ramy, prawy bok, góra','530,0',530.,1.,'mm',T,ZM,None,'rama'),
('M3c','Głębokość ramy, lewy bok, dół','530,0',530.,1.,'mm',F,ZM,None,'rama'),
('M3d','Głębokość ramy, prawy bok, dół','530,0',530.,1.,'mm',F,ZM,None,'rama'),
('M4a','Przekątna góry: lewy przód do prawy tył','749,5',749.5,1.,'mm',T,ZM,None,'kat'),
('M4b','Przekątna góry: prawy przód do lewy tył','749,5',749.5,1.,'mm',T,ZM,None,'kat'),
('M4c','Przekątna dołu: lewy przód do prawy tył','749,5',749.5,1.,'mm',F,ZM,None,'kat'),
('M4d','Przekątna dołu: prawy przód do lewy tył','749,5',749.5,1.,'mm',F,ZM,None,'kat'),
('M5a','Przekątna przodu: lewy dół do prawa góra','815,7',815.7,1.,'mm',F,ZM,None,'kat'),
('M5b','Przekątna przodu: prawy dół do lewa góra','815,7',815.7,1.,'mm',F,ZM,None,'kat'),
('M5c','Przekątna lewego boku: przód dół do tył góra','815,7',815.7,1.,'mm',F,ZM,None,'kat'),
('M5d','Przekątna lewego boku: tył dół do przód góra','815,7',815.7,1.,'mm',F,ZM,None,'kat'),
('M6a','Prześwit profil środkowy do górnego, lewy bok, przy przednim słupku','100,0',100.,1.,'mm',T,SU,None,'prof'),
('M6b','Prześwit, lewy bok, przy tylnym słupku','100,0',100.,1.,'mm',T,SU,None,'prof'),
('M6c','Prześwit, prawy bok, przy przednim słupku','100,0',100.,1.,'mm',T,SU,None,'prof'),
('M6d','Prześwit, prawy bok, przy tylnym słupku','100,0',100.,1.,'mm',T,SU,None,'prof'),
('M6e','Prześwit, przód, w połowie długości','99,9',99.9,1.,'mm',F,SU,None,'prof'),
('M6f','Prześwit, tył, w połowie długości','100,9',100.9,1.5,'mm',F,SU,None,'prof'),
('M7a','Od lewego tylnego słupka do środkowego słupka z tyłu','205,2',205.2,1.,'mm',F,ZM,None,'slupek'),
('M7b','Długość środkowego słupka z tyłu','500,0',500.,1.,'mm',F,ZM,None,'slupek'),
('M8','Głębokość rowka profilu','5,5 albo 6,5',5.5,.3,'mm',T,'sprawdzian rowka',None,'rowek'),
# ---- B. SZYNY I WOZKI Y ----
('M10','Na której ściance profilu leży szyna Y (wewnętrzna / góra / inna)','wewnętrzna',None,None,'słowo',T,'wzrok',None,'opis'),
('M11','Szerokość szyny Y','15,0',15.,.3,'mm',T,SU,None,'szyna'),
('M12','Długość szyny Y','400',400.,1.,'mm',F,ZM,None,'szyna'),
('M13a','Od tylnego słupka do końca lewej szyny','32,8',32.8,3.,'mm',F,SU,None,'info'),
('M13b','Od tylnego słupka do końca prawej szyny','30,1',30.1,3.,'mm',F,SU,None,'info'),
('M14a','Od przedniego końca szyny do środka pierwszego otworu','25,0 w modelu, 20,0 w projekcie',20.,3.,'mm',T,SU,None,'otwszyny'),
('M14b','Od tylnego końca szyny do środka pierwszego otworu','15,0 w modelu, 20,0 w projekcie',20.,3.,'mm',T,SU,None,'otwszyny'),
('M14c','Rozstaw otworów szyny','40,0',40.,.3,'mm',F,SU,None,'szyna'),
('M15a','Wózek Y: rozstaw śrub wzdłuż szyny','25,0 (MGN15H) albo 20,0 (MGN15C)',25.,.3,'mm',T,'szablon wózka',None,'wozek'),
('M15b','Wózek Y: rozstaw śrub w poprzek szyny','25,0',25.,.3,'mm',T,'szablon wózka',None,'wozek'),
('M16','Wózek Y: długość całkowita','58,8 (MGN15H) albo 42,1 (MGN15C)',58.8,1.,'mm',T,SU,None,'wozek'),
('M17a','Odległość między ściankami wózków lewym i prawym, wózki z przodu','457',457.1,2.,'mm',T,ZM,None,'info'),
('M17b','Odległość między ściankami wózków, wózki z tyłu','457',457.1,2.,'mm',T,ZM,None,'info'),
# ---- C. BELKA ----
('M20','Gdzie na belce leży szyna X (przód / góra / inna)','przód w modelu, góra w pracy',None,None,'słowo',T,'wzrok',None,'opis'),
('M21','Długość belki karbonowej','500 w modelu, 400 w Twojej wiadomości',500.,.5,'mm',T,ZM,'BELKA_L','belka'),
('M22a','Belka: wysokość przekroju','20,0',20.,.2,'mm',T,SU,None,'przekroj'),
('M22b','Belka: szerokość przekroju (przód do tyłu)','20,0',20.,.2,'mm',T,SU,None,'przekroj'),
('M22c','Belka: grubość ścianki na końcu','2,0 (szacunek)',None,None,'mm',F,SU,None,'info'),
('M23a','Od lewego końca belki do środka otworu 1','7,05',7.05,.25,'mm',T,'szablon belki L',"L1",'otwory'),
('M23b','Od lewego końca belki do środka otworu 2','20,05',20.05,.25,'mm',T,'szablon belki L',"L2",'otwory'),
('M24a','Od prawego końca belki do środka otworu 1','7,35',7.35,.25,'mm',T,'szablon belki P',"P1",'otwory'),
('M24b','Od prawego końca belki do środka otworu 2','20,35',20.35,.25,'mm',T,'szablon belki P',"P2",'otwory'),
('M25','Średnica otworów w belce','5,0 do 6,0',5.,1.05,'mm',T,SU,None,'sred'),
('M26','Rozstaw otworów skrajnych, lewy 1 do prawy 1','485,6 (dla belki 500)',485.6,.5,'mm',T,ZM,None,'rozstaw'),
('M27','Od przedniej ścianki belki do środka otworów','8,5',8.5,.3,'mm',T,SU,None,'przekroj'),
# ---- D. STARE MOCOWANIA GANTRY I ROLKI ----
('M30a','Spód belki nad górą profilu, lewa strona (niżej: minus)','nieznane',None,None,'mm',F,LI,None,'info'),
('M30b','Spód belki nad górą profilu, prawa strona','nieznane',None,None,'mm',F,LI,None,'info'),
('M31','Przesunięcie środka belki względem środka wózka (przód: minus)','+1,6',None,None,'mm',F,SU,None,'info'),
('M32a','Środek dolnego paska od góry profilu (niżej: minus)','około −41',None,None,'mm',F,LI,None,'info'),
('M32b','Środek górnego paska od góry profilu','około −10',None,None,'mm',F,LI,None,'info'),
('M33a','Rolka lewa górna: typ (gładka / zębata) i średnica pod paskiem','zębata, 12 do 14',None,None,'typ, mm',T,'sprawdzian rolek',None,'rolki'),
('M33b','Rolka lewa dolna: typ i średnica','gładka, 13',None,None,'typ, mm',T,'sprawdzian rolek',None,'rolki'),
('M33c','Rolka prawa górna: typ i średnica','gładka, 13',None,None,'typ, mm',T,'sprawdzian rolek',None,'rolki'),
('M33d','Rolka prawa dolna: typ i średnica','zębata, 12 do 14',None,None,'typ, mm',T,'sprawdzian rolek',None,'rolki'),
('M34a','Rolka zębata: wysokość całkowita','12,0',12.,.2,'mm',T,SU,None,'rolki'),
('M34b','Rolka gładka: wysokość całkowita','13,5',13.5,.2,'mm',T,SU,None,'rolki'),
('M35','Rolki: średnica kołnierza','18,0 zębata, 15,0 gładka',18.,.6,'mm',T,SU,None,'rolki'),
('M36','Rolki: średnica otworu na śrubę','5,0',5.,.2,'mm',T,SU,None,'rolki'),
('M37a','Oś bliższej rolki od przedniej ścianki belki','15,0',None,None,'mm',F,SU,None,'info'),
('M37b','Oś dalszej rolki od przedniej ścianki belki','28,5',None,None,'mm',F,SU,None,'info'),
# ---- E. OS X, GLOWICA, PASEK ----
('M40a','Szerokość szyny X','9 w modelu; możliwe 12 albo 15',9.,.3,'mm',T,SU,None,'osx'),
('M40b','Długość szyny X','brak w modelu',None,None,'mm',F,ZM,None,'info'),
('M41a','Wózek X: rozstaw śrub wzdłuż szyny','16,0 (MGN9H) albo 20,0 (MGN12H)',16.,.3,'mm',T,'szablon wózka',None,'osx'),
('M41b','Wózek X: rozstaw śrub w poprzek szyny','15,0 (MGN9H) albo 20,0 (MGN12H)',15.,.3,'mm',T,'szablon wózka',None,'osx'),
('M42','Od spodu belki do środka szyny X','10,1',10.1,.5,'mm',T,SU,None,'osx'),
('M43','Od przedniej ścianki belki do ścianki wózka X','10,0',10.,.4,'mm',T,SU,None,'osx'),
('M44a','Płyta głowicy: szerokość','53,5',53.5,.5,'mm',T,SU,None,'plyta'),
('M44b','Płyta głowicy: wysokość','55,0',55.,.5,'mm',T,SU,None,'plyta'),
('M44c','Płyta głowicy: grubość przy pasku','10,5',None,None,'mm',F,SU,None,'info'),
('M45a','Wkładki paska: rozstaw w poziomie, w parze','8,5',8.5,.3,'mm',T,SU,None,'plyta'),
('M45b','Wkładki paska: rozstaw w pionie','16,8 i 16,6',16.7,.3,'mm',T,SU,None,'plyta'),
('M45c','Wkładki paska: od lewej pary do prawej','38,0',38.,.4,'mm',T,SU,None,'plyta'),
('M45d','Gwint wkładek w płycie głowicy','M3',None,None,'gwint',T,'śruba M3',None,'plyta'),
('M46a','Środek dolnego paska od spodu belki, przy głowicy','3,5',3.5,1.,'mm',T,SU,None,'paskiX'),
('M46b','Środek górnego paska od spodu belki, przy głowicy','20,1',20.1,1.,'mm',T,SU,None,'paskiX'),
('M46c','Od przedniej ścianki belki do grzbietu paska przy głowicy','20,4 do 21,8',21.1,.8,'mm',T,SU,None,'paskiX'),
('M47','Odległość między lewym i prawym zaciskiem paska','24,0',None,None,'mm',F,SU,None,'info'),
('M48','Od spodu belki w dół do końca dyszy','20,8',20.8,1.,'mm',T,SU,None,'dysza'),
# ---- F. PASEK I NAPED ----
('M50a','Szerokość paska','9,0',9.,.3,'mm',T,SU,None,'pasek'),
('M50b','Grubość paska z zębem','1,38',1.38,.12,'mm',T,SU,None,'pasek'),
('M51','Liczba zębów kół na silnikach XY','20',20.,.1,'szt.',T,'wzrok',None,'pasek'),
('M52','Wał silnika XY: średnica i kształt (okrągły / ścięcie D)','5,0',5.,.1,'mm',F,SU,None,'pasek'),
('M53','Długość korpusu silnika XY','48 w projekcie',48.,.5,'mm',T,SU,'MOTOR_LEN','silnik'),
('M54a','Długość paska dolnego, jeżeli jest zdjęty','nieznane',None,None,'mm',F,ZM,None,'info'),
('M54b','Długość paska górnego, jeżeli jest zdjęty','nieznane',None,None,'mm',F,ZM,None,'info'),
('M55','Masa kawałka paska i jego długość','10 do 15 g na 1 m',None,None,'g, mm',F,'waga',None,'info'),
# ---- G. OS Z, KRANCOWKI, STOL ----
('M60a','Wózek Z: rozstaw śrub wzdłuż szyny','25,0 (MGN15H) albo 20,0 (MGN15C)',25.,.3,'mm',T,'szablon wózka',None,'wozekz'),
('M60b','Wózek Z: długość całkowita','58,8 (MGN15H) albo 42,1 (MGN15C)',58.8,1.,'mm',T,SU,None,'wozekz'),
('M61','Długość szyny Z','400',400.,1.,'mm',F,ZM,None,'szyna'),
('M62','Długość korpusu silnika Z','40',40.,.5,'mm',T,SU,None,'silnikz'),
('M63a','Klocek nakrętki Tr8: szerokość','34,0',34.,.3,'mm',T,SU,None,'klocek'),
('M63b','Klocek nakrętki Tr8: wysokość','33,0',33.,.3,'mm',T,SU,None,'klocek'),
('M63c','Klocek nakrętki Tr8: grubość','12,0',12.,.3,'mm',T,SU,None,'klocek'),
('M63d','Klocek nakrętki Tr8: rozstaw otworów mocujących','20,0',20.,.3,'mm',T,SU,None,'klocek'),
('M64a','Krańcówka: rozstaw otworów','9,5',9.5,.3,'mm',T,SU,'SW_ROZSTAW','krancowka'),
('M64b','Krańcówka: długość korpusu','20,0',20.,.4,'mm',T,SU,None,'krancowkab'),
('M65','Rezystancja grzałki stołu na zimno','powyżej 2,4',None,None,'Ω',F,'miernik',None,'grzalka'),
('M66a','Płyta grzewcza: szerokość','310',310.,1.,'mm',F,ZM,None,'info'),
('M66b','Płyta grzewcza: głębokość','310',310.,1.,'mm',F,ZM,None,'info'),
]
GR=[('K','Kontrola wydruków','M0'),('A','Rama','M1 M2 M3 M4 M5 M6 M7 M8'),('B','Szyny i wózki Y','M10 M11 M12 M13 M14 M15 M16 M17'),('C','Belka karbonowa','M20 M21 M22 M23 M24 M25 M26 M27'),('D','Stare mocowania gantry i rolki','M30 M31 M32 M33 M34 M35 M36 M37'),('E','Oś X, głowica i pasek przy głowicy','M40 M41 M42 M43 M44 M45 M46 M47 M48'),('F','Pasek i napęd','M50 M51 M52 M53 M54 M55'),('G','Oś Z, krańcówki, stół','M60 M61 M62 M63 M64 M65 M66')]
ZDJ=[('F1','cała góra drukarki'),('F2','gantry prosto z góry'),('F3','lewe mocowanie, z zewnątrz'),('F4','prawe mocowanie, z zewnątrz'),('F5','lewe mocowanie od wewnątrz, z wózkiem i rolkami'),('F6','głowica z przodu'),('F7','głowica z tyłu: płyta, wózek X, zacisk paska'),('F8','jeden silnik XY z kołem i paskiem'),('F9','belka po wyjęciu: oba końce z otworami, obok miara'),('F10','tabliczka silnika XY i silnika Z')]
baza=lambda n: n.rstrip('abcdef')
REG=[] # wiersze wg nr
if __name__=='__main__':
    import json,csv,os,sys
    sys.stdout.reconfigure(encoding='utf-8'); ids=[r[0] for r in L]; assert len(ids)==len(set(ids)); z=[q for g in GR for q in g[2].split()]; assert sorted({baza(i) for i in ids})==sorted(z),set(z)^{baza(i) for i in ids}
    with open('POMIARY_formularz.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(['nr','opis','oczekiwane','zmierzone','jednostka','konieczne','uwagi'])
        w.writerow(['','Wpisuj w kolumnie "zmierzone", z PRZECINKIEM (7,05). Kropkę Excel zamienia na datę. Niemożliwe: brak','','','','',''])
        for a,t,q in GR:
            w.writerow(['',f'{a}. {t}'.upper(),'','','','',''])
            for r in L:
                if baza(r[0]) in q.split(): w.writerow([r[0],r[1],r[2],'',r[5],'TAK' if r[6] else '',''])
        w.writerow(['','ZDJĘCIA: w kolumnie "zmierzone" wpisz nazwę pliku albo TAK','','','','',''])
        for k,t in ZDJ: w.writerow([k,t,'zdjęcie','','','TAK',''])
        w.writerow(['UWAGI','Co jeszcze wygląda inaczej niż na rysunkach','','','','',''])
    if not os.path.exists('pomiary.json') or '--nowy' in sys.argv: json.dump({r[0]:dict(opis=r[1],model=r[3],zmierzone=None,uwagi='') for r in L},open('pomiary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(len(L),'pomiarow, koniecznych',sum(r[6] for r in L),'| parametry automatyczne:',[(r[0],r[8]) for r in L if r[8]])
