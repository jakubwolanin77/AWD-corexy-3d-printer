# Tresc instrukcji: kroki, potrzebne czesci, teksty. Sumy srub sprawdza instrukcja13.py
import json,os
P=lambda f,c=None,n=1: ('p',f,c or os.path.basename(f),n)
S=lambda t,n,w=0: ('s',t,n,w); N=lambda t,n: ('n',t,n); K=lambda k: ('k',k); T=lambda t: ('t',t); TN=lambda n: ('n','nakrętka T M5',n)
pv,oz,o4,pr,do,el,ka,no,px,kr,tu='parts_v2/','os_Z/','os_Z_400/','przyrzady/','dodatki/','elektronika/','kable/','nozki/','pasek_X/','krancowki/','tuleje/'
RAZEM={'M5x12':35,'M5x14':48,'KM5x14':4,'M5x16':24,'KM5x16':1,'M5x20':4,'M5x30':8,'M5x35':10,'M5x40':2,'M5x45':8,'M3x12':16,'M3x10':24,'M3x16':4,'KM3x8':8,'NM3x16':2,'M2.5x16':4,'M3x8':4,'M2.5x10':4}
RAZEM_N={'nakrętka M5':39,'nakrętka M5 samohamowna':3,'nakrętka T M5':119}
OKLADKA='''Całość sprawdzona w modelu CAD, **jeszcze nie na maszynie**. **Najpierw zmierz obecną drukarkę (część M) i drukuj tylko płyty z `druk/POMIARY`.** Części zmienią się po pomiarach. Kroki montażu idą po kolei od 1 do 25. Litery na rysunku to zespoły drukarki.'''
CZ0=dict(lit='0',tyt='Zanim zaczniesz',op='',kroki=[
('tekst','Jak czytać rysunki','''
| Na rysunku | Znaczenie |
|---|---|
| Pomarańczowe | część, którą zakładasz w tym kroku |
| Niebieskie | przyrząd, podpora albo kabel |
| Szare | już stoi |
| Czarna strzałka | kierunek ruchu części |
| Koło z powiększeniem | ten sam fragment z bliska |
| Kreskowany przekrój | część przecięta, żeby było widać środek |
| Kółko z napisem PRZÓD | strzałka pokazuje przód drukarki |

**Strony** patrząc od przodu: L = lewa, R na końcu kodu = prawa. Pierwsza litera F = przód, R = tył. Czyli RL to tył z lewej, FR to przód z prawej. Z1 = lewa, Z2 = tył, Z3 = prawa. Te same kody są wytłoczone na wydrukach.

**Ramka „Potrzebne w tym kroku”** pokazuje części, śruby w skali 1:1, liczbę podkładek pod łbem i klucz.

### Narzędzia
Imbus 4 mm krótki i długi (M5), 3 mm (M5 z łbem kulistym), 2,5 i 2 mm (M3, M2,5), klucz płaski 8 mm, suwmiarka, miara 1 m, kątownik stalowy, poziomica, telefon z aplikacją do pomiaru częstotliwości, opaski, klej epoksydowy, piłka do metalu i pilnik do tulei.

### Zmierz przed drukiem
| Co | Założyłem | Wstrzymuje |
|---|---|---|
| Belka karbonowa i otwory | 500 mm; 7,05 i 20,05 z lewej, 7,35 i 20,35 z prawej | **oba uchwyty gantry, krok 6** |
| Gwint tulejek w płycie głowicy | M3 | dociski paska |
| Rozstaw otworów krańcówek | 9,5 mm, M2,5 | uchwyt XY |
| Wózki osi Z | MGN15H, otwory 25×25 | ramiona Z |
| Długość silników Z | 40 mm | mocowania Z1–Z3 |
| Wysokość rolek i ich łożyska | 12 i 13,5 mm; styk tylko z wewnętrznym pierścieniem | długość tulei |

### Kątowniki ramy, które nie wracają na miejsce
- 4 dolne z przodu, na górze dolnego pierścienia: stoją tam silniki Z1 i Z3.
- 1 dolny przy środkowym tylnym słupku, z prawej: stoi tam Z2.
- 4 poziome w narożach profili środkowych: zastępują je mocowania XY.
'''),
('0a','Nakrętka T w rowku',['00t_ok','00t_zle'],[N('nakrętka T M5',0) if 0 else T('tylko nakrętki T obrotowe albo wkładane z góry')],'Włóż nakrętkę wzdłuż rowka i dokręcaj. Ma obrócić się w poprzek. **Poruszaj częścią: jeśli drgnie, nakrętka stoi źle.**','Nakrętek wsuwanych od końca profilu po skręceniu ramy już nie założysz.'),
('0b','Długość śruby w rowku',['00t_przekroj'],[],'Śruba ma wystawać z części **4,5–5,2 mm**. Dlatego przy każdej śrubie podaję liczbę podkładek 1 mm.','Za długa śruba oprze się o dno rowka i nic nie dociśnie, choć klucz pokaże opór.'),
('tekst','Jak mocno dokręcać','''
To szacunek, nie pomiar.

| Połączenie | Moment |
|---|---|
| M5, kątownik metalowy | 4–5 Nm |
| M5 przez wydruk z ASA, z podkładką | 2–2,5 Nm, czyli krótkim ramieniem klucza do wyraźnego oporu |
| M5 blokady sań | 2 Nm |
| **M5 osi rolek** | **0,5 Nm, czyli dwoma palcami.** Rolka ma się kręcić, a widełki nie mogą się zginać |
| M3 w silnik, wózek i szynę | 0,6–1 Nm |
| M3 docisku paska | 0,4–0,5 Nm |

ASA siada pod śrubą. **Dociągnij wszystko po dobie i po pierwszych 5 godzinach druku.** Osi rolek nie dociągaj mocniej niż 0,5 Nm.

### Zakupy poza śrubami
3 × śruba Tr8x8 400 mm, 3 × łożysko 608, 3 × kula Ø10, 6 × kołek Ø5×20, 3 × sprężyna Ø10×25, pręt gwintowany, 5 × płaskownik 20×3 po 1 m, guma 3 mm albo TPU, **rurka Ø5×7 z aluminium albo mosiądzu, 10 cm**, filament. Magnesów nie kupuj. Pełna lista: `LISTA_CZESCI.md`.
'''),
('tekst','Śruby w skali 1:1','''
Drukuj tę stronę w skali **100%**, bez „dopasuj do strony”. Linijka ma mieć 170 mm. Przyłóż śrubę do rysunku.

@@LINIJKA@@

@@SKALA@@

Liczby to potrzeba bez zapasu i bez śrub kątowników ramy. Podkładek M5 1 mm potrzeba ok. 280, nakrętek T M5 119, nakrętek M5 39.
'''),
('tekst','Wszystkie wydruki','@@GALERIA0-48@@'),
('tekst','Wszystkie wydruki, ciąg dalszy','@@GALERIA48-200@@'),
('tekst','Przyrządy i wymiary, które ustawiają','''
| Wymiar ramy | Wartość | Przyrząd | Krok |
|---|---|---|---|
| Kąty naroży | 90° w trzech płaszczyznach | `narozny_3x90` ×4 | 1 |
| Przekątna pierścienia | 749,5 mm, różnica do 0,5 | miara | 1 |
| Przekątna boku | 815,7 mm, różnica do 0,5 | miara | 1 |
| Górny do środkowego profilu, przód i tył | 100,00 mm | `wysokosc_X_100.00` ×2 | 2 |
| Górny do środkowego profilu, boki | 118,50 mm | `wysokosc_Y_118.50` ×2 | 2 |
| Lewy tylny słupek do środkowego | 205,2 mm | `wzorzec_slupka_205.2` **nowy** | 2 |
| Koniec szyny Y do tylnego słupka | 31,5 mm | `wzorzec_konca_szyny_Y_31.5` **nowy** | 3 |
| Szyna na środku profilu, też szyny Z | ±0,1 mm | `siodlo_szyny` ×2 | 3, 4 |
| Rozstaw szyn Y | 510,1 mm | `rozstaw_szyn_A` i `_B` | 3 |
| Dół szyn Z1 i Z3 / Z2 | 39,5 / 63 mm | `wzorzec_szyn_Z_400` | 4 |
| Dalsza krawędź koła od silnika | 22,5 mm | `przymiar_kola_22.5` **nowy** | 7 |
| Długość tulei rolek | 1,6 / 3,6 / 17,3 / 19,4 mm | `szablon_tulei` **nowy** | 6, 8, 9 |
| Kula tylna od boku ramy stołu | 123,0 mm | `wzorzec_kuli_123.0` **nowy** | 17 |

**Bez przyrządu:** odległość słupków ustala długość profili 490 mm. Uchwyty elektroniki ustaw miarą, wystarczy ±1 mm. Otwory płaskowników wiercisz według gotowej ramy.

**Najpierw sprawdź same przyrządy** suwmiarką i kątownikiem. Przenoszą błąd drukarki, na której powstały. Brak uzupełnij folią, nadmiar spiłuj.

`wzorzec_slupka_205.2` ma regulowany koniec: łeb śruby M5x16 z nakrętką w kieszeni i kontrą. Ustaw suwmiarką 205,2 mm i zablokuj kontrę. Śrubę i 2 nakrętki potem odzyskasz.
'''),
])
MIN='Tuleje i podkładki dotykają tylko wewnętrznego pierścienia łożyska.'
MONT=[
dict(lit='A',tyt='Rama i szyny',op='',kroki=[
('1a','Dolny pierścień i słupki',['01a'],[T('4 profile 490 mm, 4 profile 620 mm, kątowniki z obecnej ramy'),K('4')],'Połącz profile ze słupkami na płaskim blacie. Kątowniki dokręć **lekko**.',''),
('1b','Narożniki ustawiają kąty',['01b'],[P(pr+'narozny_3x90','narozny_3x90',4),T('M5 i nakrętki T z zapasu, wrócą do pudełka'),K('4')],'Załóż cztery narożniki od zewnątrz i przykręć je do profili.',''),
('1c','Przekątne pierścienia',['01c'],[T('miara 1 m')],'Obie przekątne mają mieć **749,5 mm**. Liczy się różnica: najwyżej 0,5 mm. Popraw ściskiem po dłuższej.',''),
('1d','Górny pierścień i boki',['01d'],[P(pr+'narozny_3x90','te same',4),T('4 profile 490 mm, kątowniki'),K('4')],'Przełóż narożniki na górę i powtórz pomiar. Potem zmierz przekątne czterech boków: **815,7 mm**, różnica do 0,5 mm.','Kątowniki dokręć na krzyż dopiero teraz.'),
('2a','Profile środkowe, przód i tył',['02a'],[P(pr+'wysokosc_X_100.00','wysokosc_X_100.00',2),T('2 profile 490 mm, kątowniki'),K('4')],'Wstaw wzorzec między górny a środkowy profil przy obu słupkach. Dociśnij i dokręć.',''),
('2b','Profile środkowe, boki',['02b'],[P(pr+'wysokosc_Y_118.50','wysokosc_Y_118.50',2),T('2 profile 490 mm, kątowniki'),K('4')],'Tak samo po bokach, ale wzorcem **118,50**. Te profile wypadają niżej niż w starej ramie.',''),
('2c','Słupek środkowy z tyłu',['02c'],[P(pr+'wzorzec_slupka_205.2','wzorzec_slupka_205.2',1),T('profil 500 mm, kątowniki'),K('4')],'Słupek stoi **przed** tylnym profilem. Wzorzec włóż na dole, potem na górze.',''),
('3a','Lewa szyna Y: baza',['03a'],[P(pr+'wzorzec_konca_szyny_Y_31.5','wzorzec 31,5',1),P(pr+'siodlo_szyny','siodlo_szyny',2),T('szyna MGN15 400 mm, śruby M3x10 z obecnej, nakrętki T M3'),K('2.5')],'Ustaw koniec szyny wzorcem, a środek siodłami. Dokręcaj **od środka na zewnątrz** i przesuwaj siodła razem z kluczem.',''),
('3b','Prawa szyna Y',['03b'],[P(pr+'rozstaw_szyn_A','rozstaw A',1),P(pr+'rozstaw_szyn_B','rozstaw B',1),T('szyna MGN15 400 mm, śruby M3 i nakrętki T M3'),K('2.5')],'Skręć obie listwy w jedną. Ma wejść **bez siły** z przodu, w środku i z tyłu. Wtedy dokręć szynę.',''),
('3c','Zderzaki przednie',['03c'],[P(do+'zderzak_przod','zderzak_przod',2),S('NM3x16',2),N('nakrętka T M3',2),K('2')],'Załóż po jednym za przednim końcem każdej szyny.','Zrób to teraz. Potem zasłonią je mocowania FL i FR.'),
('4a','Szyny Z z przodu',['04a'],[P(pr+'wzorzec_szyn_Z_400','klocek 39,5 / 63',1),P(pr+'siodlo_szyny','siodlo_szyny',1),T('2 szyny MGN15 400 mm, śruby M3, nakrętki T M3'),K('2.5')],'Rama stoi na płaskim blacie, **bez nóżek**. Klocek leży na dolnym profilu wysokością 39,5 mm, a szyna stoi na nim. Siodło ustawia ją na środku słupka.',''),
('4b','Szyna Z z tyłu',['04b'],[P(pr+'wzorzec_szyn_Z_400','klocek 39,5 / 63',1),P(pr+'siodlo_szyny','siodlo_szyny',1),T('szyna MGN15 400 mm, śruby M3, nakrętki T M3'),K('2.5')],'Teraz klocek stoi **na blacie** wysokością 63 mm. Dokręć szynę i wyjmij klocek.',''),
]),
dict(lit='B',tyt='Oś Z: silniki',op='',kroki=[
('5a','Silniki do mocowań',['05a'],[P(oz+'Z_silnik_lewy','Z1'),P(oz+'Z_silnik_tyl','Z2'),P(oz+'Z_silnik_prawy','Z3'),S('M3x10',12,1),K('2.5')],'Po 4 śruby na silnik. Tak samo Z1, Z2 i Z3.',''),
('5b','Z1 i Z3 do ramy',['05b'],[S('M5x14',8,2),S('KM5x14',4,2),TN(12),K('4'),K('3')],'Wsuń od środka ramy i opuść na profil. Śruby **lekko**: dokręcisz je w kroku 12.','Z boku tylko łeb kulisty. Na zwykły łeb z kluczem brakuje miejsca.'),
('5c','Z2 z tyłu',['05c'],[S('M5x14',4,2),TN(4),K('4')],'2 śruby od góry i 2 od przodu. Też lekko.',''),
]),
dict(lit='C',tyt='Napęd XY: gantry i przód',op='',kroki=[
('6a','Tuleje i rolki, lewy uchwyt',['06a'],[P(pv+'uchwyt_gantry_lewy_v2','lewy uchwyt'),T('2 rolki i 4 podkładki'),P(tu+'tuleja_19_4','19,4',1),P(tu+'tuleja_17_3','17,3',1),P(tu+'tuleja_3_6','3,6',1),T('osie: obecne M5x50'),K('4')],'**G1, tył**, od dołu: podkładka, rolka 13,5, tuleja 19,4, podkładka. **G2, przód**, od dołu: podkładka, tuleja 17,3, rolka 12, tuleja 3,6, podkładka.','Najpierw zmierz belkę i rolki. Jeśli rolka ma inną wysokość, patrz „Tuleje: jak dociąć”.'),
('6b','Tuleje i rolki, prawy uchwyt',['06b'],[P(pv+'uchwyt_gantry_prawy_v2','prawy uchwyt'),T('2 rolki i 4 podkładki'),P(tu+'tuleja_19_4','19,4',1),P(tu+'tuleja_17_3','17,3',1),P(tu+'tuleja_3_6','3,6',1),T('osie M5x55, albo obecne M5x50'),K('4')],'**G3, tył**, od dołu: podkładka, tuleja 19,4, rolka 13,5, podkładka. **G4, przód**, od dołu: podkładka, tuleja 3,6, rolka 12, tuleja 17,3, podkładka.','Kolejność jest odwrotna niż z lewej. Osie dokręć 0,5 Nm.'),
('6c','Uchwyty na wózki',['06c'],[S('M3x16',4,'2–3'),T('prawy uchwyt: obecne śruby M3'),K('2.5')],'Najpierw prawy uchwyt, na sztywno. Lewy na razie lekko.','Śruba może wejść w wózek najwyżej 4 mm. Dłuższa go zniszczy.'),
('6d','Belka z szyną X',['06d'],[T('belka karbonowa z szyną X, obecne śruby przelotowe M5'),K('4')],'Wsuń belkę i zostaw równy luz z obu końców. Przesuń gantry kilka razy na całej długości i **dopiero wtedy** dokręć lewy uchwyt.',''),
('7a','Koła na wały silników XY',['07a_ok','07a_zle'],[P(pr+'przymiar_kola_22.5','przymiar koła'),T('4 silniki XY, 4 koła GT2 20T'),T('klucz do wkrętów koła')],'Koło nałóż **piastą do silnika**. Postaw przymiar na czole silnika i dosuń koło do jego wargi. Dokręć wkręty.','Zrób to dla wszystkich czterech silników. Po montażu nie ma dojścia do wkrętów.'),
('7b','Silnik do FL',['07b'],[P(pv+'FL_mocowanie','FL'),S('M3x12',4,1),K('2.5')],'Wał w dół, śruby od dołu.',''),
('7c','FL na ramę',['07c'],[S('M5x14',2,1),S('M5x16',4,2),TN(6),P(do+'podkladka_M5_1_0','pod stopkę',1),K('4')],'Przyłóż z lewej, 33 mm za miejscem docelowym, i przesuń do przodu. Pod stopkę daj 1 mm podkładek.',''),
('8a','Rolka T22 na stole',['08a'],[P(pv+'t022_blok','T22'),P(tu+'tuleja_1_6','1,6',2),S('M5x40',1),N('podkładka M5',2),N('nakrętka M5',1),K('4')],'Od dołu: podkładka, tuleja 1,6, rolka 12, tuleja 1,6, podkładka. Rolka ma się kręcić, ale nie latać w górę i w dół.','Oś tylko 0,5 Nm.'),
('8b','T22 na ramę',['08b'],[S('M5x14',2,1),S('KM5x16',1),TN(3),K('4'),K('3')],'Wsuń od środka drukarki. Dwie śruby od góry, jedna w słupek.',''),
('9a','FR bez silnika',['09a'],[P(pv+'FR_mocowanie','FR'),S('M5x14',3,2),S('M5x20',2,4),TN(5),K('4')],'Przyłóż z prawej, 30 mm wyżej, i opuść. 3 × M5x14 z zewnątrz, 2 × M5x20 od środka.','Kolejność 9a–9d jest ważna. Części się zasłaniają.'),
('9b','Rolka T23 na stole',['09b'],[P(pv+'t023_blok','T23'),P(tu+'tuleja_1_6','1,6',2),S('M5x40',1),N('podkładka M5',2),N('nakrętka M5',1),K('4')],'Taki sam stos jak w T22: podkładka, tuleja 1,6, rolka 12, tuleja 1,6, podkładka.','Oś tylko 0,5 Nm.'),
('9c','T23 na ramę',['09c'],[S('M5x12',2,1),S('M5x14',1,2),TN(3),T('podkładki do wypełnienia szpary przy słupku'),K('4')],'Wsuń od środka. 2 × M5x12 w słupek, 1 × M5x14 w profil Y.','Szparę przy słupku wypełnij podkładkami. Bez nich T23 ugina się pięć razy bardziej.'),
('9d','Silnik FR',['09d'],[S('M3x12',4,1),K('2.5')],'Silnik z kołem włóż od środka i z góry. Śruby od dołu.',''),
]),
dict(lit='B',tyt='Oś Z: łożyska, ramiona, śruby',op='',kroki=[
('10','Górne łożyska',['10'],[P(oz+'Z_lozysko_lewe','Z1'),P(oz+'Z_lozysko_tyl','Z2'),P(oz+'Z_lozysko_prawe','Z3'),S('M5x14',6,'przód 1, tył 2'),TN(6),T('3 × łożysko 608'),K('4')],'Wciśnij łożyska i wsuń uchwyty od środka. Dokręć lekko.','Z3 dopiero po T23, inaczej T23 nie wejdzie.'),
('11a','Kołki w ramiona',['11a'],[P(o4+'Z_ramie_lewe_400','Z1'),P(o4+'Z_ramie_tyl_400','Z2'),P(o4+'Z_ramie_prawe_400','Z3'),N('kołek Ø5×20',6),T('klej epoksydowy')],'Po 2 kołki na ramię. Mają leżeć w rowkach na całej długości i na tej samej wysokości.','Okrągłe gniazdo między kołkami zostaje **puste**. Było na magnes, który nie jest potrzebny.'),
('11b','Nakrętki Tr8',['11b'],[S('M5x30',6,'przód 1, tył 2'),N('nakrętka M5',6),T('3 × nakrętka Tr8x8, klocek'),K('4')],'Po 2 śruby na ramię. Na razie lekko, żeby nakrętka ustawiła się do śruby.',''),
('11c','Ramiona na wózki',['11c'],[S('M3x10',12,2),K('2.5')],'Po 4 śruby na wózek.','Koniecznie z 2 podkładkami. Gwint wózka ma tylko 4 mm.'),
('12a','Śruby Tr8 i sprzęgła',['12a'],[T('3 × śruba Tr8x8 400 mm, 3 × sprzęgło 5/8'),T('klucz do wkrętów sprzęgła')],'Wsuń śrubę od góry przez łożysko i wkręć w nakrętkę. Nad łożyskiem potrzebujesz 41 cm miejsca.',''),
('12b','Śruba stoi na wale silnika',['12b'],[K('4')],'Opuść śrubę, aż **stanie na wale**. Wtedy dokręć sprzęgło. Zjedź ramieniem na dół i dokręć mocowanie silnika, wjedź na górę i dokręć łożysko oraz nakrętkę Tr8.','Sprzęgło nie może nieść stołu: rozciągnie się i stół będzie pływał. Śruba nie może się wyginać.'),
]),
dict(lit='F',tyt='Nóżki',op='',kroki=[
('13a','Stopa na stole',['13a'],[P(no+'nozka_dolna','nozka_dolna',4),P(no+'nozka_wkladka_TPU','wkładka',4),S('M5x45',4),N('nakrętka M5',8),K('4'),T('klucz 8 mm')],'Śruba od spodu, nakrętka blokuje ją w stopie. Wklej wkładkę. Druga nakrętka to kontra, na razie luźna.',''),
('13b','Nóżki do ramy',['13b'],[P(no+'nozka_gorna','N',4),S('M5x16',16,2),N('nakrętka M5',4),TN(16),K('4')],'Połóż ramę na boku. Wciśnij nakrętkę w `nozka_gorna`, przykręć ją i wkręć stopę.','Wypoziomuj trzema nóżkami, czwartą doprowadź do styku. Potem dokręć kontry.'),
]),
dict(lit='C',tyt='Napęd XY: tył i krańcówki',op='',kroki=[
('14a','Nakrętki we wsporniki',['14a'],[P(pv+'RL_wspornik_zewn','RL Z'),P(pv+'RL_wspornik_wewn','RL W'),P(pv+'RR_wspornik_zewn','RR Z'),P(pv+'RR_wspornik_wewn','RR W'),N('nakrętka M5',8)],'Po 2 nakrętki w każdy wspornik, od spodu.','Zrób to przed przykręceniem. Potem od spodu nie ma dojścia.'),
('14b','Wsporniki RL',['14b'],[S('M5x14',8,2),TN(8),K('4')],'RL Z od zewnątrz, RL W od środka. Dociskaj najpierw do profilu Y.',''),
('14c','Wsporniki RR',['14c'],[S('M5x14',8,2),TN(8),K('4')],'Prawa strona to lustro lewej.',''),
('15a','Silnik na sanie',['15a'],[P(pv+'RL_sanie','RL'),P(pv+'RR_sanie','RR'),S('M3x12',8,1),N('nakrętka M5',4),K('2.5')],'Wciśnij po 2 nakrętki naciągu w gniazda sań. Przykręć silnik z kołem, wał w dół.',''),
('15b','Kierunek sań',['15b_ok','15b_zle'],[],'Strzałka na saniach patrzy **do przodu drukarki**.','Odwrotnie założone sanie też wejdą, ale nie da się napiąć paska.'),
('15c','Śruby sań',['15c'],[S('M5x35',8,1),S('M5x45',4),K('4')],'Na stronę: 4 śruby blokady od góry i 2 śruby naciągu od tyłu. Wszystkie luźno, wskaźnik na 0. RR tak samo.',''),
('16a','Krańcówki X i Y',['16a'],[P(kr+'uchwyt_krancowek_XY','XY'),S('M5x14',2,2),S('M2.5x16',4),N('nakrętka M2,5',4),TN(2),K('4'),K('2')],'Uchwyt na bok lewego profilu Y, przy tylnym słupku. Naciśnij obie krańcówki palcem: mają kliknąć.',''),
('16b','Zderzaki i prowadnica wiązki',['16b'],[P(do+'zderzak_tyl_TPU','zderzak tylny',4),P(do+'prowadnica_wiazki_PTFE','prowadnica'),S('M5x12',2,1),TN(2),K('4'),T('klej')],'Zderzaki przyklej przy tylnych wspornikach. Prowadnicę przykręć na górną tylną belkę.',''),
]),
dict(lit='D',tyt='Stół',op='',kroki=[
('tekst','Jak działa stół','''
**Stół leży na trzech kulach.** Każda kula siedzi w rowku z dwóch kołków. Trzy kule w trzech rowkach mają tylko jedno możliwe położenie, więc stół po zdjęciu wraca dokładnie w to samo miejsce.

**Rowki celują w środek stołu.** Nagrzana rama rośnie. Kule przesuwają się wtedy wzdłuż rowków, a rama się nie wygina.

**Trzy silniki Z poziomują stół.** Podnoszą każdy róg osobno, a kule pozwalają mu się przechylić. Robi to `Z_TILT_ADJUST`.

**Sprężyny trzymają stół na kulach.** Każda ciągnie siłą ok. 4 kg w dół. Bez nich stół podskoczy przy szybkim ruchu.

| Część | Po co |
|---|---|
| 3 kule Ø10 w `Z_kula_*` | podpierają ramę stołu |
| 6 kołków Ø5×20 w ramionach | robią trzy rowki |
| 3 szpilki M5 ze sprężyną | dociskają stół do kul |
| 4 śruby M3 ze sprężynami | trzymają płytę grzewczą nad ramą |
| `tulejka_stolu`, 1 szt. | jeden stały punkt płyty, w lewym przednim rogu |

**Magnesy nie są potrzebne.** Sprężyny trzymają mocniej, a magnes słabnie od ciepła. Gniazda Ø10 w ramionach zostaw puste. Części przez to się nie zmieniły, `Z_kula_*` też nie.
'''),
('17a','Trzy rowki, jeden środek',['17a'],[],'Tak ma to wyglądać z góry po założeniu kul.',''),
('17b','Kula na dwóch kołkach',['17b'],[],'Kula dotyka obu kołków i **niczego więcej**. Gniazdo pod nią jest puste.','Klej na wierzchu kołka albo kuli podniesie róg stołu. Zetrzyj go od razu.'),
('17c','Co leży na czym',['17z'],[],'Kolejność od dołu, jeden róg z przodu. Numery to kolejność składania.',''),
('17d','Rama stołu',['17c'],[P(oz+'Z_naroznik_stolu','narożnik',4),S('M5x12',8,1),TN(8),T('profile 2020: 2 × 300 i 2 × 260 mm'),K('4')],'Skręć na płaskim blacie. Przekątne **424,3 mm**, różnica najwyżej 0,5 mm.','Połóż ramę na szybie. Jeśli się kołysze, poluzuj i dociśnij jeszcze raz.'),
('17e','Kule pod ramę',['17d'],[P(oz+'Z_kula_lewa','lewa'),P(oz+'Z_kula_prawa','prawa'),P(oz+'Z_kula_tyl','tylna'),P(pr+'wzorzec_kuli_123.0','wzorzec 123,0'),N('kula Ø10',3),S('M5x12',3,1),TN(3),K('4'),T('klej epoksydowy')],'Wklej kule w gniazda. Dwa przednie uchwyty ustaw równo z rogiem ramy, tylny wzorcem 123,0. Przykręć każdy jedną śrubą.','Przed klejeniem odtłuść kulę i gniazdo.'),
('17f','Szpilki docisku',['17e'],[T('3 × szpilka M5, 65 mm'),TN(3),N('podkładka M5',3),N('nakrętka M5',3),T('klucz 8 mm')],'Wkręć szpilkę w nakrętkę T na **4,5 mm**. Zablokuj ją podkładką i nakrętką w zagłębieniu `Z_kula_*`.','Zrób to przed opuszczeniem ramy na ramiona.'),
('17g','Rama na trzy kule',['17f'],[],'Ustaw ramiona na jednej wysokości i opuść ramę prosto w dół. Dociśnij po kolei każdy róg: **nic nie może się kołysać**.',''),
('18a','Sprężyny docisku',['17g'],[T('3 × sprężyna Ø10×25'),N('podkładka M5',3),N('nakrętka M5 samohamowna',3),T('klucz 8 mm')],'Nałóż na szpilkę od spodu ramienia: sprężynę, podkładkę, nakrętkę samohamowną. Dokręcaj, aż sprężyna będzie miała długość **L**. Wszystkie trzy tak samo.','**L bez wagi:** postaw sprężynę na stole, na nią deseczkę i 4 litry wody (4 kg), zmierz długość. Zielona narzędziowa 10×25 ma wtedy ok. 21 mm. Do niej użyj pręta M4 zamiast M5.'),
('18b','Gotowy róg',['18a'],[],'Tak wygląda przedni lewy róg. Sprawdź palcem: szpilka nie ociera o ramię.',''),
('18c','Płyta grzewcza',['17i'],[P(do+'tulejka_stolu','tulejka_stolu'),T('płyta 310×310, 4 śruby M3, 4 sprężyny, 4 nakrętki M3'),K('2')],'Sprężyny między ramą a płytą. Trzy śruby ściśnij o ok. 1/3 sprężyny, czwartą tylko do styku.','Tulejka tylko w **lewym przednim** rogu.'),
('18d','Jeden punkt stały, trzy ruchome',['17h_ok','17h_ruch'],[],'Z lewej róg z tulejką, z prawej pozostałe trzy. Płyta nagrzana o 80 °C rośnie ok. 0,4 mm i przesuwa się w luźnych otworach.','Tulejka w każdym rogu wygnie płytę przy grzaniu.'),
('tekst','Pierwsze poziomowanie stołu','''
Zrób to po pierwszym uruchomieniu, czyli po kroku 25.

1. Zmierz suwmiarką odstęp płyty od ramy w 4 rogach. Różnica najwyżej **0,3 mm**.
2. Wpisz offset BLTouch w Klipperze: ok. +20 mm w X, 0 w Y. Zmierz dokładnie u siebie.
3. `G28`, potem `PROBE_CALIBRATE` i kartka papieru. Zapisz: `SAVE_CONFIG`.
4. `Z_TILT_ADJUST`. Zejście poniżej 0,025 mm oznacza sukces.
5. Jeszcze raz `G28 Z`, potem `BED_MESH_CALIBRATE` 7×7.
6. **Duże wydruki:** nagrzej stół, czekaj 15–20 minut i dopiero wtedy powtórz punkty 4 i 5.

Rób `Z_TILT_ADJUST` przed każdym wydrukiem. Siatkę wystarczy odnowić po zmianach mechaniki.

### Typowe błędy

| Objaw | Przyczyna | Co zrobić |
|---|---|---|
| `Z_TILT_ADJUST` z każdą próbą gorzej | zła kolejność silników w `printer.cfg` | kolejność: przód-lewy, tył, przód-prawy |
| Pomiar skacze o więcej niż 0,02 mm | stół nie siedzi na kulach | sprawdź klej na kołkach i sprężyny |
| Stół kołysze się pod palcem | kołki na różnej wysokości albo za słaba sprężyna | wciśnij kołki do dna rowka, zmierz długość L |
| Siatka wygląda jak siodło | płyta naciągnięta czterema śrubami | poluzuj czwartą śrubę do styku |
| Pierwsza warstwa zmienia się po nagrzaniu | siatka zrobiona na zimno | nagrzewaj 15–20 minut przed siatką |
| Tył opada z tygodnia na tydzień | tylne ramię pełznie | ramię musi mieć 100% wypełnienia; jeśli nie pomaga, zrób je z aluminium |
| Stół opada po wyłączeniu silników | śruba Tr8x8 nie hamuje sama | normalne; opuść stół na dół przed wyłączeniem |
'''),
]),
dict(lit='E',tyt='Głowica',op='',kroki=[
('19a','Dociski paska',['19a'],[P(px+'docisk_lewy','lewy'),P(px+'docisk_prawy','prawy'),S('KM3x8',8),K('2')],'Po 4 śruby na docisk, 0,4–0,5 Nm.','Zrób to przed założeniem głowicy.'),
('19b','Głowica',['19b'],[T('obecna głowica z BLTouch i jej śruby')],'Mocowanie głowicy i BLTouch zostaje bez zmian.',''),
]),
dict(lit='F',tyt='Płaskowniki',op='',kroki=[
('20a','Płaskowniki na bokach',['20a'],[S('M5x12',8,'razem 4'),TN(8),T('stal 20×3: 3 × 679 mm, 1 × 653 mm, otwory Ø5,5'),K('4')],'Na każdym boku jeden płaskownik leży na ramie, a drugi krzyżuje się z nim na 3 podkładkach. Otwory: 30 mm od dołu ramy i 448 mm u góry. Prawy na dystansie ma przedni górny otwór na 405 mm.','Zmierz rozstaw na gotowej ramie, zanim wywiercisz drugi otwór: 659 mm, a w krótszym 633 mm.'),
('20b','Płaskownik z tyłu',['20b'],[S('M5x12',2,4),TN(2),T('stal 20×3, 679 mm, otwory co 659'),K('4')],'Od lewego słupka na dole do prawego u góry. Dokręcaj, gdy przekątne ramy się zgadzają.','Najpierw załóż dystanse zasilaczy z kroku 22a. Rogi płaskownika zetnij równo ze słupkiem.'),
]),
dict(lit='G',tyt='Elektronika i kable',op='',kroki=[
('21','Pętla kabli stołu',['21'],[P(ka+'stol_petla_staly','stały'),P(ka+'stol_petla_ruchomy','ruchomy'),S('M5x12',4,2),TN(4),K('4')],'Ruchoma część kabli ma 350 mm. Przejedź ręką całą wysokość Z: kabel nie może się naciągać.',''),
('22a','Dystanse za płaskownik',['22a'],[P(el+'zasilacz_dystans_20','dystans',2),T('śruby w kroku 22b')],'Włóż dystanse na środkowy słupek, zanim założysz tylny płaskownik.',''),
('22b','Uchwyty elektroniki',['22b'],[P(el+'taca_Octopus_Max_EZ','OCTOPUS'),P(el+'plytka_Raspberry_Pi4','PI'),P(el+'zasilacz_5V_polka','5V'),P(el+'zasilacz_wspornik_L','PSU L',2),P(el+'zasilacz_wspornik_P','PSU P',2),S('M5x12',6),S('M5x14',4),S('M5x20',2),S('M5x30',2),S('M5x35',2),TN(16),K('4')],'''
| Uchwyt | Śruby | Pod łbem | Pod uchwytem |
|---|---|---|---|
| OCTOPUS / PI | 4 / 2 × M5x12 | 2 | – |
| 5V | 2 × M5x14 | 1 | 3 |
| 24 V: PSU P / PSU L | 2 × M5x14 / 2 × M5x30 | 1 | – / dystans |
| 48 V: PSU P / PSU L | 2 × M5x20 / 2 × M5x35 | 4 / 3 | 3 / 3 i dystans |
''',''),
('23','Elektronika',['23'],[P(el+'wentylatory_4x4010','FAN'),S('M5x16',4),N('nakrętka M5',4),S('M3x8',4),S('M2.5x10',4),T('taśma lub rzep 20 mm do zasilaczy'),K('4'),K('2.5'),K('2')],'Zasilacz stoi na półce i trzyma go taśma. Nie zasłoń jego wentylatora. Lista kabli: `raport/ETAP_8_kable_elektronika.md`.','**230 V zleć elektrykowi.** PE do zasilaczy, ramy i płyty stołu. Zmierz zimną grzałkę: poniżej 2,4 Ω potrzebny jest moduł MOSFET i bezpiecznik 15 A. Zworki 48 V tylko w gniazdach 1, 2, 4 i 9.'),
]),
dict(lit='H',tyt='Paski',op='',kroki=[
('24a','Pętla A, dolna',['24a'],[T('pasek GT2 9 mm')],'Zacisk, G1, RL, T22, FR, G4, zacisk. Środek paska ok. 516 mm od dołu ramy.',''),
('24b','Pętla B, górna',['24b'],[T('pasek GT2 9 mm')],'Zacisk, G3, RR, T23, FL, G2, zacisk. Środek paska ok. 533 mm od dołu ramy.','Pasek ma biec na jednej wysokości ±0,3 mm. Różnicę usuń drukowanymi podkładkami 0,4 i 0,6 mm.'),
('24c','Zęby w zacisku',['24c_ok','24c_zle'],[P(px+'klin_paska','klin_paska',4),T('4 opaski 2,5 mm')],'Z lewej **dobrze**, z prawej **źle**. Włóż pasek zębami w rowki, wsuń klin od tyłu i zaciągnij opaskę wokół klina i paska.','Zęby idą po kołach silników, T22, T23, G2 i G4. Tylne rolki G1 i G3 dotyka grzbiet, więc tam pasuje gładka. W modelu było odwrotnie, sprawdź u siebie.'),
]),
dict(lit='I',tyt='Pierwsze uruchomienie',op='',kroki=[
('tekst','25. Pierwsze uruchomienie','''
**Trzymaj rękę na wyłączniku.**

1. Przesuń gantry i stół ręką do obu końców. Nic nie może ocierać.
2. `QUERY_ENDSTOPS`: naciśnij każdą krańcówkę palcem.
3. `BLTOUCH_DEBUG COMMAND=pin_down`, potem `pin_up`, potem `QUERY_PROBE`.
4. Kierunki, **z paskami zdjętymi z kół**: `STEPPER_BUZZ` dla każdego silnika. Oba silniki jednej pętli (RL i FR, RR i FL) kręcą się w tę samą stronę, patrząc z góry.
5. Po bazowaniu sprawdź `DUMP_TMC`: prąd czterech silników XY ma być jednakowy.
6. Ruch o 10 mm przy 20 mm/s, potem bazowanie Y i X.
7. Naciąg pasków: serwis S1.
8. Poziomowanie: koniec części D.

Zmiany w `printer.cfg` są w `printer_cfg_propozycje.txt`.

**Limity na start:** `max_accel` 3000, `max_velocity` 300, `square_corner_velocity` 5. Input shaper zmierz na docelowych nóżkach i z płaskownikami.
'''),
]),
]
SERW=dict(lit='S',tyt='Serwis',op='',kroki=[
('S1','Naciąg pasków',['S1_naciag'],[K('4'),T('telefon z pomiarem częstotliwości')],'''1. Poluzuj o pół obrotu 4 śruby blokady od góry.
2. Dokręcaj obie śruby naciągu od tyłu po równo, po ćwierć obrotu.
3. Szarpnij **przedni poprzeczny odcinek** paska: ma dać **50 Hz**. Sanie RL napinają pętlę A, RR pętlę B.
4. Dokręć blokadę i zmierz jeszcze raz.''','Pętle mogą różnić się najwyżej o 1 Hz. Powyżej 55 Hz nie napinaj.'),
('S1b','Co dzieje się w środku',['S1b'],[],'Śruba ciągnie nakrętkę w saniach, więc sanie z silnikiem jadą do tyłu. Wspornik stoi.','Z przyszłą pleksą zostaw za śrubami zdejmowany panel albo 4 otwory Ø10.'),
('S2','Podziałka',['S2_podzialka'],[],'Rowek na saniach pokazuje przesunięcie w milimetrach. Zapisz odczyt obu stron po udanym naciągu. Gdy kończy się skala, skróć pasek w zacisku.',''),
('S3','Wymiana paska',['S3_klin_paska'],[P(px+'klin_paska','klin_paska',4),T('opaski 2,5 mm, taśma'),K('4')],'''1. Zapisz podziałkę, poluzuj blokadę i dosuń sanie do 0.
2. Przetnij opaski i wysuń kliny. Głowica i dociski zostają.
3. Sklej nowy pasek ze starym i przeciągnij całą pętlę. Zęby jak w kroku 24c.
4. Naciąg według S1, potem nowy pomiar input shapera.''',''),
('S4','Wymiana rolki',['S4_rolka_T23'],[K('4')],'''- **T23:** poluzuj pasek, wykręć oś od góry, wyjmij rolkę.
- **T22:** odkręć 3 śruby, wyjmij blok i wymień rolkę na stole.
- **Gantry:** poluzuj pasek i wyjmij oś z uchwytu.''','Ułóż tuleje i podkładki w `szablon_tulei`, w kolejności wyjmowania. Ustawiają wysokość paska.'),
('S5','Wymiana silnika',['S5_silnik_FR'],[K('4'),K('2.5')],'''| Silnik | Co odkręcić |
|---|---|
| FR (rysunek) | 4 × M3 od dołu, silnik wychodzi do środka |
| FL | T22 (3 śruby), potem 4 × M3 od dołu |
| RL, RR | 4 śruby blokady i 2 naciągu, sanie wychodzą do przodu z silnikiem |
| Z1, Z2, Z3 | sprzęgło i śruby mocowania, silnik wychodzi z mocowaniem do środka |''','Najpierw wyłącz zasilanie, odłącz przewód i poluzuj pasek. Koło ustaw przymiarem z kroku 7a.'),
('S6','Elektronika',['S6_plyta_wentylatorow'],[K('4')],'Płytę wentylatorów zdejmujesz bez odpinania sterowników. Zostaw zapas przewodu.','Wyłącz zasilanie i odczekaj, aż zgasną diody.'),
('tekst','S7. Przegląd i objawy','''
| Kiedy | Co sprawdzić |
|---|---|
| Po dobie i po 5 h druku | wszystkie M5 w wydrukach, blokada sań, naciąg |
| Co 50 h | naciąg 50 Hz, odczyt podziałki, wkręty kół |
| Co 100 h | luz wałów silników XY: porusz kołem na boki, nie może stukać; rolki; pył z paska |
| Co 200 h | długość trzech sprężyn docisku, smar w wózkach i na śrubach Tr8 |
| Po każdej zmianie mechaniki | input shaper od nowa |

Terminy to moja propozycja, nie dane producentów.

| Objaw | Najpierw sprawdź |
|---|---|
| Fala na ścianie co 2 mm | koła, rolki T22 i T23, wysokość paska |
| Warstwa przesunięta | wkręty kół, naciąg, prąd silników |
| Echo przy rogach | naciąg, płaskowniki, nowy pomiar input shapera |
| Nierówna pierwsza warstwa | tabela błędów w części D |

### Śruby inne niż M5 i dlaczego

| Śruba | Szt. | Dlaczego |
|---|---|---|
| M3x12 / M3x10 | 16 / 24 | gwint silników i wózków Z |
| M3x16 | 4 | lewy uchwyt gantry na wózku |
| M3x8 ISO 7380 | 8 | tulejki w płycie głowicy |
| M3x16 niski łeb | 2 | zderzaki przednie |
| M2,5x16 / M2,5x10 | 4 / 4 | krańcówki / Raspberry Pi |
| M3x8 | 4 | Octopus |
| M3x16 lub M3x18 | 12–16 | wentylatory 4010, nie ma ich na rysunku śrub |

M5x14 z łbem walcowym bywa trudniej dostępna. Zamiennik: M5x16 i **2 podkładki więcej**.
'''),
])
TUL=('tekst','Tuleje rolek: jak dociąć','''
Tuleje trzymają rolki na wysokości paska. Finalne zrób z **rurki Ø5×7 z aluminium albo mosiądzu** (zewnątrz 7, w środku 5–5,2 mm). Drukowane służą tylko do przymiarki.

| Miejsce | Między widełkami | Stos od dołu |
|---|---|---|
| T22, T23 | 17,3 | podkładka 1, **tuleja 1,6**, rolka 12, **tuleja 1,6**, podkładka 1 |
| G1, lewy uchwyt, tył | 34,95 | podkładka 1, rolka 13,5, **tuleja 19,4**, podkładka 1 |
| G2, lewy uchwyt, przód | 34,95 | podkładka 1, **tuleja 17,3**, rolka 12, **tuleja 3,6**, podkładka 1 |
| G3, prawy uchwyt, tył | 34,90 | podkładka 1, **tuleja 19,4**, rolka 13,5, podkładka 1 |
| G4, prawy uchwyt, przód | 34,90 | podkładka 1, **tuleja 3,6**, rolka 12, **tuleja 17,3**, podkładka 1 |

Potrzebujesz: 1,6 mm ×4, 3,6 mm ×2, 17,3 mm ×2, 19,4 mm ×2 i 12 podkładek M5 1 mm. Rurki schodzi 9 cm, z cięciem 10 cm. FL, FR, RL i RR mają koło na wale silnika, więc tulei nie mają.

### Jak zrobić
1. Utnij rurkę ok. 0,5 mm dłuższą.
2. Włóż ją w otwór `szablon_tulei` z właściwym wymiarem i spiłuj do równa z górą. Zdejmij zadziory.
3. Sprawdź suwmiarką. Dopuść ±0,1 mm.
4. Ułóż tuleje w szablonie. Służy też jako tacka przy składaniu.

### Jeśli rolka ma inną wysokość
- Zmierz jej wewnętrzny pierścień: **H**.
- T22 i T23: każda tuleja ma mieć (17,3 − **H** − 2) / 2.
- Uchwyty gantry: długą tuleję zostaw. O różnicę zmień krótką albo podkładkę po drugiej stronie rolki.
- Jeśli podkładka Ø10 ociera o zewnętrzny pierścień, daj między nią a rolkę krótki pierścień z rurki Ø7.
- Pasek nadal o 0,2 mm za wysoko lub za nisko: `tuleja_*_plus` i `_minus` to te same tuleje dłuższe i krótsze o 0,2 mm. Zamieniaj je parami.

### Dlaczego metal i dlaczego 0,5 Nm
Oś dokręcona 0,5 Nm ściska stos siłą ok. 500 N. Na tulei z ASA daje to 29 MPa, a ASA pełznie już od 2–3 MPa. Po kilku dniach rolka miałaby luz. Metal tego nie zauważy. Podkładka metalowa rozkłada nacisk na wydruku. Kleju do gwintów nie używaj przy ASA, bo może pękać.
''')
for c in MONT:
    if c['tyt'].startswith('Napęd XY: gantry'): c['kroki'].insert(0,TUL)
