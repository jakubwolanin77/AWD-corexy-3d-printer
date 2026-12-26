# Etap 9: co wziąć ze starych Anetów

Model nie jest podany, więc przyjąłem **Anet A8**. Ilości są na jedną drukarkę, z instrukcji Aneta. Zmierz każdą część przed użyciem.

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
| Pręty M8, 2 × 400 i 1 × 150 mm | usztywnienie ramy, patrz niżej |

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
**Pręty M8 zamiast płaskowników 20×3**

| | Przekrój | Kołysanie w Y |
|---|---|---|
| bez usztywnień | – | ok. 20 Hz |
| płaskowniki 20×3, na krzyż | 60 mm² | ok. 50 Hz |
| pręty M8, na krzyż | 36,6 mm² | ok. 41 Hz [S] |
| pręt M8, jedna przekątna na bok | 36,6 mm² | ok. 32 Hz [S] |

- Wartości dla prętów przeliczyłem z proporcji przekrojów, bez podatności końców. Realnie będzie mniej.
- Przekątna ma ok. 70 cm, więc trzeba łączyć dwa pręty 400 mm złączką M8. Na krzyż potrzeba 8 prętów, czyli czterech Anetów.
- **Zalecam płaskowniki**: są sztywniejsze i płaskie, więc mniej przeszkodzą pod pleksą. Pręty mają sens, jeśli chcesz nic nie kupować. Plików do druku to nie zmienia.

**Kołki Ø5 z prętów Ø8:** zmieniłyby się wszystkie ramiona i wysokość kul, a hartowany pręt trzeba ciąć szlifierką. Sześć gotowych kołków to drobny wydatek, więc nie zmieniam projektu.

## 5. Lista „dokupić" po odjęciu Anetów
| Część | Szt. |
|---|---|
| Śruba Tr8x8, 400 mm | 3 |
| Łożysko 608 | 3 |
| Kula stalowa Ø10 | 3 |
| Kołek Ø5×20 | 6 |
| Pręt lub wkręt M5x60 i nakrętka samohamowna M5 | po 3 |
| Sprężyna 1,2 × Ø10 × 25 mm | 3, tylko gdy anetowe nie przejdą próby |
| Śruba M3x8 z łbem kulistym | 8 |
| Podkładki regulacyjne M5 | wg listy |
| Śruby i nakrętki T M5, których nie masz | wg `LISTA_CZESCI.md` |
| Tulejka gwintowana M3 | 8 |
| Moduł MOSFET 24 V, min. 25 A, bezpiecznik 15 A z oprawką, bezpiecznik termiczny | po 1, gdy stół bierze ponad 10 A |
| Filament ASA | ok. 2,7 kg pełnych brył |

## 6. Inne modele
- **A6:** śruby T8 mają 318 mm, też za krótkie. Pręty M8 400 mm × 2, 4 sprężyny.
- **ET4:** zasilanie 24 V. **Nie mieszaj** jego wentylatorów i grzałek z 12-woltowymi z A8. Listy śrub nie znalazłem.

## 7. Źródła
- [Instrukcja A8, spis części](https://www.manualslib.com/manual/2017329/Anet-A8.html?page=4), s. 4–8; [spis A8-M](https://www.slideshare.net/slideshow/anet-double-sprinkler-3d-printer-a8m-assembly-parts-listpdf/252987195).
- [Instrukcja A6](https://www.china-gadgets.de/app/uploads/2017/01/A6-3D-Printer-Installation-Instructions-160905.pdf).
- [Silniki A8](https://3dprint.wiki/reprap/anet/a8/steppermotor), [złącze stołu A8](https://docs.google.com/document/d/1GNx7vzAQuIfnGkZdTy9WRvw004xELA6w1UbIImMt-kA/mobilebasic).
- [Pole przekroju M8: 36,6 mm²](https://www.engineeringtoolbox.com/metric-bolts-minimum-ultimate-tensile-proof-loads-d_2026.html).
- Nie znalazłem: wymiarów sprężyn, rozstawu otworów krańcówek i typu łożyska na pasku Y.
