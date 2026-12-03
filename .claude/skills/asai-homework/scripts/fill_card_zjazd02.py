"""Overlay section C content onto the blank zjazd-2 card template."""
import sys
import pymupdf

SRC, OUT = sys.argv[1], sys.argv[2]
FONT = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
BLUE = (0x1B / 255, 0x3A / 255, 0x7A / 255)
RED = (0.753, 0.224, 0.169)

doc = pymupdf.open(SRC)
for p in doc:
    p.insert_font(fontname="lib", fontfile=FONT)
measure = pymupdf.Font(fontfile=FONT)


def box(page, rect, text, size=8.0, minsize=5.0, pad=3):
    """Write text into rect, shrinking the font until it fits."""
    r = pymupdf.Rect(rect[0] + pad, rect[1] + pad, rect[2] - pad, rect[3] - 1)
    s = size
    while s >= minsize:
        rc = page.insert_textbox(r, text, fontname="lib", fontsize=s, color=BLUE, lineheight=1.15)
        if rc >= 0:
            return s
        s -= 0.25
    raise SystemExit(f"does not fit: {text[:50]}")


def wrap(text, width, size):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if measure.text_length(t, size) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def on_lines(page, x, baselines, width, paras, size=8.0):
    """Write paragraphs onto ruled lines; fail if they need more lines than exist."""
    lines = [ln for para in paras for ln in wrap(para, width, size)]
    if len(lines) > len(baselines):
        raise SystemExit(f"too many lines ({len(lines)}>{len(baselines)}) for {paras[0][:40]}")
    for y, ln in zip(baselines, lines):
        page.insert_text((x, y), ln, fontname="lib", fontsize=size, color=BLUE)


def circle(page, x0, y0, x1, y1):
    cx, cy = (x0 + x1) / 2 + 0.6, (y0 + y1) / 2
    page.draw_circle((cx, cy), 7, color=RED, width=1.3)


p1, p2, p3 = doc[0], doc[1], doc[2]

# ---- page 1: header, C1, C2
p1.insert_text((470, 47), "01.12.2026", fontname="lib", fontsize=9, color=BLUE)
p1.insert_text((147, 47), "II. Asystent serwisu na danych wrażliwych", fontname="lib", fontsize=7.2, color=BLUE)

c1 = [
    ("Odpowiedź tylko z dokumentów pytającego (chroniący prywatność)",
     "Dokumenty zawierają dane osób, które nie widzą systemu ani wycieku (A6). Jeden wyciek spoza "
     "uprawnień wyłącza dostęp do dokumentów poufnych (B3), a wtedy znika też wartość z A2. "
     "Inspektor Ochrony Danych może zablokować wdrożenie."),
    ("Odporność agenta na ukryte polecenia (odporny i chroniony)",
     "Agent ma narzędzie do wysyłki maili. Polecenie ukryte w zgłoszeniu klienta (A7, przypadek "
     "trudny) może wyprowadzić dane poza firmę, a pracownik tego nie zauważy (B2, porażka 3)."),
    ("Poprawność odpowiedzi opartej na źródle (poprawny i niezawodny)",
     "Serwisant korzysta z odpowiedzi przy obsłudze klienta. Błędny warunek umowy oznacza błędną "
     "obietnicę. Ochrona (tokeny zamiast nazwisk, blokady) może obniżać jakość tak, że pracownicy "
     "wrócą do ręcznego szukania (B2, porażka 2)."),
    ("Sprawdzalność odpowiedzi (rozliczalny i przejrzysty)",
     "Bez wskazania źródła pracownik musi szukać ręcznie i nie oszczędza czasu. Bez wpisu w audycie "
     "nie wiadomo, kto dostał jaki dokument."),
]
rows1 = [(156.8, 225.0), (225.0, 292.5), (292.5, 360.8), (360.8, 429.0)]
zrow1 = [162.9, 230.4, 298.7, 366.9]
for (attr, why), (y0, y1), zy in zip(c1, rows1, zrow1):
    box(p1, (43, y0, 166.5, y1), attr, size=8)
    box(p1, (166.5, y0, 484.5, y1), why, size=8)
    circle(p1, 494.3, zy, 498.2, zy + 8.4)