# ---- druk
X={k:v for k,v in json.load(open('cache/plyty/plyty.json',encoding='utf-8')).items() if k[0]!='P'}; SUPP=json.load(open('cache/plyty/podp.json'))
tm=lambda h: f'{int(h)}:{round((h-int(h))*60)%60:02d}'
CO={ # przymierz / po druku ; dalej
'A1':('Przyłóż rantami do końca i boku belki, z obu stron. Zapisz odczyt środka każdego otworu. Długość belki: zaznacz z obu stron kreskę 50 mm, zmierz odległość kresek i dodaj 100 mm.','Masz 4 odczyty i długość.'),
'A2':('Przykręć docisk do płyty głowicy, włóż pasek zębami w rowki i wsuń klin. Zapisz, czy zęby pasują i czy M3 trafia w tulejki.','Pasek nie wysuwa się przy mocnym pociągnięciu ręką.'),
'A3':('Zmierz kątownikiem stalowym szczelinę na 100 mm w każdej z 3 płaszczyzn.','Szczelina najwyżej 0,1 mm. Ten narożnik zostaje jako przyrząd.'),
'A4':('Załóż na lewy profil Y z krańcówkami. Zapisz rozstaw ich otworów (założyłem 9,5 mm).','Obie krańcówki klikają.'),
'A5':('Załóż na lewy przedni róg ramy z silnikiem. Zapisz luz na profilu, przejście M5 i dojście klucza.','Część leży płasko, silnik wchodzi.'),
'A6':('Załóż na lewy tylny róg i przesuń sanie. Sprawdź gniazda nakrętek M5 i wysokość koła względem paska.','Sanie chodzą równo na całej podziałce.'),
'A7':('**Dopiero po pomiarze belki.** Załóż na wózki z belką i rolkami. Zapisz luz belki, trafienie M5 i wysokość rolek.','Nic nie trzeba dociskać siłą.'),
'A8':('Złóż stosy z rozdziału „Tuleje rolek” w uchwytach z płyty 7.','Rolki kręcą się bez luzu góra–dół. Wtedy tnij rurkę.'),
'A9':('Suwmiarką: 39,5 i 63,0; 22,5; 31,5; 123,0 mm. Otwory szablonu tulei: 1,6 / 3,6 / 17,3 / 19,4 głębokości.','Odchyłka najwyżej 0,1 mm. Kroki 2, 3, 4, 7, 17.'),
'A10':('Kątownik, jak przy pierwszym narożniku.','Komplet 4 szt. do kroku 1.'),
'A11':('Suwmiarką: 100,00 i 118,50 mm. Obie sztuki każdej pary muszą być równe.','Różnica w parze najwyżej 0,05 mm. Kroki 2, 3 i 4.'),
'A12':('Skręć obie listwy i zmierz rozstaw: 510,1 mm.','Odchyłka najwyżej 0,1 mm. Krok 3.'),
'B1':('**Kalibracja skurczu.** Po ostygnięciu zmierz długość sań: model ma 92,8 mm. Skurcz w % = zmierzone / 92,8 × 100. Wpisz go w ustawieniach filamentu jako „Skurcz” i potnij resztę płyt od nowa.','Sanie wchodzą we wspornik i nakrętka M5 w gniazdo. Krok 15.'),
'B2':('Silnik ma wejść w gniazdo, M5 przechodzi bez wiercenia.','Krok 5.'),
'B3':('Łożysko 608 wciska się mocnym naciskiem dłoni.','Kroki 5 i 10.'),
'B4':('**Tylko po pomiarze belki i próbie płyty PLA 7.** Zmierz widełki: 34,95 z lewej, 34,90 z prawej.','Belka wchodzi z równym luzem. Krok 6.'),
'B5':('Zmierz widełki T22 i T23: 17,3 mm.','Stos z tulejami wchodzi bez rozpychania. Kroki 8 i 9.'),
'B6':('Przymiarka jak płyty PLA 4 i 5.','Kroki 7, 16 i 17.'),
'B7':('Kołek Ø5 i kula Ø10 wchodzą w gniazda na lekki wcisk.','Kroki 11 i 17.'),
'B8':('Nakrętka M5 wchodzi w gniazdo.','Krok 13.'),
'B9':('Przesuń sanie z płyty ASA 1 po wsporniku.','Krok 14.'),
'B10':('Pasek w rowkach docisku. Podkładki zmierz i posortuj.','Kroki 3, 18, 19 i 24.'),
'B11':('Prowadnica wchodzi na profil, a kotwica w rowek.','Kroki 16, 21 i 23.'),
'B12':('Przymierz do swoich zasilaczy. Ich wymiary to mój szacunek.','Krok 22.'),
'B13':('Przymierz Raspberry Pi i wentylatory 4010.','Kroki 22 i 23.'),
'B14':('Przymierz płytę Octopus.','Krok 22.'),
'C1':('Wkładka ma się uginać pod palcem.','Kroki 13 i 16.')}
MN={'A':'PLA','B':'ASA','C':'TPU'}; sh=lambda f: os.path.basename(f)
def WY(c): q=list(X[c]['wyn'].values()); return sum(p[0] for p in q),sum(p[1] for p in q)
def grupy(L):
    return ', '.join(f'`{sh(f)}`'+(f' ×{n}' if n>1 else '') for f,n,_ in L)
