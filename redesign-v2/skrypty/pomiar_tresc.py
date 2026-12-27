# Tresc instrukcji pomiarowej (Etap 14): strony wspolne dla POMIARY_STANU_OBECNEGO.pdf i rozdzialu w INSTRUKCJA_MONTAZU
import re
from pomiary_lista import L,GR,baza,ZDJ
def tomd(t):
    def tb(m):
        R=re.findall(r'<tr[^>]*>(.*?)</tr>',m.group(0),re.S); o=[]
        for i,x in enumerate(R):
            c=[re.sub(r'<[^>]+>','',re.sub(r'</?b>','**',q)).strip() for q in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',x,re.S)]; o.append('| '+' | '.join(c)+' |'); 
            if i==0: o.append('|'+'---|'*len(c))
        return '\n\n'+'\n'.join(o)+'\n\n'
    t=re.sub(r'<table.*?</table>',tb,t,flags=re.S); t=re.sub(r'<img src="([^"]+)">',r'![](\1)',t); t=re.sub(r'<div class="fg[^>]*>(.*?)</div>',lambda m:'\n'+m.group(1).replace(')![',')\n![')+'\n',t,flags=re.S); t=re.sub(r'<div class="wr">(.*?)</div>',r'> \1',t,flags=re.S); t=re.sub(r'</?div[^>]*>','',t); return re.sub(r'\n{3,}','\n\n',t)
def wmd(t): return re.sub(r'<div class="(wr|ob)">','<div class="\\1" markdown="1">',t).replace('"><div>\n','"><div markdown="1">\n')
def tab(*nr,pole=True):
    r=[q for q in L if baza(q[0]) in nr or q[0] in nr]
    return '<table class="pm"><tr><th>Nr</th><th>Co zmierzyć</th><th>Czym</th><th>Oczekiwane</th><th>Zmierzone</th></tr>'+''.join(f'<tr class="{"k" if q[6] else ""}"><td><b>{q[0]}</b>{" ●" if q[6] else ""}</td><td>{q[1]}</td><td>{q[7]}</td><td>{q[2]}</td><td class="po"><span>{q[5]}</span></td></tr>' for q in r)+'</table>'
def st(*f): return ''.join('<div class="fg s"><img src="instrukcja/%s.png"></div>'%q for q in f)
def im(*f): return '<div class="fg n%d">'%len(f)+''.join(f'<img src="instrukcja/{q}.png">' for q in f)+'</div>'
S=[]   # (id, tytul, html/markdown)
S.append(('Zanim zaczniesz','''Zmierz drukarkę taką, jaka stoi teraz, ze starymi mocowaniami. Wartości wpisz do formularza i odeślij. Dopiero potem dopasuję cały projekt.

<div class="wr">**Teraz drukuj tylko płyty z folderu `druk/POMIARY`.** Wszystkie mocowania (PLA 2 do 12 i ASA) poczekają na projekt dopasowany do pomiarów.</div>

**Kolejność**

1. Wydrukuj płytę POMIARY 1 (ok. 1 h 32 min, 43 g PLA). POMIARY 2 tylko, jeżeli nie masz szablonów belki z PLA 1.
2. Zrób zdjęcia F1 do F8 z listy na końcu, zanim cokolwiek odkręcisz.
3. Zmierz części A, B i D oraz M46 do M48 przy złożonej drukarce.
4. Zdejmij głowicę z wózka X i wyjmij belkę. Zmierz C i resztę E.
5. Zmierz drobne rzeczy z części F i G.
6. Odeślij jeden wypełniony formularz i zdjęcia F1 do F10.

**Formularz, wybierz jedno:** `POMIARY_formularz.csv` w Excelu albo wydrukowany `POMIARY_formularz.pdf`, wypełniony długopisem i sfotografowany. W Excelu pisz z **przecinkiem** (7,05), bo kropkę zamienia na datę.

**Kropka ● przy numerze oznacza pomiar konieczny.** Reszta jest pomocnicza. Czego nie da się zmierzyć, zostaw puste i napisz „brak”.

**Narzędzia:** suwmiarka z głębokościomierzem, miara stalowa 1 m, śruba M3, klucze imbusowe 2,5 / 3 / 4 mm, miernik do grzałki, telefon do zdjęć.

**Jak mierzyć**

- Wyłącz drukarkę, wyjmij wtyczkę i poczekaj, aż dysza i stół ostygną.
- Milimetry, jedno miejsce po przecinku. Suwmiarką podaj dwa miejsca.
- Długości ponad 150 mm mierz miarą stalową. Zahacz ją od kreski 100 mm i odejmij 100, bo zaczep na końcu ma luz.
- Każdy pomiar konieczny zrób dwa razy. Różnica ponad 0,3 mm: zmierz trzeci raz.
- Lewa i prawa strona: patrzysz od przodu drukarki.
- Rozstaw otworów: zmierz od lewej krawędzi jednego do lewej krawędzi drugiego. Wtedy średnica się skraca.''','p1'))
S.append(('Dwa wydruki do pomiaru','''Ustawienia są wpisane: P2S, dysza 0,4 mm, stół Textured PEI, zwykły PLA, bez podpór. Otwórz `.3mf` w Bambu Studio, przypisz szpulę PLA, potnij i drukuj. Pliki `.gcode.3mf` są już pocięte.

'''+im('druk/P1_1','druk/P2_1')+'''

| Płyta | Zawartość | Czas | Filament |
|---|---|---|---|
| **POMIARY 1** Małe przyrządy | linijka od zera, sprawdzian rolek, sprawdzian rowka, 4 szablony wózków | 1 h 32 min | 43 g |
| **POMIARY 2** Szablony belki | szablon lewy i prawy | 11 min | 4 g |

POMIARY 2 to te same szablony co dawna płyta PLA 1. Jeżeli masz je już wydrukowane, użyj ich.

**Sprawdź wydruki, zanim zaczniesz**

Usuń nitki i „stopę słonia” z krawędzi, które dotykają części. Potem zmierz suwmiarką. Różnicę przeliczę, nie drukuj ponownie.

'''+tab('M0')+'''

| Przyrząd | Do pomiaru |
|---|---|
| Sprawdzian rowka | M8 |
| Szablony wózków 25x25, 25x20, 20x20, 15x16 | M15, M41, M60 |
| Szablony belki, lewy i prawy | M23, M24 |
| Linijka od zera | M30, M32 |
| Sprawdzian rolek | M33 |''','p2'))
S.append(('Które przyrządy pasują przy starych mocowaniach','''Większość przyrządów zaprojektowałem do **składania nowej ramy**, z szynami Y na górze profili. Teraz szyny są na boku, więc części z nich nie da się przyłożyć.

| Przyrząd | Teraz? | Dlaczego i co zamiast |
|---|---|---|
| Szablony belki | **tak, po wyjęciu belki** | rant opiera się o koniec belki, a ten siedzi w starym mocowaniu |
| Linijka od zera, sprawdziany, szablony wózków | **tak** | zrobione do tego pomiaru |
| Narożnik ramy 3x90 | tylko przy pustym narożniku | w narożnikach przeszkadzają stare mocowania i kątowniki. Zamiast tego przekątne M4 i M5 |
| Wzorzec wysokości X 100,00 | możliwy, niepotrzebny | ten sam wymiar mierzysz suwmiarką w M6 |
| Wzorzec wysokości Y 118,50 | **nie** | to wysokość z nowego projektu, teraz prześwit ma ok. 100 mm |
| Siodło szyny | **nie** | wymaga szyny leżącej na górze profilu |
| Listwy rozstawu szyn A i B | **nie** | widełki wchodzą na szyny od góry. Zamiast tego M17 |
| Wzorzec końca szyny Y 31,5 | **nie** | działa z szyną na górze. Zamiast tego M13 |
| Wzorzec słupka 205,2 | możliwy, niepotrzebny | wystarczy miara w M7 |
| Wzorzec kuli, szyn Z, przymiar koła, szablon tulei | **nie** | należą do nowych części |

Narożników, siodeł i listew **nie drukuj teraz**. Przydadzą się przy skręcaniu ramy, a ich wymiary mogą się zmienić po Twoich pomiarach.''','p3'))
S.append(('A. Rama: długości','''Mierz po zewnętrznych ściankach profili. Rysunek pokazuje wymiary u góry, te same powtórz na dole.
'''+im('pom_01_rama')+tab('M1','M2','M3'),'a1'))
S.append(('A. Rama: przekątne','''Dwie przekątne tej samej ściany mają być równe. Różnica do 1 mm jest dobra, większa oznacza skręconą ramę. Dotykaj miarą zewnętrznych naroży słupków.
'''+im('pom_02_przekatne','pom_02_boki')+tab('M4','M5')+'''
Jeżeli do przekątnej nie da się dojść, bo przeszkadza stół albo głowica, wpisz „brak”. Najważniejsze są dwie przekątne góry.''','a2'))
S.append(('A. Rama: wysokość profili środkowych','''Zmierz suwmiarką odstęp między **górną ścianką** profilu środkowego a **dolną ścianką** profilu górnego. Suwmiarka musi stać pionowo.
'''+im('pom_03_przeswit','pom_03_slupek')+tab('M6','M7'),'a3'))
S.append(('A. Rama: głębokość rowka','''Wkładaj kolejne języki sprawdzianu w pusty rowek słupka, od 5,0 do 6,5. Wpisz **najdłuższy język, przy którym ramiona przyrządu dotykają profilu**. Sprawdź głębokościomierzem suwmiarki.
'''+im('pom_04_rowek')+tab('M8')+'''
Od tego wymiaru zależy, jakie nakrętki T i jak długie śruby M5 wejdą do profilu.''','a4'))
S.append(('B. Szyna Y','''W modelu szyna leży na **wewnętrznej, bocznej** ściance profilu środkowego. Jeżeli u Ciebie jest inaczej, opisz to w M10 i zrób zdjęcie.
'''+st('pom_05_szyna','pom_05_otwory')+tab('M10','M11','M12','M13','M14')+'''
M14: model ma 25 mm z przodu i 15 mm z tyłu, a nowy projekt zakłada po 20 mm. Ten pomiar rozstrzygnie.''','b1'))
S.append(('B. Wózek Y: rozstaw śrub i długość','''Przykładaj szablony do łbów czterech śrub, które trzymają stare mocowanie na wózku. Właściwy szablon wchodzi na wszystkie cztery łby naraz. Na szablonie pierwsza liczba to rozstaw w poprzek szyny, druga wzdłuż niej.
'''+st('pom_06_wozek','pom_06_dlugosc')+tab('M15','M16')+'''
**Łby schowane w mocowaniu:** zmierz suwmiarką od lewej krawędzi jednego łba do lewej krawędzi drugiego. Bez dojścia do śrub sprawdź samą długość wózka M16: ok. 59 mm to MGN15H, ok. 42 mm to MGN15C.''','b2'))
S.append(('B. Odległość między wózkami','''Zmierz między płaskimi ściankami wózków, do których przykręcone są mocowania gantry. Raz z wózkami z przodu, raz z tyłu. Różnica pokaże, czy szyny są równoległe.
'''+im('pom_07_wozki')+tab('M17')+'''
**Gdy ścianki zasłaniają mocowania:** zmierz między bocznymi ściankami profili środkowych i odejmij z każdej strony wysokość wózka nad profilem (16 mm w modelu). Zapisz w uwagach, że to pomiar pośredni.''','b3'))
S.append(('Wyjęcie głowicy i belki','''Końce belki siedzą w starych mocowaniach. Otworów nie da się pewnie zmierzyć bez jej wyjęcia, a od nich zależy cały nowy uchwyt gantry. To jedyny demontaż w tej instrukcji.

1. Najpierw zmierz **część D** oraz **M46 do M48** i zrób zdjęcia F1 do F8.
2. Podeprzyj głowicę, na przykład kartonem położonym na stole.
3. Zluzuj napięcie pasków. Oznacz oba paski taśmą: „dolny” i „górny”.
4. Wyjmij końce pasków z zacisków przy głowicy.
5. Odkręć 4 śruby M3, które trzymają płytę głowicy na wózku X. Odłóż głowicę na podparcie, przewodów nie odpinaj.
6. Odkręć śruby przechodzące przez belkę w obu mocowaniach.
7. Wysuń belkę razem z szyną X. Gdy nie wychodzi, odkręć jedno mocowanie od wózka Y (4 śruby M3).

<div class="wr">**Nie zsuwaj wózków z szyn.** Mogą z nich wypaść kulki. Końce szyn zabezpiecz opaską zaciskową albo taśmą. **Nie wierć i nie przycinaj belki.**</div>

**Bez wyjmowania belki** da się zmierzyć tylko w przybliżeniu: rozstaw łbów śrub z lewej i z prawej strony (M26) i widoczny odcinek między mocowaniami. Wpisz te wartości z dopiskiem „przybliżone”. Na ich podstawie nie zrobię jeszcze ostatecznych uchwytów.

Po pomiarze możesz złożyć wszystko z powrotem w odwrotnej kolejności.''','c0'))
S.append(('C. Belka: długość i rozstaw otworów','''**To najważniejszy pomiar.** W modelu belka ma 500 mm, a w wiadomości podałeś 400 mm. Między wózkami na bokach profili jest ok. 457 mm: belka 400 mm zmieści się między nimi, belka 500 mm nie.
'''+im('pom_08_belka')+tab('M20','M21','M26')+im('pom_08_koniec')+tab('M22','M25','M27'),'c1'))
S.append(('C. Belka: otwory, szablon','''Szablon lewy przyłóż do lewego końca, prawy do prawego. Wysoki rant dociśnij do **czoła belki**, a długi rant do jej **przedniego boku**. Otwór widać w okienku z podziałką co 1 mm: długie kreski są co 10 mm. Osobne długie nacięcia pokazują otwory z modelu.
'''+im('pom_09_szablon')+tab('M23','M24')+'''
Odczytaj lewą i prawą krawędź otworu. Środek to ich suma podzielona przez 2. Potem sprawdź suwmiarką: od czoła belki do bliższej krawędzi otworu plus połowa średnicy M25. Wpisz wartość z suwmiarki.

Nacięcie z modelu wypada na środku otworu: belka jest zgodna z modelem.''','c2'))
S.append(('D. Wysokości: linijka od zera','''Połóż półkę linijki na **górze profilu środkowego** (bocznego). Ząbek pod półką ma dotykać boku profilu. Ścianka z podziałką stoi wtedy 20 mm od profilu i omija szynę. Patrz prostopadle do podziałki.
'''+st('pom_10_linijka','pom_10_odczyt')+tab('M30','M31','M32')+'''
Wysokość ponad profilem wpisz z plusem, poniżej z minusem. Środek paska to średnia z jego górnej i dolnej krawędzi. Rysunek jest poglądowy: u Ciebie belka i paski mogą być wyżej albo niżej.''','d1'))
S.append(('D. Rolki na gantry','''Włóż sprawdzian między kołnierze rolki, od strony bez paska. **Najmniejsza szczelina, która wchodzi do dna, to średnica.** Zacznij od 12. Przy każdej rolce zapisz też, czy pod paskiem ma zęby.
'''+st('pom_11_sprawdzian','pom_11_rolki')+tab('M33','M34','M35','M36')+'''
M34 do M36 mierz na rolce zdjętej ze śruby albo suwmiarką od góry. Przy różnych rolkach zapisz każdą osobno w uwagach.''','d2'))
S.append(('D. Położenie rolek','''Zmierz od przedniej ścianki belki do środka śruby każdej rolki. Prościej: do bliższej krawędzi śruby plus połowa jej średnicy.
'''+im('pom_12_polozenie')+tab('M37')+'''
Rysunek pokazuje mocowanie z modelu. Jeżeli u Ciebie rolki stoją jedna nad drugą albo za belką, wpisz to w uwagach i dołącz zdjęcie F5.''','d3'))
S.append(('E. Oś X: szyna i wózek','''Szerokość szyny mówi, co jest zamontowane. Model ma MGN9H, rysunki w pracy wskazują otwory 20x20 (MGN12H), a tekst pracy mówi o MGN15.
'''+st('pom_13_osX','pom_13_bok')+tab('M40','M41','M42','M43')+'''
Jeżeli szyna X leży na **górze** belki, a nie z przodu, zmierz M42 od przedniej ścianki belki, a M43 od górnej ścianki belki. Dopisz to w uwagach.''','e1'))
S.append(('E. Płyta głowicy i pasek','''Płyta głowicy to drukowana część między wózkiem X a głowicą. Do niej przykręcany jest zacisk paska. Rysunek pokazuje płytę z modelu. Jeżeli Twoja wygląda inaczej, zmierz to, co się zgadza, a resztę pokaż na zdjęciu z linijką obok.
'''+im('pom_14_plyta')+tab('M44','M45')+'''
M45d: wkręć palcami śrubę M3 w każdą wkładkę. Wchodzi bez oporu na 3 obroty: gwint M3.''','e2'))
S.append(('E. Pasek przy głowicy i dysza','''**Zmierz to przed wyjęciem pasków i zdjęciem głowicy.** Środek paska to średnia z jego górnej i dolnej krawędzi. Paski mierz tuż przy głowicy, a nie przy rolkach.
'''+im('pom_15_pasek')+tab('M46','M47','M48'),'e3'))
S.append(('F. Pasek i silniki',im('pom_16_silnik')+tab('M50','M51','M52','M53','M54','M55')+'''
M55: odetnij albo znajdź ścinek paska, najlepiej ponad 300 mm. Zważ go i podaj masę oraz długość.''','f1'))
S.append(('G. Oś Z, krańcówki, stół',im('pom_17_drobne')+tab('M60','M61','M62','M63','M64','M65','M66')+'''
M60 mierz jak wózek Y: szablonami albo suwmiarką. M65: wtyczka wyjęta, przewody grzałki odłączone od płyty głównej, miernik na najmniejszym zakresie Ω.''','g1'))
S.append(('Zdjęcia do zrobienia','''Zrób je **przed** odkręcaniem, przy dobrym świetle. Na zbliżeniach połóż obok linijkę albo miarę.

<div class="ob"><img src="instrukcja/pom_18_zdjecia.png"><div>

- **F1** cała góra drukarki
- **F2** gantry prosto z góry
- **F3** lewe mocowanie, z zewnątrz
- **F4** prawe mocowanie, z zewnątrz
- **F5** lewe mocowanie od wewnątrz, z wózkiem i rolkami
- **F6** głowica z przodu
- **F7** głowica z tyłu: płyta, wózek X, zacisk paska
- **F8** jeden silnik XY z kołem i paskiem
- **F9** belka po wyjęciu: oba końce z otworami, obok miara
- **F10** tabliczka silnika XY i silnika Z

</div></div>''','h1'))
def arkusz(a,b):
    return '<table class="pm ark"><tr><th>Nr</th><th>Opis</th><th>Oczekiwane</th><th>Zmierzone</th><th>Uwagi</th></tr>'+''.join(f'<tr class="{"k" if q[6] else ""}"><td><b>{q[0]}</b>{" ●" if q[6] else ""}</td><td>{q[1]}</td><td>{q[2]}</td><td class="po"><span>{q[5]}</span></td><td></td></tr>' for q in L[a:b])+'</table>'
def zdjecia(): return '<table class="pm ark"><tr><th>Nr</th><th>Zdjęcie</th><th>Zrobione</th><th>Uwagi</th></tr>'+''.join(f'<tr class="k"><td><b>{k}</b></td><td>{t}</td><td class="po"></td><td></td></tr>' for k,t in ZDJ)+'</table>\n\n**Co jeszcze wygląda inaczej niż na rysunkach**\n\n'+'<div style="border-bottom:1px solid #999;height:9mm"></div>'*9
KON=('Co zrobię z wynikami','''1. Wpiszę wartości do jednego pliku `pomiary.json`. Numery M1, M2… są takie same jak w formularzu.
2. Skrypt `przebuduj.py` sprawdzi je i pokaże, co mieści się w regulacji nowych części, co przeliczy się samo, a co wymaga zmiany konstrukcji.
3. Przebuduję części, złożenie, kontrole kolizji, płyty do druku i instrukcję.
4. Dostaniesz nowe pliki i listę zmian. Wtedy zaczniesz druk.

| Część | Zależy od | Co się zmieni |
|---|---|---|
| Uchwyty gantry, lewy i prawy | M15, M16, M21 do M27, M33 do M36 | miejsce na belkę, otwory, położenie i wysokość rolek |
| Mocowanie uchwytów do wózków Y | M15, M16, M11 | rozstaw i długość śrub M3 |
| Zacisk paska przy głowicy | M44, M45, M46, M50 | otwory, wysokość obu pasków, rowek na pasek |
| Połączenie głowicy z wózkiem X | M40 do M45, M48 | płyta pośrednia, tylko jeżeli obecna nie pasuje |
| Mocowania silników XY | M2, M3, M53 | luz nad silnikiem, regulacja |
| Oś Z | M60, M62, M63 | otwory pod wózek, klocek nakrętki, wysokość |
| Uchwyt krańcówek | M64 | otwory |
| Śruby M5 i nakrętki T | M8 | długości na liście zakupów |

**Belka 400 mm zmieni najwięcej.** Nowe szyny Y leżą na górze profili, 510 mm od siebie. Uchwyty musiałyby wtedy sięgnąć po ok. 50 mm dalej z każdej strony. To nowa konstrukcja i nowe obliczenie sztywności.

**Do poprawienia mam już teraz:** zacisk paska trzyma pasek ok. 2 mm niżej, niż prowadzą go rolki. Wyrównam to razem z nowym zaciskiem.

**Założenie do potwierdzenia.** „Mocowanie głowicy” rozumiem jako połączenie głowicy z wózkiem osi X i zacisk paska. Samej głowicy i mocowania BLTouch nie zmieniam.

**Wstrzymaj druk do czasu dopasowania**

| Płyty | Dlaczego |
|---|---|
| PLA 2 zacisk paska | zależy od M44 do M46 i M50 |
| PLA 4 krańcówki | zależy od M64 |
| PLA 5 i 6 mocowania FL i RL | zależą od ramy i silników |
| PLA 7 uchwyty gantry | zależą od belki, wózków i rolek |
| PLA 3 i 8 do 12 przyrządy i tuleje | wymiary mogą się zmienić z ramą i rolkami |
| ASA 1 do 14, TPU | części końcowe |''','k1')
