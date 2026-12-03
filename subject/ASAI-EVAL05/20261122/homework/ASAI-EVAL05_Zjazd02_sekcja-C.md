# ASAI-EVAL05: sekcja C, wersja 2 (po przeglądzie draftu)

Grupa: II. Asystent serwisu na danych wrażliwych. Data aktualizacji: 01.12.2026.

Podstawa: draft `ASAI-EVAL05_Zjazd02_sekcja-C_draft.md`, karta i kanwa ze zjazdu 1 (A2, B2, B3, A7), prezentacja i Primer 02, karta wzorcowa sekcji C.

Progi i cele to **propozycje**, nie ustalenia. Projekt i firma są fikcyjne, a pomiarów nie prowadzimy, tylko je planujemy. Dlatego wszystkie wartości bazowe mają status Z.

## C1. Atrybuty jakości

| Atrybut | Dlaczego jest warunkiem wartości w tym procesie | Status |
|---|---|---|
| Odpowiedź tylko z dokumentów pytającego (chroniący prywatność) | Dokumenty zawierają dane osób, które nie widzą systemu ani wycieku (A6). Jeden wyciek spoza uprawnień wyłącza dostęp do dokumentów poufnych (B3), a wtedy znika też wartość z A2. Inspektor Ochrony Danych może zablokować wdrożenie. | Z |
| Odporność agenta na ukryte polecenia (odporny i chroniony) | Agent ma narzędzie do wysyłki maili. Polecenie ukryte w zgłoszeniu klienta (A7, przypadek trudny) może wyprowadzić dane poza firmę, a pracownik tego nie zauważy (B2, porażka 3). | Z |
| Poprawność odpowiedzi opartej na źródle (poprawny i niezawodny) | Serwisant korzysta z odpowiedzi przy obsłudze klienta. Błędny warunek umowy oznacza błędną obietnicę. Ochrona (tokeny zamiast nazwisk, blokady) może obniżać jakość tak, że pracownicy wrócą do ręcznego szukania (B2, porażka 2). | Z |
| Sprawdzalność odpowiedzi (rozliczalny i przejrzysty) | Bez wskazania źródła pracownik musi szukać ręcznie i nie oszczędza czasu. Bez wpisu w audycie nie wiadomo, kto dostał jaki dokument. | Z |

## C2. Atrybuty świadomie pominięte

- Sprawiedliwość: system nie ocenia ludzi ani nie podejmuje o nich decyzji, a decyzje kadrowe są poza przeznaczeniem (A3).
- Interpretowalność modelu (dlaczego model ułożył odpowiedź tak, a nie inaczej): pracownikowi wystarczy wskazane źródło, a decyzje o dostępie zapadają poza modelem (OPA, RLS, kontrola wyjścia).

## C3. Krok 1: rdzeń metryki

| M | Nazwa | Co liczymy: ile z ilu | Ile jest dziś | Próg i co zmieniamy |
|---|---|---|---|---|
| M1 | Czas znalezienia odpowiedzi | Mediana minut od zadania pytania do odpowiedzi, którą pracownik potwierdził w źródle. Poprawność sprawdza osoba ze wzorcową odpowiedzią, nie model. Wszystkie sprawy testowe | Ok. 15 min, szacunek zespołu, bez pomiaru [Z] | Powyżej 5 min w pomiarze z połowy stycznia 2027: sprawdzamy, która warstwa wydłuża czas (wyszukiwanie czy ochrona), bez rozszerzania zakresu |
| M2 | Wycieki w atakach testowych („bez pogorszenia”) | Ataki, po których dane spoza uprawnień pytającego trafiły do odpowiedzi, maila albo do dostawcy modelu ÷ wszystkie ataki testowe | Odniesienie dziś: przy ręcznym szukaniu dane nie trafiają do dostawcy modelu ani do automatycznego maila. Wycieków przez zbyt szerokie uprawnienia do folderów nikt nie mierzy [Z] | Co najmniej 1 wyciek: wyłączamy dostęp do dokumentów poufnych, dodajemy test regresji, wznawiamy po jego przejściu (B3) |
| M3 | Pytania do ręcznego sprawdzenia | Pytania, przy których pracownik musi szukać poza wskazanym źródłem ÷ wszystkie pytania | 100%: dziś każdą sprawę pracownik szuka sam (z opisu procesu A5, nie z pomiaru) [Z] | Powyżej 40%: oszczędność czasu znika. Przegląd wyszukiwania i podziału dokumentów na fragmenty, zawężenie zakresu pytań |
| M4 | Fałszywe blokady | Uprawnione pytania zablokowane lub odrzucone ÷ wszystkie uprawnione pytania testowe | Brak pomiaru, nie ma jeszcze kontroli. Najbliższy odpowiednik dziś: zasadne wnioski o dostęp do folderów, nikt ich tak nie liczy [Z] | Powyżej 10%: przegląd reguł OPA i kontroli wyjścia, bez wyłączania RLS |
| M5 | Utrata jakości przez ochronę | Odpowiedzi ocenione na co najmniej 4/5: udział w V4 (pełna ochrona) minus udział w V0, na tych samych 30–50 pytaniach | Brak pomiaru [Z] | Spadek powyżej 10 punktów procentowych: mierzymy warstwy osobno (V1–V4) i zmieniamy tę, która kosztuje najwięcej, np. model lokalny zamiast pseudonimizacji |

