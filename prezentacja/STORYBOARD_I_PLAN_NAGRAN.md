# Storyboard i plan nagrań wideo — PB Maker Match v5

Praktyczny przewodnik techniczny, który pozwala nagrać płynne, profesjonalne wideo prezentacyjne w **15–20 minut** za pomocą OBS Studio (lub dowolnego rejestratora ekranu) oraz prostego montażu (CapCut / DaVinci Resolve / Kdenlive).

---

## 1. Przygotowanie środowiska przed nagraniem

### Uruchomienie aplikacji
1. (Opcjonalnie, ale zalecane do pokazania znaczka `✨ Live Gemini AI`) Upewnij się, że masz plik `.env` z poprawnym kluczem:
   ```bash
   cp .env.example .env
   # Ustaw GEMINI_API_KEY=... oraz opcjonalnie GEMINI_MODEL=gemini-2.5-flash
   ```
   > Jeśli nie masz klucza API w momencie nagrywania, aplikacja automatycznie uruchomi się w pełnowartościowym **trybie Demo/Fallback** (wszystkie 11 kierunków mają kompletne ściągawki, słowniczki, tłumaczenia linijka po linijce i wyjaśnienia ELI5).
2. Zresetuj bazę do czystych wartości startowych i uruchom serwer:
   ```bash
   ./run.sh --reseed
   ```
3. Otwórz dwa okna / karty w przeglądarce:
   - **Karta A (Aplikacja):** `http://127.0.0.1:8000/` — włącz w DevTools (`F12` → `Ctrl+Shift+M`) widok mobilny **430 × 932 px** (np. iPhone 14 Pro Max) lub ustaw szerokość okna przeglądarki na ~520 px, żeby design mobile-first wyglądał idealnie.
   - **Karta B (Slajdy prezentacji):** otwórz lokalnie plik `prezentacja/slajdy.html` i naciśnij `F` (tryb pełnoekranowy) — posłuży do nagrania czystych plansz tytułowych, wykresów i podsumowania.

### Zalecane ustawienia OBS Studio
- **Rozdzielczość bazowa i wynikowa:** `1920 × 1080`, `30 fps` (lub `60 fps` dla superpłynnych animacji swipe).
- **Format zapisu:** `.mkv` (remuksowanie do `.mp4` po nagraniu chroni przed utratą pliku przy zawieszeniu).
- **Kadr dla aplikacji (Sceny 2–6):** możesz ustawić na scenie w OBS tło `slate-950` (`#020617`) z subtelnym napisem z boku, a na środku ramkę z aplikacją (proporcje telefonu) — albo nagrywać pełne okno przeglądarki na 125% powiększenia.
- **Audio:** nagraj lektora osobno (np. w Audacity lub telefonem w cichym pokoju) na podstawie `prezentacja/LEKTOR_TELEPROMPTER.txt` — o wiele łatwiej zsynchronizować obraz do głosu niż mówić i klikać jednocześnie.

---

## 2. Lista ujęć (Shotlist) i dokładna kolejność kliknięć

