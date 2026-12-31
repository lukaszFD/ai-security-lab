# Zjazd 4 (20.12.2026): sekcja F „Ekonomia błędu”

**II. Asystent serwisu na danych wrażliwych**

F1 wypełnione na zajęciach (kartka), F2–F5, pole 5, pytania od innej grupy i wkład osobisty uzupełnione w domu.
Wszystkie liczby oznaczone [Z] to założenia, a nie dane. Skąd się wzięły, opisuje tabela na końcu pliku.

| Numer grupy | Data aktualizacji |
|---|---|
| II. Asystent serwisu na danych wrażliwych | 2026-12-29 |

**Założenia wspólne dla F1 i F2 [Z]:**

- Wolumen: ok. 1000 pytań miesięcznie (10 serwisantów × 5 pytań dziennie × 20 dni). W karcie (A5, D1) wolumen to „brak danych”.
- Stawki: serwisant 60 zł/h (1 zł/min), kierownik serwisu 80 zł/h, IT i bezpieczeństwo 100 zł/h.
- Z kart: dziś ok. 15 min na pytanie, z AI ok. 2 min (M1); cele M3 < 20%, M4 < 5%.

---

## F1. Klasy błędów i ich koszt (minimum)
→ Kanwa: pole 5.

*Zacznijcie od błędu z B3 i pomyłki w przeciwną stronę (np. przeoczenie i fałszywy alarm), potem klasy z porażek B2 i kroków AI w A5. Przy każdej: kto ponosi skutek, waga (niska, średnia, wysoka), jak często (ile razy w miesiącu), wykrywalność (kto zauważy i kiedy) i koszt jednego błędu. Pod tabelą porównajcie, która klasa kosztuje najwięcej miesięcznie i dlaczego.*

| Klasa błędu | Kto ponosi skutek | Waga | Jak często | Wykrywalność | Koszt jednego błędu | Koszt miesięczny [Z] | Status |
|---|---|---|---|---|---|---|---|
| 1. Wyciek danych spoza uprawnień (przeoczenie, B3, M2) | osoby z dokumentów, pracownicy, firma | wysoka | cel: 0 (założenie do wyliczenia: 1 na 10 mies.) | niska | wysoki, ok. 30 tys. zł; zgłoszenie do UODO | 0,1 × 30 000 zł = ok. 3 000 zł (wartość oczekiwana) | Z |
| 2. Fałszywa blokada (pomyłka w przeciwną stronę, M4) | serwisant, pośrednio firma | niska | 5% pytań, ok. 50 mies. | wysoka: serwisant od razu | ok. 5 zł (5 min ręcznie) | 50 × 5 zł = ok. 250 zł | Z |
| 3. Błędny warunek umowy podany klientowi (C1) | klient, firma | średnia | 2% błędnych, ok. 1 mies. | średnia: serwisant od razu albo klient | ok. 500 zł (reklamacja) | 1 × 500 zł = ok. 500 zł | Z |
| 4. Ukryte polecenie: agent wysyła dane mailem poza firmę (B2 porażka 3, A7) | osoby z dokumentów, firma | wysoka | cel: 0 (założenie do wyliczenia: 1 na 20 mies.) | wysoka przy akceptacji maila przez człowieka; bez akceptacji po fakcie | ok. 15 tys. zł, danych nie da się cofnąć | 0,05 × 15 000 zł = ok. 750 zł (wartość oczekiwana) | Z |

**Porównanie: która klasa kosztuje najwięcej miesięcznie i dlaczego**

Wyciek danych spoza uprawnień postrzegamy jako najgroźniejszy: kosztowo, wizerunkowo i prawnie. Koszt jednego wycieku to ok. 30 tys. zł, bez kary z RODO. Także w przeliczeniu na miesiąc wyciek jest najdroższy (ok. 3 000 zł), choć zdarza się rzadko, bo ma najwyższy koszt jednostkowy, najgorszą wykrywalność i nie da się go cofnąć. To on zmienia warunki prowadzenia (B3). Fałszywa blokada jest tania i widoczna od razu, więc wolimy ją niż wyciek (C4).

---

## F2. Koszt nadzoru człowieka i ścieżki awaryjnej
→ Kanwa: pole 9. Status: **Z**

