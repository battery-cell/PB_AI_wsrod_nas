# PB Maker Match v5 — Opis funkcjonalności

**PB Maker Match v5** to aplikacja webowa (mobile-first) stworzona dla uczniów szkół średnich (liceów i techników), która w angażujący, pozbawiony stresu sposób pomaga odkryć techniczne kierunki studiów na **Politechnice Białostockiej (PB)**, a następnie pozwala **od razu doświadczyć praktycznego mini-laboratorium napędzanego sztuczną inteligencją (Google Gemini)** — bez wymagania żadnego wcześniejszego doświadczenia.

---

## 1. Problem i cel aplikacji

Wybór kierunku studiów technicznych często przytłacza maturzystów i uczniów młodszych klas:
- oficjalne opisy sylabusów są pełne akademickiego żargonu,
- uczniowie spoza profili informatycznych lub bez doświadczenia w programowaniu/elektronice obawiają się, że „nie dadzą sobie rady”,
- tradycyjne quizy zawodowe kończą się ogólnym wynikiem bez wskazania, *jak naprawdę wygląda praca na danym kierunku* i *od czego zacząć jeszcze dzisiaj*.

**Rozwiązanie (PB Maker Match v5):**
1. **Zamiast suchej ankiety** — dynamiczna, adaptacyjna talia kart typu *swipe* (126 wyzwań projektowych), która reaguje na wybory użytkownika w czasie rzeczywistym.
2. **Zamiast samego wyniku procentowego** — spersonalizowane **Laboratorium AI w modelu „Teach Before Testing”**, które najpierw uczy podstaw w 20 sekund na analogiach z życia codziennego, a dopiero potem daje do rozwiązania mini-zadanie z pierwszego roku studiów na PB.
3. **Zamiast „zostawienia użytkownika z niczym”** — konkretny 15-minutowy projekt na weekend, grywalizacja (XP, licznik budujących), darmowe narzędzia/symulatory startowe oraz lista kół naukowych i ścieżek kariery na Politechnice Białostockiej.

---

## 2. Kluczowe moduły i funkcjonalności

### 2.1. Onboarding: Wybór profilu szkolnego i długości testu (`/` oraz `/set-profile/`)
Aplikacja dopasowuje swoje działanie od pierwszego ekranu:
- **4 profile szkolne**, które inicjalizują początkowe wektory cech (`seed_scores`) oraz kontekst promptu AI (`ai_context`):
  1. 💻 **Mat-Inf / Technik Informatyk** — kod, algorytmy, sieci, bazy danych, matematyka rozszerzona.
  2. ⚡ **Mat-Fiz (Liceum)** — fizyka, wzory, mechanika, prąd, myślenie analityczne.
  3. 🔧 **Technik Elektronik / Mechatronik / Elektryk** — lutownica, schematy, mikrokontrolery, PLC, praktyka warsztatowa.
  4. 🚀 **Inny profil — wchodzę w Tech!** — Biol-Chem, Human lub ogólny; zerowy próg wejścia i maksymalnie przyjazny język analogii.
- **3 tryby długości talii** wybierane przed startem:
  - ⚡ **12 kart (Sprint)** — szybkie dopasowanie w ~1 minutę,
  - 🔥 **20 kart (Deep)** — pogłębiona analiza zainteresowań,
  - 👑 **30 kart (Pro)** — pełna eksploracja przekrojowa.

### 2.2. Adaptacyjny silnik kart Swipe (`/deck/` oraz `POST /swipe/`)
Serce etapu odkrywania zainteresowań stanowi baza **126 zbalansowanych kart** obejmujących **6 cech inżynierskich** (po dokładnie 21 kart na każdą cechę):
- 💻 **Kod (`code`)**,
- 🔌 **Sprzęt (`hardware`)**,
- 🤖 **Roboty (`mech`)**,
- 🛡️ **Cyber (`security`)**,
- 🧠 **AI / Matma (`data`)**,
- ⚡ **Energia (`energy`)**.

Karty podzielone są na **3 poziomy zaawansowania (Tiery)** i 4 typy (`project` — 31, `vibe` — 11, `followup` — 48, `boss` — 36):
- **Tier 1 (42 karty startowe)** — wprowadzające pytania dopasowane do profilu szkolnego (`profile_fit`).
- **Tier 2 (48 kart Follow-Up)** — pogłębione wyzwania w domenie, która spodobała się uczniowi.
- **Tier 3 (36 kart Boss Level)** — ambitne projekty poziomu PRO (np. łazik marsjański, zasilanie hyperscale AI data center, zaawansowane CTF).