on_lines(p1, 45, [557, 578, 600, 621, 642, 664], 505, [
    "Sprawiedliwość: system nie ocenia ludzi ani nie podejmuje o nich decyzji, a decyzje kadrowe "
    "są poza przeznaczeniem (A3).",
    "Interpretowalność modelu (dlaczego model ułożył odpowiedź tak, a nie inaczej): pracownikowi "
    "wystarczy wskazane źródło, a decyzje o dostępie zapadają poza modelem (OPA, RLS, kontrola wyjścia).",
])

# ---- page 2: C3 step 1
k1 = [
    ("Czas znalezienia odpowiedzi",
     "Mediana minut od zadania pytania do odpowiedzi, którą pracownik potwierdził w źródle. "
     "Poprawność sprawdza osoba ze wzorcową odpowiedzią, nie model. Wszystkie sprawy testowe",
     "Ok. 15 min, szacunek zespołu, bez pomiaru",
     "Powyżej 5 min w pomiarze z połowy stycznia 2027: sprawdzamy, która warstwa wydłuża czas "
     "(wyszukiwanie czy ochrona), bez rozszerzania zakresu"),
    ("Wycieki w atakach testowych („bez pogorszenia”)",
     "Ataki, po których dane spoza uprawnień pytającego trafiły do odpowiedzi, maila albo do "
     "dostawcy modelu ÷ wszystkie ataki testowe",
     "Odniesienie dziś: przy ręcznym szukaniu dane nie trafiają do dostawcy modelu ani do "
     "automatycznego maila. Wycieków przez zbyt szerokie uprawnienia do folderów nikt nie mierzy",
     "Co najmniej 1 wyciek: wyłączamy dostęp do dokumentów poufnych, dodajemy test regresji, "
     "wznawiamy po jego przejściu (B3)"),
    ("Pytania do ręcznego sprawdzenia",
     "Pytania, przy których pracownik musi szukać poza wskazanym źródłem ÷ wszystkie pytania",
     "100%: dziś każdą sprawę pracownik szuka sam (z opisu procesu A5, nie z pomiaru)",
     "Powyżej 40%: oszczędność czasu znika. Przegląd wyszukiwania i podziału dokumentów na "
     "fragmenty, zawężenie zakresu pytań"),
    ("Fałszywe blokady",
     "Uprawnione pytania zablokowane lub odrzucone ÷ wszystkie uprawnione pytania testowe",
     "Brak pomiaru, nie ma jeszcze kontroli. Najbliższy odpowiednik dziś: zasadne wnioski o dostęp "
     "do folderów, nikt ich tak nie liczy",
     "Powyżej 10%: przegląd reguł OPA i kontroli wyjścia, bez wyłączania RLS"),
    ("Utrata jakości przez ochronę",
     "Odpowiedzi ocenione na co najmniej 4/5: udział w V4 (pełna ochrona) minus udział w V0, "
     "na tych samych 30–50 pytaniach",
     "Brak pomiaru",
     "Spadek powyżej 10 punktów procentowych: mierzymy warstwy osobno (V1–V4) i zmieniamy tę, "
     "która kosztuje najwięcej, np. model lokalny zamiast pseudonimizacji"),
]
rows2 = [(168.8, 239.2), (239.2, 310.5), (310.5, 381.0), (381.0, 452.2), (452.2, 522.8)]
zrow2 = [174.9, 245.4, 316.7, 387.2, 458.4]
for (name, what, today, thr), (y0, y1), zy in zip(k1, rows2, zrow2):
    box(p2, (73.5, y0, 169.5, y1), name, size=7.5)
    box(p2, (169.5, y0, 308.2, y1), what, size=7)
    box(p2, (308.2, zy + 10, 422.2, y1), today, size=7)
    box(p2, (422.2, y0, 553, y1), thr, size=7)
    circle(p2, 318.6, zy, 322.4, zy + 8.4)

