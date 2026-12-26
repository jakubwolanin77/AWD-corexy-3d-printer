# Etap 13: tuleje rolek, przymiary, stół, druk na P2S

**Żadna część z prototypów PLA nie zmieniła się w tym etapie.** Wydruki z płyt PLA 1–7 pasują do obecnego modelu. Nowe są tylko tuleje i cztery przymiary.

Wszystko sprawdzone w modelu CAD i w Bambu Studio. **Nic nie było drukowane ani montowane.**

## 1. Tuleje rolek
| Miejsce | Między widełkami | Stos od dołu |
|---|---|---|
| T22 i T23 | 17,3 | podkładka 1, tuleja 1,6, rolka 12, tuleja 1,6, podkładka 1 |
| G1, lewy uchwyt, tył | 34,95 | podkładka 1, rolka 13,5, tuleja 19,4, podkładka 1 |
| G2, lewy uchwyt, przód | 34,95 | podkładka 1, tuleja 17,3, rolka 12, tuleja 3,6, podkładka 1 |
| G3, prawy uchwyt, tył | 34,90 | podkładka 1, tuleja 19,4, rolka 13,5, podkładka 1 |
| G4, prawy uchwyt, przód | 34,90 | podkładka 1, tuleja 3,6, rolka 12, tuleja 17,3, podkładka 1 |

- Luz w stosie: 0–0,11 mm. Błąd wysokości rolki: od −0,20 do +0,10 mm, przy dopuszczalnym ±0,3 mm.
- **Finalne tuleje utnij z rurki Ø5×7** z aluminium albo mosiądzu, 10 cm wystarczy na komplet. `tuleje/szablon_tulei` ustala długość.
- Drukowane tuleje są tylko do przymiarki. Wersje `_plus` i `_minus` różnią się o 0,2 mm.
- **Oś rolki dokręć 0,5 Nm, nie 1 Nm jak wcześniej.** To ok. 500 N ściskania:

| Element | Nacisk | Granica |
|---|---|---|
| podkładka na wydruku z ASA | 8,8 MPa | krótkotrwale w porządku; dociśnie się, więc sprawdź luz po dobie |
| tuleja z ASA | 29 MPa | pełznie już od 2–3 MPa, dlatego nie na stałe |
| tuleja metalowa | 26,5 MPa | bez znaczenia dla metalu |

Rolki przy FL, FR, RL i RR nie występują: tam jest koło na wale silnika. Ustawia je `przymiar_kola_22.5`.

## 2. Przymiary ramy
Nowe: `wzorzec_slupka_205.2`, `wzorzec_konca_szyny_Y_31.5`, `wzorzec_kuli_123.0`, `przymiar_kola_22.5`. Pełna tabela przyrząd–wymiar jest w instrukcji i w `przyrzady/MONTAZ_RAMY.md`.

Bez przyrządu zostają: uchwyty elektroniki (miara, ±1 mm wystarczy), odległość słupków (ustala ją długość profili 490 mm) i otwory płaskowników (wiercone według gotowej ramy).

## 3. Stół
Osobny rozdział instrukcji: zasada trzech kul, przekrój, widok rozłożony, montaż, pierwsze poziomowanie i tabela błędów. **Magnesy odpadły** z listy zakupów. Gniazda w ramionach zostają puste, części się nie zmieniły.

## 4. Druk na Bambu Lab P2S
| Materiał | Plików | Części | Czas | Zużycie |
|---|---|---|---|---|
| PLA, prototypy i przyrządy | 12 | 59 | 53 h | 1,4 kg |
| ASA | 14 | 120 | 113 h | 2,6 kg |
| TPU | 1 | 8 | 2 h | 32 g |

- Każda część mieści się w polu 256 × 256 × 256 mm. Bambu Studio pocięło wszystkie płyty bez błędów i ostrzeżeń.
- Położenie każdej części w pociętym pliku porównałem z planem.
- W częściach nośnych z ASA zostawiłem 6 obrysów i min. 60% wypełnienia, bo tak podaje praca i na tym opiera się obliczona sztywność. Tylko uchwyty elektroniki mają 4 obrysy i 40%.
- Przesuwne sanie z płyty ASA 1 służą też do pomiaru skurczu. Po nim potnij pozostałe płyty od nowa.
- Twoich profili w Bambu Studio nie zmieniałem. Nowe zaczynają się od „AWD” i leżą w `druk/profile`.

## 5. Instrukcja
104 strony A4, każdy krok na osobnej stronie. Obejrzałem wszystkie. Poprawiłem m.in.: ucięte miniatury, źle złożony opis obok rysunków płyt, wychodzące za stronę nazwy plików, liczbę tulei w kroku 6a.

Suma śrub i nakrętek ze wszystkich kroków zgadza się z listą. Nakrętek M5 jest **39, nie 35** jak w etapie 12.

## 6. Czego jeszcze nie wiem
| Co | Co wstrzymuje |
|---|---|
| długość belki i jej otwory | uchwyty gantry, ASA 4 |
| wysokość rolek i ich łożyska | długość tulei |
| które rolki gantry są zębate | wymianę rolek G1 i G3 na gładkie |
| gwint tulejek w płycie głowicy, rozstaw krańcówek | dociski paska i uchwyt XY z ASA |
| wymiary zasilaczy | uchwyty zasilaczy, ASA 12 |
| wariant AMS | tylko sposób suszenia |