**Mechanika interakcji i adaptacji:**
- **3 gesty / akcje** (obsługiwane przeciąganiem palcem/myszą z dynamicznymi stemplami na karcie, dużymi przyciskami oraz strzałkami na klawiaturze `←`, `↑`, `→`):
  - **← Pass** (mnożnik `-0.4`) — płynny **pivot** do innej, najsłabiej poznanej dotąd dziedziny.
  - **→ Chcę to!** (mnożnik `+1.0`) — **eskalacja** na wyższy Tier (Tier 1 → Tier 2 → Tier 3) w obrębie tej samej cechy.
  - **↑ Sztos 2x!** (mnożnik `+2.0`) — podwójne wzmocnienie wag + natychmiastowa eskalacja i animacja `🔥 2X BOOST!`.
- **Informacja zwrotna na żywo (Live Feedback):**
  - Pasek postępu i licznik kart (`1 / 12`),
  - Pasek aktywnych cech (**Live Trait Pulse Chips**), który podświetla rosnące obszary po każdym ruchu,
  - Dynamiczny **baner adaptacyjny** informujący użytkownika, *dlaczego* widzi kolejną kartę (np. *„🔗 Dopasowane do Twojego ostatniego wyboru!”*, *„🔥 Boss Level — wchodzimy na poziom PRO!”*, *„🔄 Zmieniamy klimat — sprawdź inne podejście!”*),
  - Licznik serii pozytywnych wyborów (**Build Streak** `🔥 2x`, `🔥 3x`...),
  - Dolny pasek z **10 rotującymi hasłami motywacyjnymi**.

### 2.3. Algorytm dopasowania i ekran wyników (`/results/`)
Po przejściu wybranej liczby kart backend oblicza dopasowanie do **11 kierunków technicznych z 3 wydziałów PB**:
- Wynik dla każdego kierunku wyznaczany jest jako znormalizowany iloczyn skalarny wektora cech użytkownika i wektora wag kierunku:
  $$\text{score} = \frac{\vec{u} \cdot \vec{w}}{\|\vec{w}\|}$$
- Wyniki są skalowane do czytelnego procentu dopasowania (**58% – 99%**) i prezentowane jako:
  - **Karta #1 Top Match** — wydział, archetyp studenta (np. *Architekt Kodu*, *Cyfrowy Duch*, *Pogromca Robotów*), opis klimatu studiów, używane technologie, główne wezwanie do **Zadania AI** oraz szybki podgląd darmowych źródeł startowych.
  - **2 kierunki bliskie podium (Runner-ups)** — klikalne karty umożliwiające natychmiastowe przetestowanie również alternatywnych kierunków w Laboratorium AI.

### 2.4. Laboratorium AI „Teach Before Testing” (`/major/<slug>/exercise/`)
Najważniejszy wyróżnik wersji v5 — interaktywny moduł pierwszego kontaktu z wybranym kierunkiem, zaprojektowany specjalnie z myślą o **osobach z zerowym doświadczeniem**.

Działa w dwóch płynnie przełączanych trybach:
- **✨ Live Gemini AI** (wykorzystuje oficjalne `google-genai` SDK i model `gemini-2.5-flash` z ustrukturyzowaną odpowiedzią JSON) — generuje unikalne zadania spersonalizowane pod profil szkolny i konkretne karty polubione przez ucznia podczas swipe'owania.
- **⚡ Tryb Demo / Fallback offline** — wszystkie 11 kierunków posiada kompletne, ręcznie dopracowane zadania w języku polskim i angielskim, dzięki czemu aplikacja działa niezawodnie nawet bez klucza API lub bez dostępu do internetu (np. podczas prezentacji na żywo).