def IM(c):
    n=len(X[c]['plates']); return f'<img src="instrukcja/druk/{c}_1.png">' if n==1 else '<span class="im2">'+''.join(f'<img src="instrukcja/druk/{c}_{i+1}.png">' for i in range(n))+'</span>'
def strona(c):
    v=X[c]; w=WY(c); k=f'{MN[c[0]]} {c[1:]}'; a,b=CO[c]; n=sum(q[1] for q in v['L']); sp=any(SUPP.get(f'{c}_{i+1}') for i in range(len(v['plates'])))
    t=f'''<div class="dr" markdown="1">
{IM(c)}
<div markdown="1">

**Plik:** `{os.path.basename(v['plik'])}.3mf`

**Płyt w pliku:** {len(v['plates'])}. **Sztuk:** {n}. **Czas:** {tm(w[0])}. **Filament:** {w[1]:.0f} g.

**Ustawienia:** warstwa {str(v['lay']).replace('.',',')} mm, {v['wal']} {'obrysy' if v['wal']<5 else 'obrysów'}, wypełnienie {v['inf']}%.

**Podpory:** {'niebieskie na rysunku' if sp else 'brak'}.

</div></div>

**Części:** {grupy(v['L'])}

**Sprawdź:** {a}

**Dalej:** {b}
'''
    return k,v['name'],t
