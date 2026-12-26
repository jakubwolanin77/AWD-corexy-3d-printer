# Etap 9: co wziąć ze starych Anetów

Są dwie rozebrane drukarki i mało z nich zostało. Modelu nie znam, więc przyjąłem **Anet A8**. Ilości to stan fabryczny jednej drukarki, czyli **podpowiedź, co może się znaleźć**. Nic koniecznego od nich nie zależy, wszystko da się kupić.

## 1. Brać
| Z Aneta A8 | Ile jest | Do czego u nas | Warunek |
|---|---|---|---|
| M3x12 | 15 | krańcówki, osłony, 15 z 16 sztuk z listy | prosty gwint |
| M3x18 | 50 | wentylatory 4010 zamiast M3x16, 12–16 szt. | – |
| Nakrętki M3 | 64 | wentylatory, przepusty | – |
| **M4x8** | 28 | **zasilacze, 8 szt.** | z podkładką, najwyżej 3 mm w głąb |
| Oplot spiralny | 4,5 m | wiązki głowicy i stołu | niepopękany |
| Opaski | 10 | wiązki | – |
| Sprężyny stołu | 4 | brakująca czwarta pod płytę grzewczą | ta sama wysokość co Twoje |
| Sprężyny stołu | 4 | **docisk stołu zamiast kupnych** | otwór min. 5,2 mm, średnica do 14 mm, a ściśnięta do 17 mm pokazuje na wadze 4 kg i nie jest zblokowana |
| Mikroprzełączniki | 3 | zapas krańcówek | rozstaw otworów ok. 9,5 mm |
| Sprzęgła 5/8 | 2 | zapas | niepęknięte |

## 2. Tylko w razie potrzeby
| Część | Kiedy |
|---|---|
| Silniki NEMA17, 40 mm, ok. 0,4 Nm | zapas do osi Z. Najpierw odczytaj prąd: spotyka się wersje 0,9 A i 1,68 A. Nie do XY |
| Wentylatory 4010 i dmuchawa 5015, 12 V | Twoje obecne już pasują. Anetowe tylko na wyjściu ze zworką ustawioną na **12 V** (Octopus ma wybór 5/12/24 V) |
| Pręty M8 i nakrętki M8 | **nóżki, etap 11**: 4 odcinki po 50 mm i 16 nakrętek |

## 3. Nie brać
| Część | Powód |
|---|---|
| Śruby T8 | **345 mm**, a potrzebne 400 mm |
| Łożyska pod śruby | w spisach Aneta nie ma 608; trzeba kupić 3 |
| LM8UU, pręty gładkie Ø8 | nie ma dla nich miejsca; LM8UU nie może chodzić po gwincie |
| Pasek GT2 6 mm i koła | u nas 9 mm |
| Zasilacz 12 V, stół 220×220 12 V, płyta główna | inne napięcie, a złącze stołu starej płyty A8 potrafiło się przegrzać |
| Hotend, grzałka 12 V | na 24 V dałaby czterokrotną moc |
| Śruby M5 | Anet ich nie ma |

## 4. Warianty, które policzyłem
**Pręty M8 zamiast płaskowników 20×3:** na krzyż dają tyle samo, 35 Hz zamiast 12 Hz na nóżkach (`ETAP_10_dostepnosc_i_scinki.md`). Trzeba jednak 8 prętów i złączek, a płaskowniki kosztują ok. 28 zł i są płaskie, więc łatwiej założyć pleksę. **Zalecam płaskowniki.**

**Kołki Ø5 z prętów Ø8:** zmieniłyby się wszystkie ramiona i wysokość kul, a hartowany pręt trzeba ciąć szlifierką. Sześć gotowych kołków to drobny wydatek, więc nie zmieniam projektu.

## 5. Lista „dokupić" po odjęciu Anetów
| Część | Szt. |
|---|---|
| Śruba Tr8x8, 400 mm | 3 |
| Łożysko 608 | 3 |
| Kula stalowa Ø10 | 3 |
| Kołek Ø5×20 | 6 |
| Pręt gwintowany (3 × 65 mm) i nakrętka samohamowna | po 3 |
| Sprężyna Ø10×25 mm | 3, tylko gdy anetowe nie przejdą próby |
| Śruba M3x8 z łbem kulistym | 8 |
| Śruby i nakrętki T M5, których nie masz | wg `LISTA_CZESCI.md` |
| Tulejka gwintowana M3 | 8 |
| Moduł MOSFET 24 V, min. 25 A, bezpiecznik 15 A z oprawką, bezpiecznik termiczny | po 1, gdy stół bierze ponad 10 A |
| Filament ASA | ok. 3,3 kg pełnych brył |

## 6. Inne modele
- **A6:** śruby T8 mają 318 mm, też za krótkie. Pręty M8 400 mm × 2, 4 sprężyny.
- **ET4:** zasilanie 24 V. **Nie mieszaj** jego wentylatorów i grzałek z 12-woltowymi z A8. Listy śrub nie znalazłem.

## 7. Źródła
- [Instrukcja A8, spis części](https://www.manualslib.com/manual/2017329/Anet-A8.html?page=4), s. 4–8; [spis A8-M](https://www.slideshare.net/slideshow/anet-double-sprinkler-3d-printer-a8m-assembly-parts-listpdf/252987195).
- [Instrukcja A6](https://www.china-gadgets.de/app/uploads/2017/01/A6-3D-Printer-Installation-Instructions-160905.pdf).
- [Silniki A8](https://3dprint.wiki/reprap/anet/a8/steppermotor), [złącze stołu A8](https://docs.google.com/document/d/1GNx7vzAQuIfnGkZdTy9WRvw004xELA6w1UbIImMt-kA/mobilebasic).
- [Pole przekroju M8: 36,6 mm²](https://www.engineeringtoolbox.com/metric-bolts-minimum-ultimate-tensile-proof-loads-d_2026.html).
- Nie znalazłem: wymiarów sprężyn, rozstawu otworów krańcówek i typu łożyska na pasku Y.