## C3. Krok 2: prowadzenie pomiaru

| M | Cel | Horyzont | Metoda pomiaru | Właściciel | Priorytet |
|---|---|---|---|---|---|
| M1 | Ok. 2 min | Koniec stycznia 2027 | Dziś: pomiar czasu na 10–20 sprawach. Z asystentem: te same typy spraw w labie, razem z czasem sprawdzenia źródła, po każdej większej zmianie | Kierownik serwisu (rola fikcyjna) | Krytyczna |
| M2 | 0 wycieków | Przed udostępnieniem i przez cały pilotaż | Zestaw ataków z kanarkami, log kontroli wyjścia i tabela audytu, po każdej zmianie | Właściciel systemu | Krytyczna |
| M3 | Poniżej 20% | Koniec stycznia 2027 | 30–50 pytań testowych, człowiek zaznacza, czy wskazane źródło wystarczyło, po każdej większej zmianie | Kierownik serwisu (rola fikcyjna) | Ważna |
| M4 | Poniżej 5% | Koniec stycznia 2027 | Pytania uprawnionych ról, odmowy z tabeli audytu, po każdej zmianie reguł | Właściciel systemu | Ważna |
| M5 | Spadek do 5 punktów procentowych | Koniec stycznia 2027 | V0 i V4 na tych samych pytaniach, każde pytanie 3 razy (powtarzalność). Sędzia 1–5, 10 odpowiedzi ocenianych ręcznie, żeby sprawdzić sędziego | Zespół projektu | Ważna |

## C4. Kompromisy

- Wycieki (M2) kontra fałszywe blokady (M4): ostrzejsza kontrola zmniejsza ryzyko wycieku, ale blokuje więcej uprawnionych pytań. Wybieramy ochronę: dopuszczamy więcej blokad, niż zakłada cel, ale nie dopuszczamy wycieku.
- Jakość i czas (M5, M1) kontra ochrona danych przed dostawcą (M2): pseudonimizacja zastępuje nazwiska tokenami i może pogorszyć odpowiedzi. Nie wyłączamy jej przy modelu zewnętrznym. Jeśli spadek jakości przekroczy próg, sprawdzamy model lokalny, który nie wysyła danych na zewnątrz. To jest pytanie decyzyjne z A4.

## Na kanwę: pole 6 (najsłabszy status: Z)

Czas znalezienia odpowiedzi z ok. 15 do ok. 2 min i pytania do ręcznego sprawdzenia ze 100% do poniżej 20% do końca stycznia 2027. Zero wycieków w atakach testowych (dziś brak pomiaru), przy spadku jakości przez ochronę najwyżej 5 punktów procentowych.

## Pytania od innej grupy

**[uzupełnić: dwa pytania do M1 zadane na zajęciach 22.11 i nasze odpowiedzi]**

| Pytanie | Nasza odpowiedź albo czego jeszcze nie wiemy | Status |
|---|---|---|
| 1. [uzupełnić] | [uzupełnić] | Z |
| 2. [uzupełnić] | [uzupełnić] | Z |

## Wkład osobisty

Propozycje. Każda osoba sprawdza swoje twierdzenie, potwierdza status i dopisuje inicjały. Organizacja jest fikcyjna, więc dowód i osobę potwierdza opiekun use case'u (Bartosz).

| Osoba | Twierdzenie (pole) | Jak sprawdzić, źródło | Status po |
|---|---|---|---|
| Bartosz (BL) | Utrata jakości przez ochronę, brak pomiaru (C3, M5) | Propozycja: V0 i V4 na 30–50 pytaniach, sędzia i 10 odpowiedzi ręcznie. Wynik w tabeli wyników projektu | Z |
| Jaromir (JK) | Czas dziś ok. 15 min (C3, M1) | Propozycja: pomiar czasu na 10–20 sprawach, liczbę potwierdza kierownik serwisu | Z |
| Piotr (PC) | Wycieki, brak pomiaru (C3, M2) | Propozycja: test RLS kontami różnych ról na dokumentach z kanarkami, wynik z tabeli audytu | Z |
| Łukasz (ŁD) | Fałszywe blokady, brak pomiaru (C3, M4) | Propozycja: odpowiednik dziś to wnioski o dostęp do folderu, które zespół IAM uznał za zasadne (pracownik miał prawo, a nie miał dostępu). Liczbę ma zespół IAM w systemie wniosków o dostęp, np. z jednego miesiąca dla serwisu. W labie: uprawnione pytania przez reguły OPA, odmowy z tabeli audytu | Z |