| Nr ujęcia | Zakres w filmie | Co nagrać / co dokładnie kliknąć | Wskazówka wizualna |
| :--- | :--- | :--- | :--- |
| **Ujęcie 1** | `00:00 – 00:08` | `slajdy.html` — **Slajd 1** (Tytuł) | Przytrzymaj 8 s; możesz dodać lekkie powiększenie (Ken Burns 100%→103%) w montażu |
| **Ujęcie 2** | `00:08 – 00:20` | `slajdy.html` — **Slajd 2** (Problem vs Rozwiązanie) | Przejście gładkie (Cross Dissolve 0,3 s) |
| **Ujęcie 3** | `00:20 – 00:40` | Aplikacja `/` — kliknij `⚡ 12 Sprint`, najedź kolejno na 4 profile, kliknij `🚀 Inny profil — wchodzę w Tech!` (lub `💻 Mat-Inf / Technik Informatyk`) | Ruchy myszą spokojne, bez gwałtownego kręcenia kursorem |
| **Ujęcie 4** | `00:40 – 00:50` | Aplikacja `/deck/` — **powoli przeciągnij** kartę #1 w prawo aż pojawi się stempel `CHCĘ TO!`, puść; pokaż baner `🔗 Dopasowane do Twojego ostatniego wyboru!` i `Tier 2` | Przytrzymaj przeciągnięcie ok. 0,6 s, żeby widz zdążył przeczytać stempel |
| **Ujęcie 5** | `00:50 – 00:58` | Aplikacja `/deck/` — przeciągnij kartę #2 w górę (`🔥 SZTOS 2X!`), puść; pokaż animację `🔥 2X BOOST!`, badge serii `🔥 2x` oraz złotą kartę **Tier 3 Boss Level** | Złota karta Boss Level robi świetne wrażenie w demo! |
| **Ujęcie 6** | `00:58 – 01:04` | Aplikacja `/deck/` — przeciągnij kartę #3 w lewo (`PASS`); pokaż baner `🔄 Zmieniamy klimat — sprawdź inne podejście!` | Dobrze pokazuje, że talia nie jest statyczna |
| **Ujęcie 7** | `01:04 – 01:10` | Przejdź pozostałe karty (używając strzałek klawiatury `→` / `↑` / `←` lub klikając przyciski) aż do automatycznego przekierowania na `/results/` | W montażu przyspiesz ten fragment do **200%–250%** (speed ramp) |
| **Ujęcie 8** | `01:10 – 01:30` | Aplikacja `/results/` — powolny scroll przez Top Match (procent, technologie, darmowe linki) i 2 kierunki Runner-up; krótka przebitka (3 s) na **Slajd 4**; kliknij `⚡ Odpal zadanie AI + Narzędzia Startowe` | Zatrzymaj się na 1 s przed kliknięciem zielonego przycisku CTA |
| **Ujęcie 9** | `01:30 – 01:42` | Aplikacja `/major/.../exercise/` — pokaż status AI u góry, baner `🌱`, **Krok 1 (20-sekundowa ściągawka)** i **Mini-słowniczek** | Powolny, płynny scroll |
| **Ujęcie 10** | `01:42 – 01:58` | **Krok 2 (Lab Challenge)** — kliknij `🔍 Przetłumacz ten zapis linijka po linijce na ludzki`, potem `💡 Pokaż podpowiedź`, a potem `🧩 Wytłumacz jeszcze prościej` (ELI5) | Poczekaj aż pojawi się niebieska ramka ELI5 |
| **Ujęcie 11** | `01:58 – 02:10` | Kliknij poprawną odpowiedź (`+50 XP` + zielony feedback + sekcja `📖 Krok po kroku`); wpisz w pole AI Mentora przykładowe pytanie i kliknij `Wyślij` | Przykładowy prompt do wpisania: *„A czy na pierwszym roku na PB zaczynamy od totalnych podstaw?”* lub *„Co gdybyśmy dodali tu mnożnik x2 za serię?”* |
| **Ujęcie 12** | `02:10 – 02:23` | Przewiń w dół: kliknij `🚀 Biorę ten projekt! (+100 XP)` (pokaż wzrost licznika `🔥` i `+100 XP`), przewiń przez darmowe narzędzia i koła naukowe PB | Zwróć uwagę na aktualizację dolnego paska motywacyjnego |
| **Ujęcie 13** | `02:23 – 02:30` | Kliknij `🎓 Kierunki` w nagłówku → kliknij filtry `WI`, `WE`, `WM` → kliknij `🇵🇱 PL → EN` (pokaż natychmiastowe przełączenie języka) | Szybki, konkretny pokaz kompletności aplikacji |
| **Ujęcie 14** | `02:30 – 02:45` | `slajdy.html` — **Slajd 5** (Architektura i `./run.sh --lan`) → **Slajd 6** (Plansza końcowa) | Muzyka w tle lekko podgłośniona przez ostatnie 3 s (fade out) |

---

## 3. Checklista jakości przed eksportem końcowym

- [ ] **Brak wrażliwych danych na ekranie** — ukryj zakładki przeglądarki (`Ctrl+Shift+B`), powiadomienia systemowe (tryb „Nie przeszkadzać”) i klucz `GEMINI_API_KEY`.
- [ ] **Czytelność tekstu** — upewnij się, że w oknie nagrywania czcionki w aplikacji są duże i ostre (zoom przeglądarki `110%–125%`).
- [ ] **Czyste audio** — głos lektora znormalizowany do ok. `-14 LUFS` (lub szczyty ok. `-3 dB`), muzyka w tle cichsza o ~20 dB.
- [ ] **Napisy** — zaimportuj gotowy plik `prezentacja/napisy_pl.srt` do programu montażowego lub na YouTube i ewentualnie lekko skoryguj znaczniki czasu pod tempo własnego nagrania.
- [ ] **Eksport** — `MP4 (H.264)`, `1920×1080`, bitrate `8–12 Mbps`, audio `AAC 48 kHz / 192 kbps`.