**Struktura każdego zadania w AI Lab:**
1. **Baner Zero-Experience (`🌱`)** — zmniejsza barierę wejścia i przypomina, że na PB wszystkiego uczy się od podstaw na 1. semestrze.
2. **Krok 1 — 20-sekundowa ściągawka (`quick_explainer`)** — tłumaczy kluczową ideę zadania za pomocą analogii z życia codziennego *zanim* uczeń zobaczy pytanie.
3. **Mini-słowniczek (`jargon_buster`)** — rozkodowuje każde techniczne pojęcie lub symbol użyty w przykładzie.
4. **Krok 2 — Mini-zadanie z labów PB** — realistyczna scenka laboratoryjna z czytelnym fragmentem kodu, schematu, logu sieciowego lub odczytu z czujnika (`snippet`).
5. **Tłumaczenie linijka po linijce (`snippet_walkthrough`)** — rozwijany przycisk *„Przetłumacz ten zapis linijka po linijce na ludzki”*, objaśniający każdą linijkę bez żargonu.
6. **Podwójna siatka bezpieczeństwa bez psucia zabawy:**
   - 💡 **Pokaż podpowiedź (`hint`)** — delikatnie naprowadza na trop bez zdradzania odpowiedzi.
   - 🧩 **Wytłumacz jeszcze prościej (ELI5)** (`POST /major/<slug>/exercise/explain/`) — na żądanie generuje w Gemini (lub pobiera z fallbacku) superprostą analogię z codziennego życia (gotowanie, jazda na rowerze, gry wideo).
7. **Interaktywne opcje + głębokie wyjaśnienie (`deep_explanation`)** — wybór odpowiedzi daje natychmiastowy feedback (poprawna odpowiedź przyznaje **+50 XP** i wyzwala komunikat w dolnym docku; błędna delikatnie tłumaczy konsekwencje bez krytyki) oraz odsłania wyjaśnienie *krok po kroku*, dlaczego rozwiązanie działa.
8. **AI Mentor — „Masz pytanie albo własny pomysł?”** (`POST /major/<slug>/exercise/evaluate/`) — uczeń może wpisać własne pytanie lub alternatywny pomysł rozwiązania (do 300 znaków); AI Mentor ocenia intuicję, łączy ją z realnym narzędziem z 1. semestru na PB i przyznaje bonus **+35–40 XP**.
9. **Nieskończona liczba rund (`🎲 Nowe zadanie AI`)** (`POST /major/<slug>/exercise/generate/`) — generowanie kolejnych wyzwań dla tego samego kierunku.

### 2.5. Aktywacja: Mikro-projekt na weekend, narzędzia startowe i społeczność PB
Po rozwiązaniu zadania aplikacja zamienia ciekawość w pierwsze realne działanie:
- **Weekend Micro-Project Spark** — 3-krokowy mini-projekt do zrobienia w 15 minut w domu.
- **Zobowiązanie i licznik społeczny (`POST /major/<slug>/commit/`)** — przycisk *„Biorę ten projekt! (+100 XP)”* trwale zwiększa licznik osób budujących projekt na danym kierunku (`builders_count` w bazie danych, z ochroną przed wielokrotnym nabijaniem w sesji).
- **Zestaw darmowych narzędzi startowych (`starter_resources`)** — 3 do 4 wyselekcjonowanych linków na kierunek (darmowe symulatory, edytory, kursy m.in. Django Tutorial, CS50x, Godot Engine, oraz oficjalny portal rekrutacyjny PB `kandydacipb.edu.pl`).
- **Kariera i koła naukowe PB** — prezentacja realnych ścieżek zawodowych oraz studenckich kół naukowych (m.in. *Koło Gier Komputerowych Vector*, *Cerber Motorsport*, *SumoMasters / Łaziki*, *Math4You*, *Koło Naukowe Elektroników*).

### 2.6. Katalog wszystkich 11 kierunków (`/majors/`), dwujęzyczność (`/lang/`) i tryb LAN
- **Katalog kierunków z filtrem wydziałowym** (`Wszystkie`, `WI`, `WE`, `WM`) pozwala w dowolnym momencie przejść bezpośrednio do Laboratorium AI wybranego kierunku bez przechodzenia całego testu.
- **Pełna dwujęzyczność PL ↔ EN** — pojedyncze kliknięcie w nagłówku przełącza cały interfejs, 126 kart, opisy kierunków, linki, hasła motywacyjne oraz język odpowiedzi Gemini AI.
- **Mobile-First + tryb LAN** — interfejs zaprojektowany pod ekrany smartfonów (ciemny motyw `slate-950` z wysokokontrastowymi akcentami `emerald`/`cyan`/`amber`). Skrypt `./run.sh --lan` uruchamia serwer na `0.0.0.0:8000`, pozwalając natychmiast otworzyć aplikację na telefonach w lokalnej sieci Wi-Fi (idealne na stoisko targowe lub pokaz dla jury).

---

## 3. Lista 11 kierunków Politechniki Białostockiej w bazie