DS=[]
def sumy(l):
    q=[WY(c) for c in X if c[0]==l]; return sum(sum(x[1] for x in X[c]['L']) for c in X if c[0]==l),sum(p[0] for p in q),sum(p[1] for p in q)
ILE=lambda g: f'{g/1000:.1f} kg' if g>=100 else f'{g:.0f} g'
SM={l:sumy(l) for l in 'ABC'}
ks=sorted(X,key=lambda c:(c[0],int(c[1:]))); LISTAD='| Płyta | Zawartość | Szt. | Czas | Filament |\n|---|---|---|---|---|\n'+''.join(f"| {MN[c[0]]} {c[1:]} | {X[c]['name']} | {sum(q[1] for q in X[c]['L'])} | {tm(WY(c)[0])} | {WY(c)[1]:.0f} g |\n" for c in ks)
DRUK1=open('cache/druk_wstep.md',encoding='utf-8').read().split('@@@'); fm=lambda t: t.replace('@LISTA@',LISTAD).replace('@SUMY@',''.join(f"| {n} | {SM[l][0]} | {SM[l][1]:.0f} h | {ILE(SM[l][2])} | {z} |\n".replace('.',',') for l,n,z in(('A','PLA','2 kg'),('B','ASA',f'{SM["B"][2]/1000*1.2:.1f} kg'),('C','TPU','najmniejsza szpula'))))
kd=[('tekst','Druk na P2S: ustawienia',fm(DRUK1[0])),('tekst','Druk: kolejność płyt',fm(DRUK1[1]))]
buf=[]
for i,c in enumerate(ks):
    k,nm,t=strona(c); buf.append((k,nm,t))