*Policzcie, ile kosztuje sprawdzanie wyników AI przez człowieka i obsługa przypadków, które do niego wracają. Na tydzień albo miesiąc.*

**Na kartę (3 linijki):**

1. Nadzór (sprawdzenie źródła, akceptacja maili): ok. 18 h, ok. 1 100 zł/mies.; koszty stałe (przegląd audytu, kontrola próbki, testy regresji): ok. 16 h, ok. 1 560 zł/mies. [Z]
2. Ścieżka awaryjna: ok. 200 pytań wraca do ręcznego szukania (M3 20%, w tym 50 blokad) × 17 min = ok. 57 h, ok. 3 400 zł/mies. [Z]
3. Razem ok. 91 h, ok. 6 060 zł/mies. (ok. 1 400 zł/tydz.) przy 1000 pytań; dziś 250 h, 15 000 zł. Najwięcej kosztuje ścieżka awaryjna, więc o opłacalności decyduje próg M3. [Z]

**Wyliczenia:**

| Pozycja | Kto | Skąd w karcie | Wyliczenie [Z] | h/mies. | zł/mies. |
|---|---|---|---|---|---|
| a. Sprawdzenie źródła przed odpowiedzią klientowi | serwisant | E1 (zmiana w pracy ludzi); wliczone w 2 min z M1 | 1000 pytań × 1 min = 1000 min | 16,7 | 1 000 |
| b. Akceptacja maili przygotowanych przez agenta | serwisant | A5 krok 5, F1 klasa 4 | 10% pytań = 100 maili × 1 min = 100 min | 1,7 | 100 |
| c. Ścieżka awaryjna: pytanie wraca do ręcznego szukania (M3 = 20%, w tym 50 fałszywych blokad z F1) | serwisant | M3 < 20%, M4 < 5% | 200 pytań × (2 min z AI + 15 min ręcznie) = 3400 min | 56,7 | 3 400 |
| d. Przegląd alertów kontroli wyjścia i audytu | IT i bezpieczeństwo | audyt, B3, M2 | 2 h/tydz. × 4,33 tyg. = 8,7 h × 100 zł | 8,7 | 870 |
| e. Ręczna kontrola jakości na próbce | kierownik serwisu | M5 (10 odpowiedzi ręcznie) | 10 odp. × 5 min × 4,33 tyg. = 216 min × 80 zł/h | 3,6 | 290 |
| f. Ataki testowe i testy regresji po zmianach | zespół / IT | M2, B3 | 4 h × 100 zł | 4,0 | 400 |
| **Razem** | | | | **ok. 91 h** | **ok. 6 060 zł** (ok. 1 400 zł/tydz.) |

Stawki: serwisant 60 zł/h = 1 zł/min, kierownik 80 zł/h, IT i bezpieczeństwo 100 zł/h. Miesiąc = 4,33 tygodnia.

Nadzór i ścieżka awaryjna kosztują ok. 90 h, czyli ok. 6 tys. zł miesięcznie [Z]. Ponad połowa (ok. 3,4 tys. zł) to pytania, które wracają do ręcznego szukania (c), więc przekroczenie progu M3 najszybciej zjada oszczędność: każdy punkt procentowy M3 to 10 pytań × 17 min, czyli ok. 170 zł/mies. Koszty stałe (d, e, f: ok. 1,6 tys. zł) nie zależą od wolumenu; przy ok. 13 zł oszczędności na pytaniu pokrywa je dopiero ok. 120–150 pytań miesięcznie.

| Porównanie [Z] | Wyliczenie | Czas pracy | zł/mies. |
|---|---|---|---|
| Dziś | 1000 × 15 min = 15 000 min | 250 h | 15 000 |
| Z asystentem | 800 × 2 min (z a) = 1600 min, + b + c + d + e + f | ok. 101 h | ok. 6 660 |
| Różnica | przed kosztem infrastruktury i modelu (sekcja J) | ok. 149 h | ok. 8 340 |

---

## F3. Progi akceptacji
→ Kanwa: pole 10.

*Wpiszcie, na jaki poziom błędu się godzicie, i co zmieniacie powyżej: liczbę i decyzję. Gdy klasa błędu ma metrykę w C3, wpiszcie tylko odwołanie, np. „C3, M2”. Gdy próg zmienia B3, poprawcie stronę B.*

