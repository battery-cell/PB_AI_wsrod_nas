# Scenariusz prezentacji wideo — PB Maker Match v5

- **Czas trwania:** ~2 min 45 s (165 sekund)
- **Format:** 1920×1080 (16:9, 30 lub 60 fps) — aplikacja wyświetlana w ramce smartfona lub widoku mobilnym obok slajdów z `prezentacja/slajdy.html`
- **Ton:** dynamiczny, nowoczesny, przystępny, bez sztywnego żargonu
- **Muzyka w tle:** delikatny, nowoczesny podkład lo-fi / synth-tech (głośność -22 do -26 dB pod głosem lektora)

---

## Przegląd czasowy

| Czas | Scena | Źródło obrazu |
| :--- | :--- | :--- |
| `00:00 – 00:20` | 1. Hook i Problem | `slajdy.html` (Slajdy 1–2) |
| `00:20 – 00:40` | 2. Onboarding i wybór profilu | Nagranie ekranu: `/` |
| `00:40 – 01:10` | 3. Adaptacyjna talia 126 kart Swipe | Nagranie ekranu: `/deck/` |
| `01:10 – 01:30` | 4. Algorytm i ekran wyników TOP 3 | Nagranie ekranu: `/results/` + `slajdy.html` (Slajd 4) |
| `01:30 – 02:10` | 5. Laboratorium AI „Teach Before Testing” | Nagranie ekranu: `/major/<slug>/exercise/` |
| `02:10 – 02:30` | 6. Mikro-projekt, narzędzia, katalog i PL/EN | Nagranie ekranu: dół AI Lab + `/majors/` + `/lang/` |
| `02:30 – 02:45` | 7. Architektura i zakończenie | `slajdy.html` (Slajdy 5–6) |

---

## Scena 1: Hook i Problem (`00:00 – 00:20`)

- **Obraz:**
  - `00:00 – 00:08`: **Slajd 1** (`slajdy.html`) — plansza tytułowa „PB Maker Match v5 — Odkryj swój kierunek na Politechnice Białostockiej z AI”.
  - `00:08 – 00:20`: **Slajd 2** (`slajdy.html`) — kontrast: po lewej ściana tekstu i żargonu z sylabusów, po prawej „PB Maker Match: 126 kart + AI Lab od zera”.
- **Napisy na ekranie (lower-third / callouts):** `Wybór studiów bez stresu` • `Zero wymaganej wiedzy na start`
- **Lektor:**
  > Wybór studiów technicznych często przeraża. Oficjalne opisy kierunków pełne są żargonu, a wielu uczniów myśli: „nie umiem jeszcze programować ani lutować — czy w ogóle się nadaję?”. Dlatego stworzyliśmy **PB Maker Match v5** — inteligentną aplikację webową, która pomaga uczniom szkół średnich odkryć kierunki na Politechnice Białostockiej i od razu poczuć, jak wyglądają prawdziwe laboratoria.

---

## Scena 2: Onboarding — profil szkolny i tempo (`00:20 – 00:40`)

- **Obraz:**
  - Nagranie ekranu aplikacji pod adresem `http://127.0.0.1:8000/` (najlepiej w szerokości mobilnej ok. 430 px na środku ekranu lub w DevTools Device Mode).
  - Kursor wskazuje przełącznik długości talii: `⚡ 12 Sprint`, `🔥 20 Deep`, `👑 30 Pro`. Wybiera `12 Sprint`.
  - Kursor przejeżdża po 4 profilach szkolnych i klika np. `🚀 Inny profil — wchodzę w Tech!` (lub `💻 Mat-Inf / Technik Informatyk`).
- **Napisy na ekranie:** `4 profile szkolne` • `12 / 20 / 30 kart`
- **Lektor:**
  > Wszystko zaczyna się od prostego onboardingu. Uczeń wybiera swój profil szkolny — od Mat-Infu i technikum elektronicznego, aż po profile nietechniczne dla osób dopiero wchodzących w świat technologii — oraz długość sesji: szybki sprint dwunastu kart, tryb dwudziestu lub pełne trzydzieści kart. Profil od razu konfiguruje początkowe wagi i sposób, w jaki będzie tłumaczyła sztuczna inteligencja.

---

## Scena 3: Adaptacyjna talia 126 kart Swipe (`00:40 – 01:10`)

