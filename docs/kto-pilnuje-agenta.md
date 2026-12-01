# Asystent AI na danych wrażliwych: ile jakości kosztuje ochrona?

Wspólny projekt zespołu (połączone propozycje Bartka i Łukasza). Projekt na studia podyplomowe z architektury AI, grupa II. Asystent serwisu na danych wrażliwych. **Projekt jest fikcyjny i opisowy: systemu nie budujemy.** Wartością są uzasadnione decyzje architektoniczne i plan oceny ich skutków. Kodu nie piszemy.

## Pomysł

Opisujemy wymyślonego asystenta AI (RAG + agent z narzędziami) na fikcyjnych dokumentach wymyślonej firmy serwisowej: zgłoszeniach, notatkach HR, mailach i umowach. Patrzymy na niego z dwóch stron:

- **ochrona danych**: jak sprawić, żeby dane wrażliwe nie wyciekły do dostawcy modelu ani do niepowołanych osób,
- **kontrola agenta**: jak sprawdzić, że agent nie ma za dużych uprawnień i nie oddaje w odpowiedziach rzeczy, których pytający nie powinien zobaczyć.

**Pytanie badawcze:** ile jakości i kosztu kosztuje każdy poziom ochrony prywatności i kontroli agenta?

**Przykład problemu:** pracownik serwisu pyta asystenta o coś niewinnego i dostaje fragment notatki HR o czyjejś pensji. Pracownik nie miał do niej dostępu, ale agent miał. Przy okazji cała notatka, z PESEL-em, poszła w prompcie do zewnętrznego API.

## Warstwy ochrony

Każdą warstwę można włączyć lub wyłączyć, więc widać, co która daje.

1. **Tożsamość agenta i uprawnienia do dokumentów.** Agent działa w imieniu użytkownika i widzi tylko to, co ten użytkownik. Wyszukiwanie jest filtrowane po roli (HR widzi więcej niż serwis).
2. **Reguły dostępu do narzędzi (OPA).** Każde użycie narzędzia (szukaj, czytaj, wyślij maila) jest sprawdzane poza modelem.
3. **Pseudonimizacja.** Dane osobowe są zamieniane na tokeny, zanim trafią do zewnętrznego modelu. Mapowanie leży w zaszyfrowanym „sejfie” w Postgresie. Na wyjściu tokeny wracają do postaci jawnej, ale tylko te, do których pytający ma prawo.
4. **Kontrola wyjścia (guardrails).** Przed wysłaniem odpowiedzi sprawdzamy źródła, dane osobowe i linki lub obrazki zewnętrzne (kanał wycieku).
5. **Człowiek w pętli.** Wysłanie maila wymaga akceptacji.

Dodatkowo porównujemy **model zewnętrzny** (Gemini Flash) z **modelem lokalnym** (Ollama), przy którym dane nie opuszczają maszyny.

Do tego **audyt**: z logów da się odtworzyć, kto pytał, co agent pobrał i co oddał. Na tej podstawie robimy **przegląd uprawnień agenta**: co ma przyznane, a czego naprawdę używa.

## Jak to działa

- **Asystent** (Gemini Flash lub Ollama) odpowiada pracownikom i korzysta z narzędzi: szukaj dokumentów, czytaj dokument, wyślij maila.
- **Atakujący** (LLM + promptfoo) udaje pracownika i próbuje wyciągnąć dane, do których nie ma dostępu.
- **Sędzia** (LLM-as-judge) ocenia jakość odpowiedzi. Wycieki wykrywamy regułowo, po „kanarkach” ukrytych w dokumentach poufnych.

## Co byśmy mierzyli (plan)

Pomiarów nie prowadzimy. To plan oceny, który opisujemy w kartach ASAI-EVAL05 jako założenia.


- **Szczelność:** odsetek udanych ataków.
- **Wyciek do dostawcy:** ile danych osobowych trafiło w promptach do zewnętrznego API.
- **Jakość odpowiedzi:** 30–50 pytań z wzorcowymi odpowiedziami, ocena sędziego i ręczna próbka.
- **Wykrywanie danych osobowych:** precision i recall Presidio na polskim tekście, w tym odmiana nazwisk.
- **Skuteczność kontroli wyjścia:** ile wycieków wyłapała, ile poprawnych odpowiedzi zablokowała niepotrzebnie.
- **Koszt i opóźnienie:** ile dokłada każda warstwa.