for i in range(0,len(buf),2): kd.append(('tekst',' i '.join(b[0] for b in buf[i:i+2]),'\n\n'.join(f'### {b[0]}. {b[1]}\n\n{b[2]}' for b in buf[i:i+2])))
CZD=dict(lit='P',tyt='Druk krok po kroku',op='',kroki=kd)
CZM=dict(lit='M',tyt='Pomiar obecnej drukarki',op='',kroki=[('tekst','Najpierw pomiar',"""Zanim wydrukujesz mocowania, zmierz obecną drukarkę. Do tego są dwa osobne pliki:

| Plik | Do czego |
|---|---|
| `POMIARY_INSTRUKCJA.pdf` | 33 kroki po kolei, każdy z rysunkiem |
| `POMIARY_formularz.xlsx` w folderze `POMIARY_OD_JAKUBA/wyniki` | tu wpisujesz wyniki |

Do pomiaru wydrukuj tylko płytę `druk/POMIARY/POMIARY_1`. Szablony belki są na płycie PLA 1.

### Co zależy od pomiarów

| Część | Zależy od | Co się zmieni |
|---|---|---|
| Uchwyty gantry, lewy i prawy | M15, M16, M21 do M27, M33 do M36 | miejsce na belkę, otwory, położenie i wysokość rolek |
| Mocowanie uchwytów do wózków Y | M15, M16, M11 | rozstaw i długość śrub M3 |
| Zacisk paska przy głowicy | M44, M45, M46, M50 | otwory, wysokość obu pasków, rowek na pasek |
| Połączenie głowicy z wózkiem X | M40 do M45, M48 | płyta pośrednia, tylko jeżeli obecna nie pasuje |
| Mocowania silników XY | M2, M3, M53 | luz nad silnikiem, regulacja |
| Oś Z | M60, M62, M63 | otwory pod wózek, klocek nakrętki, wysokość |
| Uchwyt krańcówek | M64 | otwory |
| Śruby M5 i nakrętki T | M8 | długości na liście zakupów |""")])
CZESCI=[CZ0,CZM,CZD]+MONT+[SERW]
KOD={'FL_mocowanie':'FL','FR_mocowanie':'FR','t022_blok':'T22','t023_blok':'T23'}
GALERIA=[]
for c in ks:
    for f,n,_ in X[c]['L']:
        if c=='A8' and ('plus' in f or 'minus' in f): continue
        if c[0]!='A' or c in('A1',) or c in('A3','A8','A9','A11','A12'):
            GALERIA.append((f,sh(f).replace('_',' '),4 if 'narozny' in f else n))