- **Obraz:**
  - Nagranie ekranu `/deck/`.
  - `00:42`: Przeciągnięcie karty w prawo (`CHCĘ TO!`) — pojawia się zielony stempel, animacja `⚡ +1 BUILD!`, podświetlenie chipa cechy u góry i baner `🔗 Dopasowane do Twojego ostatniego wyboru!` oraz przejście na **Tier 2**.
  - `00:50`: Przeciągnięcie kolejnej karty w górę (`🔥 SZTOS 2X!`) — animacja `🔥 2X BOOST!`, seria `🔥 2x`, przejście na **Tier 3 Boss Level** (złota ramka karty) i baner `🔥 Boss Level — wchodzimy na poziom PRO!`.
  - `00:58`: Przeciągnięcie karty w lewo (`PASS`) — baner `🔄 Zmieniamy klimat — sprawdź inne podejście!` i automatyczny pivot do innej dziedziny.
  - `01:04 – 01:10`: Przyspieszony montaż (2x speed) ostatnich kilku kart aż pasek postępu dojdzie do 100%.
- **Napisy na ekranie:** `126 kart • 6 cech • 3 poziomy trudności` • `← Pass | ↑ Sztos 2x | → Chcę to!`
- **Lektor:**
  > Zamiast nudnej ankiety mamy dynamiczną talię stu dwudziestu sześciu kart podzielonych na sześć cech inżynierskich i trzy poziomy trudności. Każdy gest ma znaczenie: przesunięcie w prawo oznacza zainteresowanie i eskaluje temat na wyższy poziom, aż do kart Boss Level. Przesunięcie w górę daje podwójny boost, a odrzucenie karty w lewo natychmiast zmienia dziedzinę, badając nieodkryte jeszcze obszary. Na żywo pulsują wskaźniki cech, rośnie seria wyborów, a na dole rotują krótkie hasła motywacyjne.

---

## Scena 4: Algorytm i ekran wyników TOP 3 (`01:10 – 01:30`)

- **Obraz:**
  - `01:10 – 01:22`: Ekran `/results/` — pojawia się karta **Top Match** (np. *Informatyka*, *Cyberbezpieczeństwo* albo *Automatyka i robotyka*) z wynikiem procentowym (np. `98%`), wydziałem, archetypem, tagami technologii i szybką listą darmowych źródeł.
  - `01:22 – 01:30`: Przewinięcie niżej do 2 kierunków bliskich podium (Runner-ups) oraz krótka przebitka na **Slajd 4** (`11 kierunków • 3 wydziały PB: WI, WE, WM`). Kliknięcie zielonego przycisku **„⚡ Odpal zadanie AI + Narzędzia Startowe”**.
- **Napisy na ekranie:** `11 kierunków PB (WI • WE • WM)` • `Znormalizowany algorytm dopasowania`
- **Lektor:**
  > Po zakończeniu talii silnik oblicza znormalizowany iloczyn skalarny wektora cech ucznia dla jedenastu kierunków z trzech wydziałów Politechniki Białostockiej: Informatyki, Elektrycznego i Mechanicznego. Uczeń otrzymuje podium TOP 3 z procentowym dopasowaniem, archetypem studenta i zestawem technologii. Ale zamiast kończyć na wyniku, zapraszamy go od razu do praktycznego Laboratorium AI.

---

## Scena 5: Laboratorium AI „Teach Before Testing” (`01:30 – 02:10`)

- **Obraz:**
  - Ekran `/major/<slug>/exercise/` (z widocznym statusem `✨ Live Gemini AI` lub `⚡ Demo Mode`).
  - `01:32`: Zbliżenie na zielony **baner Zero-Experience** oraz **Krok 1: 20-sekundowa ściągawka** i **Mini-słowniczek pojęć**.
  - `01:42`: Przewinięcie do **Kroku 2: Mini-zadanie z labów PB** z ramką kodu/schematu. Kliknięcie przycisku **„🔍 Przetłumacz ten zapis linijka po linijce na ludzki”** — lista płynnie się rozwija.
  - `01:50`: Kliknięcie **„💡 Pokaż podpowiedź”**, a następnie **„🧩 Wytłumacz jeszcze prościej”** — pojawia się proste wyjaśnienie z analogią z życia codziennego (ELI5).
  - `01:58`: Wybór poprawnej odpowiedzi — podświetlenie na zielono, **+50 XP**, aktualizacja paska motywacyjnego i odsłonięcie sekcji **„📖 Krok po kroku — dlaczego tak to działa”**.
  - `02:04`: Wpisanie krótkiego pytania w pole **AI Mentora** (np. *„A co jeśli chcę dodać drugi bonus?”*) i kliknięcie **Wyślij** — AI odpowiada przyjaźnie i dopisuje kolejne punkty XP.