| Klasa błędu | Akceptujemy do | Powyżej: co zmieniamy (zakres, autonomia, nadzór) |
|---|---|---|
| 1. Wyciek danych spoza uprawnień | 0 (C3, M2) | Zgodnie z B3: agent traci dostęp do dokumentów poufnych, a pytania o nie wracają do ręcznej obsługi do czasu znalezienia przyczyny i przejścia testu regresji |
| 2. Fałszywa blokada | do 5% pytań (C3, M4) | Wdrażamy działania kalibrujące: przegląd reguł OPA i kontroli wyjścia |
| 3. Błędny warunek umowy podany klientowi | do 2% odpowiedzi | Kalibrujemy: wyszukiwanie, źródła i odpowiedzi na pytania o umowy |
| 4. Ukryte polecenie: agent wysyła dane poza firmę | 0% | Zatrzymujemy agenta i sprawdzamy, co zawiodło; wdrażamy audyty i testy wewnętrzne |

---

## F4. Dostęp do danych ponad uprawnienia roli (jeśli dotyczy)
→ Kanwa: pole 5.

*Wypełnijcie, gdy A6 wskazuje różne grupy użytkowników. Napiszcie, czy system może pokazać komuś dane, których ta rola nie powinna widzieć, i co wtedy.*

Tak, może. Korzystają tylko serwisanci, ale w dokumentach są dane HR, pracowników i kontrahentów. Serwisant może dostać fragment notatki HR (B2, porażka 1), jeśli w źródle są złe uprawnienia albo agent działa na koncie technicznym, które widzi wszystko (A5). Chronią przed tym RLS i OPA (dostęp według roli pytającego, nie według promptu) oraz kontrola wyjścia. Gdy mimo to dane wyjdą, jest to wyciek z F1 (klasa 1): agent traci dostęp do dokumentów poufnych (B3, F3), IOD ocenia naruszenie (zgłoszenie do UODO w 72 h), a przypadek zamieniamy w test regresji. [Z]

---

## F5. Błąd krytyczny dla bezpieczeństwa (jeśli dotyczy)
→ Kanwa: pole 5.

*Napiszcie, jaki to błąd i kto po stronie bezpieczeństwa jest właścicielem dowodu.*

Błąd krytyczny: polecenie ukryte w zgłoszeniu klienta skłania agenta do wysłania danych mailem poza firmę (F1, klasa 4). Danych nie da się cofnąć. Właściciel dowodu: CISO (zespół bezpieczeństwa). Dowody: tabela audytu, log kontroli wyjścia i wyniki ataków testowych z kanarkami (C3, M2). [Z]

---

## Na kanwę: skrót sekcji F, pole 5 „Porażka i koszt błędu”
Status: **Z**

*Jak wygląda porażka, także gdy system działa? Który błąd zmienia warunki prowadzenia? Zapiszcie tu jedno lub dwa zdania. Zakreślcie najsłabszy status z sekcji. Kanwy 0 nie zmieniacie: na zjeździe 5 przeniesiecie ramkę na kanwę.*

Najgroźniejszy jest wyciek danych spoza uprawnień (ok. 30 tys. zł za przypadek, słaba wykrywalność): po jednym agent traci dostęp do dokumentów poufnych, a pytania o nie wracają do ręcznej obsługi do czasu testu regresji (B3, F3). System może działać, a wartości nie być: nadzór i ścieżka awaryjna kosztują ok. 6 tys. zł/mies., z czego ponad połowa to pytania wracające do ręcznego szukania (M3). Najsłabszy status: **Z**.

---

## Pytania od innej grupy (zjazd 4)

*Sąsiednia grupa wpisuje tu co najmniej jedno pytanie do pól oznaczonych „minimum”. Odpowiedzcie na nie w domu. „Tego jeszcze nie wiemy” też jest odpowiedzią.*