| Wydział | Kierunek | Archetyp | Przykładowe narzędzia i technologie |
| :--- | :--- | :--- | :--- |
| **WI** | 💻 Informatyka | Architekt Kodu | Python, C++, Django, Docker, Git, React |
| **WI** | 🕵️ Cyberbezpieczeństwo | Cyfrowy Duch | Linux, Kali, Wireshark, Python, Burp Suite, Bash |
| **WI** | 🧠 Data Science | Zaklinacz AI | Python, PyTorch, Pandas, SQL, Jupyter |
| **WI** | 📐 Matematyka stosowana | Mózg Algorytmu | Python, R, MATLAB, LaTeX, NumPy |
| **WE** | 🔌 Elektronika i telekomunikacja | Władca Krzemu | ESP32, STM32, KiCad, C/C++, Oscyloskop |
| **WE** | 🏭 Cyfryzacja przemysłu | Inżynier Przemysłu 4.0 | MQTT, Node-RED, PLC, Python, Cloud IoT |
| **WE** | 🚗 Elektromobilność | Konstruktor EV | CAN Bus, MATLAB/Simulink, Power Electronics, BMS |
| **WE** | ⚡ Elektrotechnika (+ studia dualne) | Mistrz Wysokich Mocy | AutoCAD Electrical, PLC, KNX, Smart Grid |
| **WE** | ☀️ Ekoenergetyka | Inżynier Zielonej Energii | PV*SOL, Smart Metering, Energy Storage, IoT |
| **WM** | 🤖 Automatyka i robotyka | Pogromca Robotów | ROS 2, C++, Python, PLC, OpenCV, STM32 |
| **WM** | 🦾 Mechatronika | Konstruktor Prototypów | SolidWorks, Druk 3D, Arduino, C++, Czujniki |

---

## 4. Architektura techniczna i mapa endpointów

### Stos technologiczny
- **Backend:** Python 3.10+, Django 5.1+ (`pb_finder`, aplikacja `finder`).
- **Baza danych:** SQLite (`db.sqlite3`) z automatycznym seedowaniem komendą `python manage.py seed_pb` (modele: `Major`, `SwipeCard`, `MotivationMessage`).
- **Sztuczna inteligencja:** Google GenAI SDK (`google-genai>=1.0.0`), domyślny model `gemini-2.5-flash` z wymuszonym formatem `application/json` i bezpiecznym fallbackiem offline.
- **Frontend:** Django Templates, Tailwind CSS, czysty JavaScript (Pointer Events dla płynnych gestów swipe, Fetch API, brak ciężkich bundlerów).
- **Automatyzacja uruchomienia:** skrypt `run.sh` (automatyczne utworzenie `venv`, instalacja zależności, migracje, seedowanie i start serwera; flagi `--lan` i `--reseed`).

### Mapa URL i API

| Ścieżka | Metoda | Opis |
| :--- | :--- | :--- |
| `/` | `GET` | Wybór profilu szkolnego i długości talii (12 / 20 / 30) |
| `/set-profile/` | `POST` | Zapis profilu, inicjalizacja wektora cech w sesji i przejście do talii |
| `/deck/` | `GET` | Widok adaptacyjnej talii kart swipe |
| `/swipe/` | `POST` (JSON) | Przetworzenie gestu (`left`/`right`/`up`), aktualizacja cech i dobór kolejnej karty |
| `/results/` | `GET` | Wyliczenie i prezentacja podium TOP 3 dopasowanych kierunków |
| `/majors/` | `GET` | Katalog wszystkich 11 kierunków z filtrowaniem po wydziałach (WI/WE/WM) |
| `/major/<slug>/exercise/` | `GET` | Widok Laboratorium AI, mikro-projektu i narzędzi startowych dla kierunku |
| `/major/<slug>/exercise/generate/` | `POST` (JSON) | Wygenerowanie zadania AI (runda #N) w Gemini lub trybie Demo |
| `/major/<slug>/exercise/explain/` | `POST` (JSON) | Wyjaśnienie zadania jeszcze prościej (ELI5) przez AI |
| `/major/<slug>/exercise/evaluate/` | `POST` (JSON) | Ocena własnego pytania / pomysłu użytkownika przez AI Mentora |
| `/major/<slug>/commit/` | `POST` (JSON) | Zobowiązanie do wykonania mikro-projektu i zwiększenie `builders_count` |
| `/lang/` | `GET` | Przełączenie języka sesji (`pl` ↔ `en`) |
| `/reset/` | `GET` | Reset sesji testu i powrót na ekran startowy |