- **Napisy na ekranie:** `Model „Teach Before Testing”` • `Google Gemini 2.5 Flash + pełny tryb offline` • `AI Mentor + ELI5`
- **Lektor:**
  > To najważniejsza nowość wersji piątej — laboratorium zaprojektowane w filozofii „najpierw naucz, potem sprawdź”. Nawet osoba z zerowym doświadczeniem dostaje najpierw dwudziestosekundową ściągawkę na analogiach z życia i mini-słowniczek pojęć. Dopiero potem widzi realistyczne zadanie z pierwszego roku studiów. Pod kodem lub schematem można jednym kliknięciem włączyć tłumaczenie linijka po linijce na ludzki język, odkryć podpowiedź albo poprosić AI o wyjaśnienie jeszcze prościej. Po odpowiedzi system tłumaczy krok po kroku, dlaczego rozwiązanie działa, a wbudowany AI Mentor na modelu Google Gemini odpowiada na własne pomysły i pytania ucznia — z pełnym trybem offline jako niezawodnym zabezpieczeniem.

---

## Scena 6: Mikro-projekt, narzędzia, katalog i dwujęzyczność (`02:10 – 02:30`)

- **Obraz:**
  - `02:10`: Przewinięcie w dół strony AI Lab do sekcji **„🛠️ Spróbuj w 15 minut w domu”**. Kliknięcie przycisku **„🚀 Biorę ten projekt! (+100 XP)”** — licznik osób budujących (`🔥`) rośnie o 1, a licznik XP przeskakuje w górę.
  - `02:17`: Przewinięcie przez **Darmowe narzędzia, symulatory i link do rekrutacji PB** oraz sekcję **Kariera i koła naukowe PB** (Vector, Cerber Motorsport, SumoMasters).
  - `02:23`: Kliknięcie w górnym pasku `🎓 Kierunki` (pokazanie filtra `Wszystkie / WI / WE / WM`), a następnie przełącznika `🇵🇱 PL → EN` — cały interfejs natychmiast przełącza się na język angielski.
- **Napisy na ekranie:** `Mikro-projekt w 15 minut` • `Darmowe symulatory i koła naukowe PB` • `PL ↔ EN`
- **Lektor:**
  > Żeby nie skończyło się tylko na teorii, każde zadanie zamyka piętnastominutowy mikro-projekt na weekend, lista w stu procentach darmowych narzędzi i symulatorów oraz przegląd kół naukowych Politechniki Białostockiej. Jednym kliknięciem uczeń przyjmuje wyzwanie, a w górnym menu może przejrzeć katalog wszystkich jedenastu kierunków lub przełączyć całą aplikację — wraz z odpowiedziami AI — na język angielski.

---

## Scena 7: Architektura i Zakończenie (`02:30 – 02:45`)

- **Obraz:**
  - `02:30 – 02:38`: **Slajd 5** (`slajdy.html`) — architektura techniczna: Django 5+, Google GenAI SDK (`gemini-2.5-flash`), SQLite, Tailwind CSS, jedno-komendowe uruchomienie `./run.sh --lan` na smartfony przez Wi-Fi.
  - `02:38 – 02:45`: **Slajd 6** (`slajdy.html`) — plansza końcowa: „PB Maker Match v5 — Od pierwszej karty do pierwszego projektu na Politechnice Białostockiej”.
- **Napisy na ekranie:** `./run.sh --lan` • `Gotowe na smartfony przez Wi-Fi`
- **Lektor:**
  > Aplikacja działa na lekkim stosie Django, SQLite i Google GenAI SDK, uruchamia się jedną komendą, a tryb LAN pozwala natychmiast testować ją na telefonach na stoisku lub w klasie. **PB Maker Match** — bo każdy inżynier zaczynał od jednego, małego kroku. Dziękujemy za uwagę!