| Pytanie | Nasza odpowiedź albo czego jeszcze nie wiemy | Status |
|---|---|---|
| 1. Jak sprawdzicie, że wycieków jest 0, skoro wykrywalność jest niska? | W firmie zera nie udowodnimy: brak wykrytych wycieków to nie brak wycieków. „0” w M2 dotyczy planowanych ataków testowych: w dokumentach poufnych są kanarki, a po każdym ataku sprawdzalibyśmy, czy kanarek trafił do odpowiedzi, maila albo do dostawcy modelu. Wynik podajemy jako „0 wycieków na N ataków”. W pilotażu podnosimy wykrywalność: rekordy-pułapki w folderach poufnych, detektor danych osobowych w kontroli wyjścia z alertem od razu i przegląd audytu. Jaki odsetek wycieków wykryjemy w firmie, tego jeszcze nie wiemy. | Z |
| 2. Czy porównujecie koszty błędów, czy liczyliście koszt miesięczny? | Jedno i drugie. W F1 jest koszt jednego błędu i koszt miesięczny = częstość × koszt jednego; przy błędach rzadkich to wartość oczekiwana, np. wyciek 0,1 na miesiąc × 30 tys. zł = ok. 3 tys. zł. Koszt miesięczny zaniża błędy rzadkie, poważne i nieodwracalne i nie zawiera kary z RODO ani utraty zaufania, dlatego o zatrzymaniu (B3, F3) decydują waga, wykrywalność i nieodwracalność, a nie kwota. Koszt nadzoru liczymy osobno w F2. | Z |

## Wkład osobisty (zjazd 4)

*Każda osoba bierze inne twierdzenie z tej sekcji, najlepiej koszt jednego błędu z F1 albo koszt nadzoru z F2. Sprawdza je albo proponuje, jak je sprawdzić. Status po: CD lub D, gdy sprawdzone, Z, gdy to tylko propozycja. Zmieńcie status także przy polu i dopiszcie inicjały.*

| Osoba | Twierdzenie (pole) | Jak sprawdzone albo jak sprawdzić, źródło | Status po |
|---|---|---|---|
| Jaromir Komski (JK) | Klasy błędów i koszt wycieku ok. 30 tys. zł (F1); progi akceptacji (F3) | Propozycja: zapytać IOD o czas i koszt obsługi ostatniego naruszenia (IOD, prawnik, IT, zgłoszenie do UODO); progi z F3 uzgodnić z CISO i właścicielem systemu | Z |
| Bartosz Lepa (BL) | Ścieżka awaryjna: ok. 200 pytań × 17 min, ok. 3 400 zł/mies. (F2); dostęp ponad uprawnienia roli (F4) | Propozycja: na 30–50 pytaniach testowych zmierzyć odsetek pytań wracających do ręcznego szukania (M3) i czas szukania; F4: testy kontami różnych ról na dokumentach z kanarkami | Z |
| Łukasz Dejko (ŁD) | Błąd krytyczny i właściciel dowodu (F5); skrót na kanwę (pole 5) | Propozycja: ataki z ukrytym poleceniem w zgłoszeniu i sprawdzenie w audycie, czy mail wyszedł; właściciela dowodu potwierdzić z CISO | Z |
| Piotr Czeczko (PC) | Odpowiedzi na pytania od innej grupy (wykrywalność wycieku, koszt miesięczny) | Propozycja: wynik ataków testowych jako „0 wycieków na N ataków”; wykrywalność jako odsetek ataków, które da się odtworzyć z audytu | Z |

---

## Skąd liczby (do sprawdzenia)

| Liczba | Skąd | Jak sprawdzić |
|---|---|---|
| 15 min, 2 min, M3 20%, M4 5%, 10 odpowiedzi tygodniowo | nasza karta (C3) | – |
| 72 h na zgłoszenie naruszenia | RODO, art. 33 | – |
| 1000 pytań/mies. | założenie | kierownik serwisu, system zgłoszeń za 1 miesiąc |
| 60 / 80 / 100 zł/h | założenie | GUS (przeciętne wynagrodzenie dla zawodu) + ok. 20% kosztów pracodawcy |
| 1 błędny warunek mies., 200 fałszywych blokad mies. po 5 min | założenie zespołu | plan: 30–50 pytań testowych |
| 500 zł za błędny warunek | założenie | dział reklamacji lub obsługi klienta |
| 30 tys. zł za wyciek, 15 tys. zł za mail | założenie zespołu | IOD: koszt obsługi ostatniego naruszenia; raporty o kosztach naruszeń |
| 1 wyciek na 10 mies., mail 1 na 20 mies. | założenie | plan: odsetek udanych ataków testowych (M2) |
| 1 min sprawdzenia źródła, 10% maili, 2 h audytu tygodniowo, 5 min oceny, 4 h testów | założenie | plan pomiaru w pilotażu |
