# ai-security-lab: instrukcje dla Claude Code

Projekt zespołowy na studia podyplomowe „Architektura AI w organizacji” (połączone pomysły Bartka i Łukasza). Grupa: **II. Asystent serwisu na danych wrażliwych**.

**Projekt jest fikcyjny i opisowy.** Systemu nie budujemy. Opisujemy wymyślonego asystenta AI (RAG + agent z narzędziami) w wymyślonej firmie serwisowej, z warstwami ochrony prywatności i kontroli agenta (tożsamość agenta, RLS, OPA, pseudonimizacja, model lokalny, kontroler wyjścia, audyt). Opis służy do kart i kanwy z przedmiotu ASAI-EVAL05 i do pokazania decyzji architektonicznych.

## Najważniejsze dokumenty
- `docs/architektura.md`: architektura fikcyjnego systemu. Czytaj przed każdą większą zmianą opisu.
- `docs/kto-pilnuje-agenta.md`: krótki opis wspólnego pomysłu dla zespołu.
- `docs/adr/`: decyzje architektoniczne (opisowe).
- `subject/ASAI-EVAL05/`: materiały z zajęć i nasze prace domowe (karta, kanwa).

## Zasady bezwzględne
- **Nigdy nie rób `git push`.** Pushuje tylko człowiek. Commity lokalne tylko na prośbę.
- **Nie przebudowuj dokumentów bez wyraźnej zgody.** Najpierw opisz zauważony problem jako obserwację, potem czekaj na decyzję.
- **Nie proponuj implementacji.** Nie piszemy kodu aplikacji, Ansible, Dockera, polityk ani testów. Jedyny kod w repo to pomocnicze skrypty do wypełniania PDF-ów z pracami domowymi.
- **Nie wymyślaj wyników.** Pomiary, testy i ataki opisujemy jako plan. Nigdy nie piszemy, że coś zmierzyliśmy lub uruchomiliśmy. Liczby o fikcyjnej firmie to założenia ze znacznikiem Z.
- **Decyzje dostępowe nigdy w prompcie modelu**, tylko w OPA, RLS i kontrolerze wyjścia. To zasada projektowa opisywanego systemu.
- Tylko dane fikcyjne. Żadnych prawdziwych danych osobowych ani sekretów w repo.

## Konwencje
- Dokumentacja, ADR-y i prace domowe po polsku, prosto. Bez nadmiaru linków.
- Nazwa grupy w każdym pliku: „II. Asystent serwisu na danych wrażliwych”.
- Znaczniki w kartach: Z (założenie), CD (częściowy dowód), D (dowód). Szczegóły i kanon projektu w skillu `asai-homework`.
- Decyzje architektoniczne zapisujemy skillem `adr`.

## Stos w opisie
Opisywany system korzysta z: Python + SDK Gemini (`google-genai`), Gemini Flash, Ollama (porównanie), PostgreSQL + pgvector + RLS, HashiCorp Vault, Keycloak, Open Policy Agent, Presidio, promptfoo, Langfuse, Mailpit, Docker Compose, Ansible. To elementy opisu, a nie środowisko do postawienia.

## Praca z opisem
Opis rozwijamy razem ze zjazdami ASAI-EVAL05. Zanim dopiszesz nową sekcję, sprawdź, co już jest w `docs/` i w poprzednich pracach domowych. Jeśli coś w opisie przeczy architekturze albo wcześniejszym kartom, zgłoś to, zamiast po cichu zmieniać.