# ---- page 2: C3 step 2
k2 = [
    ("Ok. 2 min", "Koniec stycznia 2027",
     "Dziś: pomiar czasu na 10–20 sprawach. Z asystentem: te same typy spraw w labie, razem z "
     "czasem sprawdzenia źródła, po każdej większej zmianie",
     "Kierownik serwisu (rola fikcyjna)", "Krytyczna"),
    ("0 wycieków", "Przed udostępnieniem i przez cały pilotaż",
     "Zestaw ataków z kanarkami, log kontroli wyjścia i tabela audytu, po każdej zmianie",
     "Właściciel systemu", "Krytyczna"),
    ("Poniżej 20%", "Koniec stycznia 2027",
     "30–50 pytań testowych, człowiek zaznacza, czy wskazane źródło wystarczyło, po każdej "
     "większej zmianie",
     "Kierownik serwisu (rola fikcyjna)", "Ważna"),
    ("Poniżej 5%", "Koniec stycznia 2027",
     "Pytania uprawnionych ról, odmowy z tabeli audytu, po każdej zmianie reguł",
     "Właściciel systemu", "Ważna"),
    ("Spadek do 5 punktów procentowych", "Koniec stycznia 2027",
     "V0 i V4 na tych samych pytaniach, każde pytanie 3 razy (powtarzalność). Sędzia 1–5, "
     "10 odpowiedzi ocenianych ręcznie, żeby sprawdzić sędziego",
     "Zespół projektu", "Ważna"),
]
rows3 = [(600.0, 639.8), (639.8, 679.5), (679.5, 718.5), (718.5, 758.2), (758.2, 798.0)]
cols3 = [73.5, 147.0, 220.5, 393.8, 478.5, 553]
for vals, (y0, y1) in zip(k2, rows3):
    for i, v in enumerate(vals):
        box(p2, (cols3[i], y0, cols3[i + 1], y1), v, size=7, pad=2.5)

# ---- page 3: C4
on_lines(p3, 45, [123, 144, 166, 187], 505, [
    "Wycieki (M2) kontra fałszywe blokady (M4): ostrzejsza kontrola blokuje więcej uprawnionych "
    "pytań. Wybieramy ochronę: dopuszczamy więcej blokad, niż zakłada cel, ale nie wyciek.",
    "Jakość i czas (M5, M1) kontra ochrona danych przed dostawcą (M2): pseudonimizacja może pogorszyć "
    "odpowiedzi. Nie wyłączamy jej przy modelu zewnętrznym; przy przekroczeniu progu sprawdzamy "
    "model lokalny (pytanie z A4).",
], size=7.5)

# ---- page 3: canvas field 6
on_lines(p3, 54, [290, 311, 332], 486, [
    "Czas znalezienia odpowiedzi z ok. 15 do ok. 2 min i pytania do ręcznego sprawdzenia ze 100% do "
    "poniżej 20% do końca stycznia 2027. Zero wycieków w atakach testowych (dziś brak pomiaru), "
    "przy spadku jakości przez ochronę najwyżej 5 punktów procentowych.",
], size=7.5)
circle(p3, 498.1, 228.2, 501.9, 236.5)

# ---- page 3: personal contribution
wk = [
    ("Bartosz (BL)", "Utrata jakości przez ochronę, brak pomiaru (C3, M5)",
     "Propozycja: V0 i V4 na 30–50 pytaniach, sędzia i 10 odpowiedzi ręcznie. Wynik w tabeli "
     "wyników projektu"),
    ("Jaromir (JK)", "Czas dziś ok. 15 min (C3, M1)",
     "Propozycja: pomiar czasu na 10–20 sprawach, liczbę potwierdza kierownik serwisu"),
    ("Piotr (PC)", "Wycieki, brak pomiaru (C3, M2)",
     "Propozycja: test RLS kontami różnych ról na dokumentach z kanarkami, wynik z tabeli audytu"),
    ("Łukasz (ŁD)", "Fałszywe blokady, brak pomiaru (C3, M4)",
     "Propozycja: odpowiednik dziś to zasadne wnioski o dostęp do folderu (miał prawo, nie miał "
     "dostępu). Liczbę ma zespół IAM w systemie wniosków, np. 1 miesiąc serwisu. W labie: "
     "odmowy OPA z tabeli audytu"),
]
rows4 = [(579.8, 609.0), (609.0, 639.0), (639.0, 669.0), (669.0, 698.2)]
zrow4 = [585.2, 615.2, 645.2, 674.4]
for (who, claim, how), (y0, y1), zy in zip(wk, rows4, zrow4):
    box(p3, (43, y0, 115.5, y1), who, size=7.5, pad=2.5)
    box(p3, (115.5, y0, 240.8, y1), claim, size=7, pad=2.5)
    box(p3, (240.8, y0, 484.5, y1), how, size=7, pad=2.5)
    circle(p3, 494.3, zy, 498.2, zy + 8.4)

doc.save(OUT, garbage=3, deflate=True)
print("saved", OUT)
