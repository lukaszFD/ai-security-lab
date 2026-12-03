---
name: adr
description: Write or update an Architecture Decision Record in docs/adr for our fictional (not built) system. Use when the team makes or changes a design decision in the project description, or asks for an ADR.
---

# ADR: decyzja w opisie fikcyjnego systemu

System jest fikcyjny i go nie budujemy. ADR opisuje decyzję projektową i jej uzasadnienie, a nie zmianę w kodzie. Skutki to przewidywania albo plan pomiaru, nigdy wyniki.

## Kiedy
- Zespół ustalił coś, co zmienia opis architektury (miejsce kontroli, wybór narzędzia, model danych, model zewnętrzny czy lokalny).
- Ktoś prosi o ADR albo pyta „dlaczego w projekcie jest X”.

## Kroki
1. Przeczytaj `docs/architektura.md` (sekcja 10 zawiera listę planowanych ADR-ów) i istniejące pliki w `docs/adr/`.
2. Nadaj kolejny numer: `docs/adr/NNNN-krotki-tytul.md` (np. `0003-filtrowanie-przed-wyszukiwaniem.md`).
3. Wypełnij szablon poniżej. Maksymalnie około jednej strony.
4. Jeśli decyzja zastępuje wcześniejszą, zmień w starej status na `Zastąpiona przez NNNN`.
5. Jeśli decyzja zmienia opis systemu, zaktualizuj też `docs/architektura.md`. Jeśli dotyka kart ASAI-EVAL05, sprawdź spójność z kanonem w skillu `asai-homework`.

## Szablon

```markdown
# NNNN. Tytuł decyzji

- Status: Proponowana | Przyjęta | Zastąpiona przez NNNN
- Data: RRRR-MM-DD
- Autorzy: ...

## Kontekst
Jaki problem rozwiązujemy i jakie mamy ograniczenia (2–5 zdań).

## Rozważane opcje
1. Opcja A: plusy / minusy
2. Opcja B: plusy / minusy

## Decyzja
Co wybieramy, jednym zdaniem.

## Konsekwencje
- Pozytywne: ...
- Negatywne / koszty: ...
- Jak sprawdzilibyśmy skutek: metryka i metoda (np. M2 lub M4 z karty, sekcja C). Bez wymyślonych wyników.
```

## Zasady
- Pisz po polsku, prosto. Bez marketingu.
- Każda decyzja musi mieć co najmniej jedną konsekwencję negatywną. Decyzja bez kosztów to sygnał, że analiza była płytka.
- Przewidywane skutki oznaczaj jako założenia [Z]. Nie podawaj liczb jako zmierzonych.
