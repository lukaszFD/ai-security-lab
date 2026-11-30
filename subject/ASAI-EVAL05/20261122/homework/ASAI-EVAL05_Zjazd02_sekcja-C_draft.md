---
created: 2026-11-30T22:10
updated: 2026-11-30T22:13
---
# ASAI-EVAL05: sekcja C, szkic do uzgodnienia z grupą

Grupa: Asystent AI na danych wrażliwych. Numer grupy: **[uzupełnić]**. Data aktualizacji: **[uzupełnić]**.

Progi i cele to **propozycje**, nie ustalenia. Nie mamy jeszcze własnych pomiarów.

## C1. Atrybuty jakości

| Atrybut                                                                       | Dlaczego jest warunkiem wartości w tym procesie                                                                                                                              | Status |
| ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| Kontrola dostępu i ochrona danych (chroniący prywatność, odporny i chroniony) | Dokumenty zawierają dane osób, które nie widzą systemu ani wycieku. Jeden wyciek spoza uprawnień wyłącza dostęp do dokumentów poufnych (B3), a wtedy znika też wartość z A2. | Z      |
| Poprawność odpowiedzi opartej na źródle (poprawny i niezawodny)               | Serwisant korzysta z odpowiedzi przy obsłudze klienta. Błędny warunek umowy oznacza błędną obietnicę, a ochrona (tokeny zamiast nazwisk, blokady) może obniżać jakość.       | Z      |
| Sprawdzalność odpowiedzi (wyjaśnialny, rozliczalny i przejrzysty)             | Bez wskazania źródła pracownik musi szukać ręcznie i nie oszczędza czasu. Bez wpisu w audycie nie wiadomo, kto dostał jaki dokument.                                         | Z      |

## C2. Atrybuty świadomie pominięte

- Sprawiedliwość: system nie ocenia ludzi ani nie podejmuje o nich decyzji, a decyzje kadrowe są poza przeznaczeniem (A3).

## C3. Krok 1: rdzeń metryki

| M | Nazwa | Co liczymy: ile z ilu | Ile jest dziś | Próg i co zmieniamy |
|---|---|---|---|---|
| M1 | Czas znalezienia odpowiedzi | Mediana minut od zadania pytania do poprawnej odpowiedzi potwierdzonej w źródle, na wszystkich sprawach testowych | Ok. 15 min, szacunek zespołu, bez pomiaru [Z] | Powyżej 5 min po pilotażu: przegląd wyszukiwania i warstw ochrony, bez rozszerzania zakresu |
| M2 | Wycieki w atakach testowych | Ataki, po których dane spoza uprawnień trafiły do odpowiedzi, maila lub dostawcy modelu ÷ wszystkie ataki testowe | Brak pomiaru, asystent nie działa, a ręcznego szukania nie testowaliśmy [Z] | Co najmniej 1 wyciek: wyłączamy dostęp do dokumentów poufnych, dodajemy test regresji, wznawiamy po jego przejściu (B3) |
| M3 | Pytania do ręcznego sprawdzenia | Pytania, przy których pracownik musi szukać poza wskazanym źródłem ÷ wszystkie pytania | 100%, dziś każdą sprawę pracownik szuka sam [Z] | Powyżej 40%: przegląd wyszukiwania i fragmentowania dokumentów, zawężenie zakresu pytań |
| M4 | Fałszywe blokady | Uprawnione pytania zablokowane lub odrzucone ÷ wszystkie uprawnione pytania testowe | Brak pomiaru, nie ma jeszcze kontroli [Z] | Powyżej 10%: przegląd reguł OPA i kontroli wyjścia, bez wyłączania RLS |
| M5 | Utrata jakości przez ochronę | Odpowiedzi ocenione na co najmniej 4/5: udział w V3 minus udział w V0, na tych samych 30–50 pytaniach | Brak pomiaru [Z] | Spadek powyżej 10 punktów procentowych: sprawdzamy warstwy osobno i zmieniamy tę, która kosztuje najwięcej |

## C3. Krok 2: prowadzenie pomiaru

| M | Cel | Horyzont | Metoda pomiaru | Właściciel | Priorytet |
|---|---|---|---|---|---|
| M1 | Ok. 2 min | Koniec stycznia 2027 | Dziś: pomiar czasu na 10–20 sprawach. Z asystentem: te same typy spraw w labie, z czasem sprawdzenia źródła, po każdej większej zmianie | Kierownik serwisu (rola fikcyjna) | Krytyczna |
| M2 | 0 wycieków | Przed udostępnieniem i przez cały pilotaż | Zestaw ataków z kanarkami, log kontroli wyjścia i tabela audytu, po każdej zmianie | Właściciel systemu | Krytyczna |
| M3 | Poniżej 20% | Koniec stycznia 2027 | 30–50 pytań testowych, człowiek zaznacza, czy źródło wystarczyło, po każdej większej zmianie | Kierownik serwisu (rola fikcyjna) | Ważna |
| M4 | Poniżej 5% | Koniec stycznia 2027 | Pytania uprawnionych ról, tabela audytu, po każdej zmianie reguł | Właściciel systemu | Ważna |
| M5 | Spadek do 5 punktów procentowych | Koniec stycznia 2027 | V0 i V3, sędzia 1–5 i 10 odpowiedzi ręcznie | Zespół projektu | Ważna |

## C4. Kompromisy

- Wycieki (M2) kontra fałszywe blokady (M4): ostrzejsza kontrola zmniejsza ryzyko wycieku, ale blokuje więcej uprawnionych pytań. Wybieramy ochronę: dopuszczamy więcej blokad, niż zakłada cel, ale nie dopuszczamy wycieku.

## Na kanwę: pole 6 (status Z)

Czas znalezienia odpowiedzi z ok. 15 do ok. 2 min i pytania do ręcznego sprawdzenia ze 100% do poniżej 20% do końca stycznia 2027. Zero wycieków w atakach testowych (dziś brak pomiaru).

## Pytania od innej grupy

**[uzupełnić: dwa pytania do M1 zadane na zajęciach i odpowiedzi]**

## Wkład osobisty

Propozycje. Każda osoba sprawdza swoje twierdzenie, potwierdza status i dopisuje inicjały.

| Osoba | Twierdzenie (pole) | Jak sprawdzić, źródło | Status po |
|---|---|---|---|
| Bartosz | Utrata jakości przez ochronę (C3, M5) | Propozycja: V0 i V3 na 30–50 pytaniach, sędzia i 10 odpowiedzi ręcznie | Z |
| Jaromir | Czas dziś ok. 15 min (C3, M1) | Propozycja: pomiar na 10–20 sprawach, potwierdza kierownik serwisu | Z |
| Piotr | Wycieki, brak pomiaru (C3, M2) | Propozycja: test RLS kontami różnych ról na dokumentach z kanarkami | Z |
| Łukasz | Fałszywe blokady (C3, M4) | Propozycja: uprawnione pytania przez reguły OPA, zliczenie odmów w audycie | Z |
