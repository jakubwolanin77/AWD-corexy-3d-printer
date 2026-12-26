# Oś Z i zacisk paska – co wydrukować, dokupić i czym skręcić

Ramiona drukuj z `os_Z_400`, resztę z `os_Z`.

ASA, 0,2 mm, 6 obrysów. Ramiona: wypełnienie 100%, mocowania silników min. 60%. Zacisk paska: dysza 0,4, warstwa 0,1–0,15 mm, wypełnienie 100%.

## Do kupienia
| Co | Szt. | Uwaga |
|---|---|---|
| Śruba Tr8x8, 400 mm | 3 | skok 8 mm, 4-zwojna |
| Łożysko 608 (8×22×7) | 3 | górny koniec śrub Tr8, w gnieździe z luzem 0,3 mm |
| Kula stalowa Ø10 | 3 | wklejana w `Z_kula_*` |
| Kołek stalowy Ø5×20 | 6 | rowki V w ramionach, wklejane |
| Magnes Ø10×5, odporny na min. 100 °C (np. N35SH) | 3 | zwykły N35 traci siłę powyżej ok. 80 °C |
| M3x8 z łbem kulistym (ISO 7380) | 8 | docisk paska; zwykły imbus będzie wystawał w stronę dmuchaw |
| Sprężyny pod stół M3 | 4 | mogą zostać obecne |

## Śruby osi Z
| Śruba | Szt. | Gdzie |
|---|---|---|
| M3x10 + 2 podkładki | 12 | wózki Z, gwint ma tylko 4 mm |
| M3x10 + podkładka | 12 | silniki Z |
| M5x14 + 2 podkładki + nakrętka T | 18 | mocowania silników 16, tylne łożysko 2 |
| M5x14 + podkładka + nakrętka T | 4 | przednie łożyska |
| M5x12 + podkładka + nakrętka T | 14 | kule 6, narożniki stołu 8 |
| M5x30 + nakrętka, podkładka z przodu 1, z tyłu 2 | 6 | klocki nakrętek Tr8 |

## Montaż osi Z
1. Skręć ramę stołu narożnikami `Z_naroznik_stolu` na płaskim blacie. Pośredni płaskownik 20×5 nie jest już potrzebny.
2. Wklej kołki, magnesy i kule. Kule muszą opierać się na obu kołkach, a nie na magnesie.
3. **Szyny Z, zanim założysz mocowania silników.** Mają stać 14 mm wyżej niż dotąd. Użyj klocka `wzorzec_szyn_Z_400` (63 × 39,5 mm, sprawdź oba wymiary suwmiarką):
   - przód, lewa i prawa: połóż klocek na dolnym profilu, wysokością **39,5 mm**, i oprzyj na nim koniec szyny;
   - tył: postaw klocek na blacie, wysokością **63 mm**, przy tylnym słupku. Rama musi stać na płaskim blacie, bez nóżek.
   - Bez klocka: dolny koniec szyny 59,5 mm (przód) i 63 mm (tył) od dołu ramy, górny 459,5 i 463 mm.
   - Dokręć szynę, wyjmij klocek i dopiero potem wsuń mocowanie silnika. Od środka ramy wchodzi swobodnie.
4. Silniki Z i górne łożyska przykręć lekko. Zjedź ramieniem na sam dół i dokręć silnik, potem wjedź na samą górę i dokręć łożysko. Śruba nie może się wyginać.
   - Koniec śruby Tr8 ma stać na wale silnika, wewnątrz sprzęgła. Dopiero wtedy dokręć wkręty sprzęgła. Samo sprzęgło nie może nieść stołu.
   - Górne łożyska przesuwają się w rowku słupka. Wypadają 50 mm wyżej niż przy śrubach 350. Ustaw je tak, żeby koniec śruby wystawał ok. 1 mm nad łożysko.
5. Przejedź każdym wózkiem ręką obok górnego łożyska. Ma zostać ok. 2 mm odstępu.
6. Połóż ramę stołu na trzech kulach. Stół daje się unieść ręką. To celowe: rozszerza się od ciepła bez naprężeń.

## Zacisk paska
Pasek wchodzi zębami do przodu, w rowki docisku. Za paskiem, w zagłębieniu płyty, leży `podkladka_paska`. Dokręcaj śruby po równo. Wydrukuj najpierw jeden docisk i sprawdź na kawałku paska, czy zęby wchodzą w rowki.