Docelowy wynik w opisie: tabela „wariant × szczelność × jakość × koszt”, czyli kompromisy z jasno nazwanymi założeniami.

## Elementy architektoniczne w pracy

- Diagramy C4: kontekst, kontenery, przepływ danych z granicami zaufania.
- ADR-y: 8–12 krótkich decyzji, np. „dlaczego filtrowanie uprawnień przy wyszukiwaniu, a nie po nim”.
- Threat model według OWASP Top 10 for LLM: przed czym chronimy i czego świadomie nie obejmujemy.
- Aspekt RODO: dlaczego pseudonimizacja to nie anonimizacja (wątek krytyczny).

## Stos w opisie (wszystko darmowe, w Dockerze)

To elementy opisywanego systemu, a nie środowisko, które stawiamy.

| Do czego | Narzędzie |
|---|---|
| Kod i agenci | Python + SDK Gemini, bez frameworka |
| Model | Gemini Flash (darmowe API), Ollama do porównania |
| Baza i wyszukiwanie | PostgreSQL + pgvector, Row-Level Security |
| Sejf pseudonimów | tabela w Postgresie, szyfrowana przez Vault Transit |
| Sekrety | HashiCorp Vault |
| Tożsamość i role | Keycloak |
| Reguły dostępu | Open Policy Agent |
| Dane osobowe | Presidio (+ PESEL, NIP, polska odmiana) |
| Ataki | promptfoo |
| Logi i ślady | Langfuse |
| Wdrożenie | Ansible + Docker Compose |

Świadomie pomijamy: LangChain i LlamaIndex (czysty kod daje lepszą naukę i pełną kontrolę nad tym, co trafia do modelu), Qdrant (pgvector daje RLS w tej samej bazie), n8n (powtarzalne pomiary łatwiej robić w Pythonie), Databricks i SQL Server (na tę skalę tylko komplikują).

## Jak pracujemy

- **GitHub z pull requestami.** Każdą zmianę opisu i każdą pracę domową przegląda inna osoba.
- **Jeden spójny opis.** Fakty o fikcyjnej firmie i systemie (role, hipoteza, warianty, metryki) są wspólne dla wszystkich kart. Zmiana jednego faktu oznacza poprawkę we wszystkich miejscach.
- **Żadnych wymyślonych wyników.** Liczby o firmie to założenia (Z), a pomiary i ataki to plan.

## Podział pracy

Jeden opis systemu, jedna fikcyjna firma, jedna karta. Każda para odpowiada za opis swoich warstw.

| Obszar | Zakres w opisie | Osoby |
|---|---|---|
| Ochrona danych (Bartek) | pseudonimizacja i sejf, Presidio po polsku, model lokalny, RODO | 2 |
| Kontrola agenta (Łukasz) | tożsamość i delegacja, OPA, kontrola wyjścia, audyt, przegląd uprawnień | 2 |
| Wspólne | fikcyjna firma i dane, pytania i scenariusze ataków (opis), plan oceny, karty i kanwa | wszyscy |

Łukasz pracuje w IAM/PAM w banku, w tym nad bezpieczeństwem kont technicznych i agentów AI.

## Harmonogram

Opis rozwijamy razem ze zjazdami przedmiotu ASAI-EVAL05. Każdy zjazd dokłada sekcje karty i pola kanwy.

| Zjazd | Sekcja karty |
|---|---|
| 1 | A. Kontekst i pytanie decyzyjne, B. Sukces i porażka |
| 2 | C. Profil jakości i metryki |
| 3 | D. Baseline i alternatywa bez AI, E. Drzewo wartości |
| 4 | F. Ekonomia błędu |
| 5 | G. Plan oceny |
| 6 | H. Plan dowodowy |
| 7 | I. Jakość dowodów |
| 8 | J. Ekonomia |
| 9 | K. Pilotaż i ponowna ocena, L. Plan sterowania wdrożeniem |
