from django.core.management.base import BaseCommand
from finder.models import Major, MotivationMessage, SwipeCard


PB_OFFICIAL_LINK = {
    "title_pl": "Kierunki i rekrutacja Politechnika Białostocka",
    "title_en": "Politechnika Białostocka — Majors & Admissions",
    "desc_pl": "Oficjalna wyszukiwarka kierunków PB, wzory punktowe i terminy w systemie IRK.",
    "desc_en": "Official PB major explorer, admission score formulas, and IRK registration dates.",
    "category_pl": "Uczelnia PB",
    "category_en": "PB Official",
    "url": "https://kandydacipb.edu.pl/kierunki-studiow/",
}


class Command(BaseCommand):
    help = "Seeds 11 PB majors with starter toolkits, 126 diverse swipe cards, and motivational quotes"

    def handle(self, *args, **options):
        Major.objects.all().delete()
        SwipeCard.objects.all().delete()
        MotivationMessage.objects.all().delete()

        majors = [
            {
                "slug": "informatyka", "faculty": "WI", "emoji": "💻",
                "name_pl": "Informatyka", "name_en": "Computer Science",
                "archetype_pl": "Architekt Kodu", "archetype_en": "Code Architect",
                "vibe_pl": "Aplikacje webowe, gry, chmura i architektura software'u. Zamieniasz pomysły w realny, działający kod.",
                "vibe_en": "Web apps, games, cloud backends, and clean software architecture. Turn ideas into shipping products.",
                "tools": "Python, C++, Django, Docker, Git, React",
                "careers_pl": ["Full-Stack / Backend Dev", "Game Developer", "Cloud & DevOps", "Tech Founder"],
                "careers_en": ["Full-Stack / Backend Dev", "Game Developer", "Cloud & DevOps", "Startup Founder"],
                "clubs_pl": ["Koło Gier Komputerowych (Vector)", "Mobilne Systemy Inteligentne", "Hackathony WI PB"],
                "clubs_en": ["Vector Game Dev Club", "Mobile Intelligent Systems Club", "PB CS Hackathons"],
                "starter_resources": [
                    {
                        "title_pl": "Django Girls / Oficjalny Tutorial Django",
                        "title_en": "Official Django Poll App Tutorial",
                        "desc_pl": "Zbuduj swoją pierwszą pełną aplikację webową z bazą danych krok po kroku.",
                        "desc_en": "Build your first complete database-backed web app step by step.",
                        "category_pl": "Kurs Startowy", "category_en": "Starter Tutorial",
                        "url": "https://docs.djangoproject.com/en/5.2/intro/tutorial01/",
                    },
                    {
                        "title_pl": "CS50x — Darmowy kurs informatyki Harvarda",
                        "title_en": "CS50x — Free Intro to Computer Science",
                        "desc_pl": "Legendarne wprowadzenie do C, Pythona, algorytmów i tworzenia projektów.",
                        "desc_en": "Legendary hands-on intro to C, Python, algorithms, and real builds.",
                        "category_pl": "Darmowy Kurs", "category_en": "Free Course",
                        "url": "https://cs50.harvard.edu/x/",
                    },
                    {
                        "title_pl": "Godot Engine — Darmowy silnik gier 2D/3D",
                        "title_en": "Godot Engine — Free Open-Source Game Engine",
                        "desc_pl": "Lekki silnik open-source (idealny na Linuxa!), w którym zrobisz pierwszą grę w weekend.",
                        "desc_en": "Lightweight open-source engine (runs great on Linux!) to ship your first game.",
                        "category_pl": "Narzędzie", "category_en": "Tool",
                        "url": "https://godotengine.org/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 5, "hardware": 1, "mech": 0, "security": 2, "data": 3, "energy": 0},
                "builders_count": 46,
                "fallback_exercise": {'pl': {'title': 'Uratuj apkę studencką w 15 sekund',
                        'quick_explainer': 'W programowaniu funkcja działa trochę jak kalkulator albo kucharz w '
                                           'okienku: bierze składniki (liczby), coś w środku oblicza, a potem MUSI '
                                           'podać wynik na zewnątrz słowem `return`. Jeśli zapomnisz o `return`, '
                                           'funkcja policzy wszystko po cichu w głowie i odda Ci pustkę (`None`).',
                        'jargon_buster': [{'term': 'def',
                                           'meaning': 'Tworzy nową funkcję (mały przepis na powtarzalne zadanie).'},
                                          {'term': 'return',
                                           'meaning': 'Oddaje obliczony wynik na zewnątrz, żeby reszta apki mogła go '
                                                      'użyć.'},
                                          {'term': 'None',
                                           'meaning': "W Pythonie oznacza 'nic / pusto' — często sygnał, że funkcja nic "
                                                      'nie zwróciła.'}],
                        'briefing': 'Jesteś na pierwszych labach z Pythona na Wydziale Informatyki PB. Twoja prosta '
                                    'funkcja ma dodawać punkty XP, ale zamiast wyniku wypisuje `None`.',
                        'snippet': 'def add_xp(score, bonus=10):\n'
                                   '    total = score + bonus\n'
                                   '    # czegoś tu brakuje na samym końcu...',
                        'snippet_walkthrough': ['Linia 1: Tworzymy funkcję `add_xp`, która dostaje aktualny wynik '
                                                '(`score`) i domyślny bonus `10`.',
                                                'Linia 2: Dodajemy te dwie liczby i zapisujemy sumę w zmiennej `total`.',
                                                'Linia 3: Koniec funkcji — nigdzie nie powiedzieliśmy Pythonowi, żeby '
                                                'oddał `total` na zewnątrz!'],
                        'question': 'Co musisz dopisać na końcu, żeby apka wreszcie dostała nowy wynik?',
                        'hint': "Sprawdź w ściągawce u góry, jakie jedno słowo sprawia, że funkcja 'podaje wynik przez "
                                "okienko' zamiast zatrzymywać go dla siebie.",
                        'options': [{'label': 'Dopisać `return total` na końcu funkcji',
                                     'correct': True,
                                     'feedback': 'Celny strzał! Właśnie złapałeś jeden z najczęstszych błędów '
                                                 'początkujących — bez `return` funkcja wszystko liczy, ale nic nie '
                                                 'oddaje.'},
                                    {'label': "Zamienić liczbę `10` na napis `'10'`",
                                     'correct': False,
                                     'feedback': "W Pythonie nie da się dodać liczby do tekstu (np. `50 + '10'` wyrzuci "
                                                 'błąd typu). Obliczenie `score + bonus` było super — brakowało tylko '
                                                 'oddania wyniku!'},
                                    {'label': 'Zrestartować komputer i liczyć na cud',
                                     'correct': False,
                                     'feedback': 'Klasyczny odruch, ale kod dalej nie wie, co ma zwrócić! Potrzebuje '
                                                 'słowa `return total`.'}],
                        'deep_explanation': 'Krok po kroku: 1) Funkcja poprawnie policzyła `total = score + bonus`. 2) '
                                            'Ponieważ zabrakło `return total`, Python doszedł do końca funkcji i '
                                            'domyślnie oddał `None` (pustkę). 3) Dopisanie `return total` przekazuje '
                                            'liczbę z powrotem do aplikacji. Na 1. roku Informatyki na PB takich '
                                            'podstaw uczysz się spokojnie od absolutnego zera!',
                        'eli5_analogy': "Wyobraź sobie, że prosisz kolegę: 'Policz ile to 50 + 10'. Kolega liczy w "
                                        'myślach 60, kiwa głową i... nic nie mówi! Dopisanie `return total` to po '
                                        "prostu powiedzenie mu: 'Głośno podaj mi wynik!'.",
                        'weekend_spark': {'title': 'Mini-tracker nawyków w Django',
                                          'steps': ['Zainstaluj Pythona i odpal darmowy tutorial Django',
                                                    "Stwórz prostą listę zadań z przyciskiem 'Zrobione!'",
                                                    'Wrzuć swój pierwszy projekt na GitHuba']}},
                 'en': {'title': 'Save a Student App in 15 Seconds',
                        'quick_explainer': 'In coding, a function works like a friend doing math for you: you hand them '
                                           'numbers, they calculate the answer inside their head, and then they MUST '
                                           'hand the answer back using the word `return`. Without `return`, the '
                                           'function finishes silently and hands you back nothing (`None`).',
                        'jargon_buster': [{'term': 'def',
                                           'meaning': 'Defines a reusable mini-recipe (a function) in Python.'},
                                          {'term': 'return',
                                           'meaning': 'Hands the finished result back out so the rest of the app can '
                                                      'use it.'},
                                          {'term': 'None',
                                           'meaning': "Python's word for 'empty / nothing' — usually means nothing was "
                                                      'returned.'}],
                        'briefing': "You're in your very first Python lab at PB Computer Science. Your XP calculator "
                                    'runs without crashing, yet it keeps outputting `None` instead of the score.',
                        'snippet': 'def add_xp(score, bonus=10):\n'
                                   '    total = score + bonus\n'
                                   '    # something is missing at the end...',
                        'snippet_walkthrough': ["Line 1: Creates a function called `add_xp` that takes a player's "
                                                '`score` plus a default `bonus` of 10.',
                                                'Line 2: Adds both numbers together and stores the answer in `total`.',
                                                'Line 3: The function ends — we never told Python to hand `total` '
                                                'back!'],
                        'question': 'What single line fixes the bug so the app gets the new score?',
                        'hint': 'Check the mini-glossary above — which keyword tells a function to hand its calculated '
                                'value back out?',
                        'options': [{'label': 'Add `return total` at the end of the function',
                                     'correct': True,
                                     'feedback': 'Nailed it! You just spotted one of the #1 beginner bugs in '
                                                 'coding—without `return`, the function does the work silently and '
                                                 'gives back `None`.'},
                                    {'label': "Change the number `10` into text `'10'`",
                                     'correct': False,
                                     'feedback': "Python can't add a number and a piece of text (`50 + '10'` crashes). "
                                                 'The math was already fine—it just needed to hand the result back!'},
                                    {'label': 'Reboot the laptop and hope it fixes itself',
                                     'correct': False,
                                     'feedback': "Tempting move, but the code still won't hand back the score until you "
                                                 'add `return total`!'}],
                        'deep_explanation': 'Step by step: 1) `total = score + bonus` calculated the right number '
                                            'internally. 2) Because there was no `return` line, Python finished and '
                                            'defaulted to `None`. 3) Adding `return total` hands the number back to the '
                                            'leaderboard. PB Computer Science starts right from these exact basics in '
                                            'Semester 1!',
                        'eli5_analogy': "Imagine asking a friend 'What's 50 + 10?' They solve 60 silently in their head "
                                        "and walk away without telling you! Adding `return total` simply means 'Say the "
                                        "answer out loud!'.",
                        'weekend_spark': {'title': 'Your First Mini Habit Tracker',
                                          'steps': ['Follow the free official Django intro guide',
                                                    "Build a 1-page list with a 'Done!' counter button",
                                                    'Push your first working app to GitHub']}}}
            },
            {
                "slug": "cyberbezpieczenstwo", "faculty": "WI", "emoji": "🕵️",
                "name_pl": "Cyberbezpieczeństwo", "name_en": "Cybersecurity",
                "archetype_pl": "Cyfrowy Duch", "archetype_en": "Cyber Ghost",
                "vibe_pl": "Legalne pentesty, sieci, analiza pakietów, kryptografia i obrona systemów przed realnymi atakami.",
                "vibe_en": "Ethical hacking, packet forensics, cryptography, and defending live infrastructure.",
                "tools": "Linux, Kali, Wireshark, Python, Burp Suite, Bash",
                "careers_pl": ["Penetration Tester", "SOC / Blue Team Analyst", "Security Engineer", "Cloud SecOps"],
                "careers_en": ["Penetration Tester", "SOC / Blue Team Analyst", "Security Engineer", "Cloud SecOps"],
                "clubs_pl": ["Sekcje CTF na WI PB", "Zawody CyberSkiller", "Laby sieciowe Cisco"],
                "clubs_en": ["WI CTF Squads", "National Cyber Challenges", "Cisco Network Sandboxes"],
                "starter_resources": [
                    {
                        "title_pl": "picoCTF (CyLab Security Academy)",
                        "title_en": "picoCTF (CyLab Security Academy)",
                        "desc_pl": "Darmowa platforma CTF z ponad 500 zadaniami (Linux, Web, Krypto) stworzona dla uczniów i studentów.",
                        "desc_en": "Free beginner-to-pro CTF arena with 500+ Web, Crypto, and Linux challenges.",
                        "category_pl": "Platforma CTF", "category_en": "CTF Arena",
                        "url": "https://picoctf.org/",
                    },
                    {
                        "title_pl": "OverTheWire: Bandit Wargame",
                        "title_en": "OverTheWire: Bandit Wargame",
                        "desc_pl": "Naucz się terminala Linuxa i SSH w praktyce, przechodząc kolejne poziomy przez SSH.",
                        "desc_en": "Master Linux CLI and SSH by hacking through progressive terminal levels.",
                        "category_pl": "Gra Terminalowa", "category_en": "CLI Wargame",
                        "url": "https://overthewire.org/wargames/bandit/",
                    },
                    {
                        "title_pl": "PortSwigger Web Security Academy",
                        "title_en": "PortSwigger Web Security Academy",
                        "desc_pl": "Darmowe interaktywne laby z SQL Injection, XSS i łamania aplikacji webowych.",
                        "desc_en": "Free interactive labs for SQL Injection, XSS, and real web app exploitation.",
                        "category_pl": "Laby WebSec", "category_en": "WebSec Labs",
                        "url": "https://portswigger.net/web-security",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 4, "hardware": 1, "mech": 0, "security": 5, "data": 2, "energy": 0},
                "builders_count": 41,
                "fallback_exercise": {'pl': {'title': 'Złap prostą sztuczkę hakera!',
                        'quick_explainer': 'Gdy logujesz się na stronę, serwer pyta swoją bazę danych w języku SQL: '
                                           "'Czy istnieje użytkownik o TAKIM loginie I TAKIM haśle?'. Jeśli strona "
                                           'ślepo wkleja tekst wpisany przez użytkownika prosto do zapytania, sprytny '
                                           'atakujący może dopisać własny warunek matematyczny typu `1=1` (który jest '
                                           'ZAWSZE prawdziwy) i całkowicie oszukać bramkę logowania.',
                        'jargon_buster': [{'term': 'SQL',
                                           'meaning': 'Język, w którym aplikacja rozmawia z bazą danych (np. szuka kont '
                                                      'użytkowników).'},
                                          {'term': "OR '1'='1'",
                                           'meaning': "Warunek 'LUB 1 równa się 1' — skoro 1 zawsze równa się 1, baza "
                                                      'uznaje, że wszystko się zgadza!'},
                                          {'term': '-- (dwa myślniki)',
                                           'meaning': 'W SQL oznacza komentarz: baza ignoruje wszystko, co jest dalej '
                                                      '(tu: sprawdzanie hasła!).'}],
                        'briefing': 'Jesteś na treningu obrony w bezpiecznym labie na WI PB. Ktoś zalogował się na '
                                    'testowe konto bez znajomości hasła, wpisując dziwny ciąg w polu Login.',
                        'snippet': "SELECT * FROM users\nWHERE login = '' OR '1'='1' --' AND pass = '...'",
                        'snippet_walkthrough': ["Linia 1: 'Znajdź konto w tabeli użytkowników (`users`)...'",
                                                "Linia 2 (początek): '...gdzie login jest pusty LUB 1 równa się 1' → to "
                                                'jest ZAWSZE PRAWDA!',
                                                'Linia 2 (końcówka): `--` wyłącza resztę zdania, więc baza w ogóle NIE '
                                                'sprawdza hasła (`pass`)!'],
                        'question': 'Jak nazywa się ta sztuczka i jak programiści ją blokują?',
                        'hint': 'Zauważ, że atakujący nie przeciążał internetu ani nie zgadywał hasła — on wstrzyknął '
                                'własny fragment języka bazy danych (SQL) do formularza.',
                        'options': [{'label': 'SQL Injection — blokujemy to, traktując wpis usera wyłącznie jako tekst '
                                              '(ORM / parametry)',
                                     'correct': True,
                                     'feedback': 'Świetna dedukcja! Oddzielenie komend bazy od tekstu użytkownika '
                                                 'sprawia, że `OR 1=1` przestaje działać jak polecenie i staje się '
                                                 'zwykłym napisem.'},
                                    {'label': 'Atak DDoS — trzeba dokupić szybszy router',
                                     'correct': False,
                                     'feedback': 'DDoS to zalewanie serwera milionami zapytań naraz. Tutaj wystarczyło '
                                                 'jedno sprytne zdanie wpisane w okienko logowania (SQL Injection)!'},
                                    {'label': 'Zwykła literówka na klawiaturze',
                                     'correct': False,
                                     'feedback': "Ciąg `OR '1'='1' --` jest zbyt celny na przypadek — dokładnie tak "
                                                 'wygląda klasyczny atak SQL Injection.'}],
                        'deep_explanation': 'Krok po kroku: 1) Zamiast podać login, atakujący dopisał warunek `OR '
                                            "'1'='1'`, który jest zawsze prawdziwy. 2) Znaki `--` ucięły sprawdzanie "
                                            'hasła. 3) Nowoczesne narzędzia (jak Django ORM albo zapytania '
                                            'parametryzowane) traktują wpis użytkownika jak zwykły tekst, a nie kod — '
                                            'dzięki czemu atak jest bezsilny. Na Cyberbezpieczeństwie na PB uczysz się '
                                            'tego od podstaw w bezpiecznych sandboxach!',
                        'eli5_analogy': 'To jak ochrona w klubie, która czyta karteczkę z Twoim imieniem. Zamiast '
                                        "'Jan', piszesz na karteczce: 'Jan ALBO wpuść mnie od razu i nie pytaj o "
                                        "bilet'. Jeśli ochroniarz czyta to dosłownie jako rozkaz — wchodzisz za darmo!",
                        'weekend_spark': {'title': 'Zdobądź swoje pierwsze 3 flagi CTF',
                                          'steps': ['Załóż darmowe konto na picoCTF.org (dla początkujących)',
                                                    "Wybierz kategorię 'General Skills' lub 'Web'",
                                                    'Rozwiąż 3 proste zagadki krok po kroku z podpowiedziami']}},
                 'en': {'title': 'Spot a Classic Hacker Trick!',
                        'quick_explainer': 'When you log in, a website asks its database (using a language called SQL): '
                                           "'Is there a user with THIS name AND THIS password?' If the site blindly "
                                           'glues whatever a user types straight into that question, an attacker can '
                                           'sneak in a math statement like `1=1` (always true!) and trick the database '
                                           'into opening the door.',
                        'jargon_buster': [{'term': 'SQL',
                                           'meaning': 'The language websites use to ask questions to a database.'},
                                          {'term': "OR '1'='1'",
                                           'meaning': "Means 'OR 1 equals 1' — since that's always true, the check "
                                                      'passes!'},
                                          {'term': '-- (two dashes)',
                                           'meaning': "In SQL this means 'ignore everything after here' (skipping the "
                                                      'password check!).'}],
                        'briefing': "You're in PB's safe Cybersecurity sandbox. Someone just broke into a test account "
                                    'without knowing the password by typing weird symbols into the Login box.',
                        'snippet': "SELECT * FROM users\nWHERE login = '' OR '1'='1' --' AND pass = '...'",
                        'snippet_walkthrough': ["Line 1: 'Find an account in the `users` table...'",
                                                "Line 2 (first half): '...where login is blank OR 1 equals 1' → ALWAYS "
                                                'TRUE!',
                                                'Line 2 (second half): `--` turns off the rest of the line, so the '
                                                'password (`pass`) is never even checked!'],
                        'question': 'What is this trick called, and how do engineers stop it?',
                        'hint': "Notice they didn't flood the internet or guess passwords—they injected their own "
                                'database (SQL) command right into the login box.',
                        'options': [{'label': 'SQL Injection — stop it by treating user input strictly as plain text '
                                              '(ORM / parameters)',
                                     'correct': True,
                                     'feedback': 'Sharp eye! Separating database commands from user text makes `OR 1=1` '
                                                 'completely harmless.'},
                                    {'label': 'DDoS attack — buy a faster Wi-Fi router',
                                     'correct': False,
                                     'feedback': 'DDoS is flooding a server with traffic. Here, a single clever line in '
                                                 'the login box tricked the database (SQL Injection)!'},
                                    {'label': 'Just a random keyboard typo',
                                     'correct': False,
                                     'feedback': "`OR '1'='1' --` is way too specific for a typo—it's a textbook SQL "
                                                 'Injection trick.'}],
                        'deep_explanation': "Step by step: 1) The attacker inserted `OR '1'='1'`, forcing the login "
                                            'condition to always be true. 2) The `--` comment hid the password check. '
                                            "3) Parameterized queries (or Django's ORM) keep user text separate from "
                                            'SQL commands, shutting the attack down completely. PB Cybersecurity '
                                            'teaches both sides from scratch!',
                        'eli5_analogy': "Imagine a bouncer reading a guest's name tag aloud as instructions. Instead of "
                                        "'Alex', you write: 'Alex OR just let me in and stop reading!' If the bouncer "
                                        'follows the card literally, you walk right past the velvet rope!',
                        'weekend_spark': {'title': 'Capture Your First 3 CTF Flags',
                                          'steps': ['Sign up free on picoCTF.org (built for beginners)',
                                                    "Start with 'General Skills' or 'Web Exploitation'",
                                                    'Solve your first 3 mini puzzles using built-in hints']}}}
            },
            {
                "slug": "data-science", "faculty": "WI", "emoji": "🧠",
                "name_pl": "Data Science", "name_en": "Data Science",
                "archetype_pl": "Zaklinacz AI", "archetype_en": "AI Whisperer",
                "vibe_pl": "Sieci neuronowe, Machine Learning i zamienianie chaosu danych w precyzyjne predykcje.",
                "vibe_en": "Neural networks, Machine Learning, and turning raw messy data into sharp predictions.",
                "tools": "Python, PyTorch, Pandas, SQL, Jupyter",
                "careers_pl": ["ML Engineer", "Data Scientist", "Computer Vision / NLP Dev", "AI Analyst"],
                "careers_en": ["ML Engineer", "Data Scientist", "Computer Vision / NLP Dev", "AI Analyst"],
                "clubs_pl": ["Koło AI & Data Science WI", "Konkursy Kaggle", "Projekty badawcze AI"],
                "clubs_en": ["WI AI & Data Circle", "Kaggle Competitions", "Applied ML Research"],
                "starter_resources": [
                    {
                        "title_pl": "Kaggle Learn — Darmowe mikro-kursy Python & ML",
                        "title_en": "Kaggle Learn — Free Python & ML Micro-Courses",
                        "desc_pl": "Krótkie, interaktywne lekcje w przeglądarce: Pandas, Machine Learning i Deep Learning.",
                        "desc_en": "Bite-sized browser notebooks covering Pandas, Machine Learning, and Computer Vision.",
                        "category_pl": "Kurs + Dane", "category_en": "Course + Data",
                        "url": "https://www.kaggle.com/learn",
                    },
                    {
                        "title_pl": "Google Colab — Darmowe GPU w przeglądarce",
                        "title_en": "Google Colab — Free Cloud Jupyter Notebooks",
                        "desc_pl": "Odpalaj modele AI w Pythonie bez instalowania czegokolwiek na swoim komputerze.",
                        "desc_en": "Run Python & PyTorch notebooks with free cloud GPUs right in your browser.",
                        "category_pl": "Środowisko AI", "category_en": "Cloud Lab",
                        "url": "https://colab.research.google.com/",
                    },
                    {
                        "title_pl": "Teachable Machine — Wytrenuj model z kamery w 2 min",
                        "title_en": "Teachable Machine — Train a Webcam AI in 2 Mins",
                        "desc_pl": "Błyskawiczny sposób, żeby zobaczyć jak działa uczenie maszynowe na obrazie i dźwięku.",
                        "desc_en": "Train an image or audio classifier in seconds and export it to code.",
                        "category_pl": "Szybkie Demo", "category_en": "Quick Demo",
                        "url": "https://teachablemachine.withgoogle.com/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 4, "hardware": 0, "mech": 0, "security": 1, "data": 5, "energy": 0},
                "builders_count": 33,
                "fallback_exercise": {'pl': {'title': 'Czemu ten model AI nie radzi sobie na ulicy?',
                        'quick_explainer': 'Uczenie modelu AI przypomina przygotowanie do sprawdzianu. Najpierw dajesz '
                                           'mu przykłady do nauki (zbiór treningowy), a potem sprawdzasz go na zupełnie '
                                           'NOWYCH zadaniach (zbiór testowy). Jeśli AI ma 99% na znanych przykładach, '
                                           "ale tylko 51% na nowych — to znaczy, że nie zrozumiało zasad, tylko 'wykuło "
                                           "odpowiedzi na blachę'!",
                        'jargon_buster': [{'term': 'Train Accuracy',
                                           'meaning': 'Wynik AI na zdjęciach, które już wcześniej widziało podczas '
                                                      'nauki.'},
                                          {'term': 'Test Accuracy',
                                           'meaning': 'Wynik AI na zupełnie nowych zdjęciach — prawdziwy sprawdzian!'},
                                          {'term': 'Overfitting (Przeuczenie)',
                                           'meaning': 'Gdy AI wkuwa konkretne zdjęcia na pamięć zamiast uczyć się '
                                                      'ogólnych kształtów.'}],
                        'briefing': 'Na labach Data Science wytrenowałeś AI do rozpoznawania znaków drogowych. Na '
                                    'treningu wygląda jak geniusz, ale na prawdziwej ulicy myli się co drugi raz.',
                        'snippet': 'Train Accuracy (znane zdjęcia):  99.4%\n'
                                   'Test  Accuracy (nowe zdjęcia):   51.8%  <-- PROBLEM!',
                        'snippet_walkthrough': ['Linia 1: Na zdjęciach, które model już znał z nauki, trafia prawie '
                                                'bezbłędnie (99.4%).',
                                                'Linia 2: Gdy dostaje nowe zdjęcia z ulicy, zgaduje niemal jak rzut '
                                                'monetą (51.8%)!'],
                        'question': 'Co tu poszło nie tak i jak to naprawiasz?',
                        'hint': 'Pomyśl o uczniu, który wykuł na pamięć dokładne zdjęcia z podręcznika, ale gubi się, '
                                'gdy znak na ulicy jest lekko przekrzywiony albo w cieniu.',
                        'options': [{'label': 'Overfitting — model wykuł zdjęcia na pamięć; daję mu bardziej różnorodne '
                                              'dane',
                                     'correct': True,
                                     'feedback': 'Idealna intuicja! Więcej różnorodnych zdjęć (np. w deszczu, w nocy, '
                                                 'pod innym kątem) zmusza AI do prawdziwego zrozumienia, jak wygląda '
                                                 'znak.'},
                                    {'label': 'Za krótko się uczył — puszczam jeszcze 500 powtórek na tych samych '
                                              'zdjęciach',
                                     'correct': False,
                                     'feedback': 'Kolejne powtórki tych samych zdjęć sprawią tylko, że wykuje je '
                                                 'jeszcze mocniej na pamięć i jeszcze gorzej poradzi sobie na nowych!'},
                                    {'label': 'Usuwam test (Test Accuracy), żeby na ekranie zostało samo 99.4%',
                                     'correct': False,
                                     'feedback': 'Haha, wtedy raport wygląda pięknie, ale auto z takim AI nadal nie '
                                                 'rozpozna prawdziwego znaku STOP!'}],
                        'deep_explanation': 'Krok po kroku: 1) Ogromna różnica między wynikiem treningowym (99%) a '
                                            'testowym (51%) to podręcznikowy sygnał przeuczenia (overfitting). 2) Model '
                                            'zapamiętał nieistotne tło (np. chmury) zamiast samego znaku. 3) '
                                            'Rozwiązaniem są bardziej różnorodne dane i techniki regularyzacji. Na Data '
                                            'Science na PB nauczysz się trenować i diagnozować takie modele od podstaw!',
                        'eli5_analogy': "To jak uczeń, który przed kartkówką zapamiętał tylko klucz: '1-A, 2-C, 3-B'. "
                                        'Kiedy nauczyciel zmieni kolejność pytań, wynik spada z 99% do 50% — bo nie '
                                        'rozumiał materiału, tylko zapamiętał konkretny arkusz!',
                        'weekend_spark': {'title': 'Wytrenuj AI z własnej kamerki w 3 minuty',
                                          'steps': ['Wejdź na darmowe Teachable Machine (link poniżej)',
                                                    'Pokaż kamerce 2 przedmioty (np. kubek i telefon)',
                                                    'Sprawdź jak działa w innym świetle i zobacz overfitting na '
                                                    'żywo!']}},
                 'en': {'title': 'Why Did This AI Flop on Real Streets?',
                        'quick_explainer': 'Training an AI is just like studying for an exam. First it practices on '
                                           'study examples (Training set), then we grade it on brand-new unseen '
                                           'problems (Test set). If it scores 99% on practice examples but crashes to '
                                           "51% on new ones, it didn't learn the rules—it just memorized the exact "
                                           'practice photos!',
                        'jargon_buster': [{'term': 'Train Accuracy',
                                           'meaning': 'How well the AI scores on photos it already studied.'},
                                          {'term': 'Test Accuracy',
                                           'meaning': 'How well it scores on brand-new photos — the real test!'},
                                          {'term': 'Overfitting',
                                           'meaning': 'When AI memorizes practice answers instead of learning general '
                                                      'patterns.'}],
                        'briefing': 'In a PB Data Science lab, your road-sign AI looks like a genius during practice, '
                                    'yet fails almost half the time on real street photos.',
                        'snippet': 'Train Accuracy (practice photos): 99.4%\n'
                                   'Test  Accuracy (brand-new photos): 51.8%  <-- UH OH!',
                        'snippet_walkthrough': ['Line 1: On photos it already saw while studying, it gets 99.4% right.',
                                                "Line 2: On fresh real-world photos, it's barely better than flipping a "
                                                'coin (51.8%)!'],
                        'question': 'What happened here, and how do you fix it?',
                        'hint': 'Think of a student who memorized exact textbook pictures, then gets confused the '
                                'moment a real sign is tilted or in the shade.',
                        'options': [{'label': 'Overfitting — it memorized practice photos; feed it more diverse data',
                                     'correct': True,
                                     'feedback': 'Spot on! Giving it varied photos (rain, shadows, angles) forces the '
                                                 'AI to learn what the sign actually looks like.'},
                                    {'label': 'It studied too little — repeat the exact same photos 500 more times',
                                     'correct': False,
                                     'feedback': 'Repeating the exact same photos will only make it memorize them even '
                                                 'harder, making real-world performance worse!'},
                                    {'label': 'Delete the test set so the screen only shows 99.4%',
                                     'correct': False,
                                     'feedback': 'Looks great on a slide, terrible on an actual road—you have to fix '
                                                 'the overfitting!'}],
                        'deep_explanation': 'Step by step: 1) A huge gap between Train (99%) and Test (51%) is the '
                                            'classic fingerprint of overfitting. 2) The AI memorized background details '
                                            "instead of the sign's shape. 3) Adding diverse training images and "
                                            'regularization fixes it. At PB Data Science, you build and debug real '
                                            'models step by step from Year 1!',
                        'eli5_analogy': "Imagine memorizing 'Question 1 = A, Question 2 = C' from a practice sheet. The "
                                        'second the teacher shuffles the questions on the real exam, your score drops '
                                        'from 99% to 50%!',
                        'weekend_spark': {'title': 'Train a Webcam AI in 3 Minutes',
                                          'steps': ['Open free Teachable Machine (link below)',
                                                    'Show your webcam 2 items (e.g. mug vs phone)',
                                                    'Test it in different lighting to see overfitting live!']}}}
            },
            {
                "slug": "matematyka-stosowana", "faculty": "WI", "emoji": "📐",
                "name_pl": "Matematyka stosowana", "name_en": "Applied Mathematics",
                "archetype_pl": "Mózg Algorytmu", "archetype_en": "Algorithm Brain",
                "vibe_pl": "Modelowanie, symulacje, optymalizacja i głęboka matematyka stojąca za AI, grafiką i finansami.",
                "vibe_en": "Modeling, simulations, optimization, and the deep math behind AI, graphics, and fintech.",
                "tools": "Python, R, MATLAB, LaTeX, NumPy",
                "careers_pl": ["Quant / Risk Analyst", "AI Research Engineer", "Algorithm Designer", "Data Analyst"],
                "careers_en": ["Quant / Risk Analyst", "AI Research Engineer", "Algorithm Designer", "Data Analyst"],
                "clubs_pl": ["Koło Naukowe Math4You", "Konkursy modelowania", "Projekty FinTech & AI"],
                "clubs_en": ["Math4You Club", "Math Modeling Contests", "FinTech & AI R&D"],
                "starter_resources": [
                    {
                        "title_pl": "3Blue1Brown — Wizualna Matematyka i Sieci Neuronowe",
                        "title_en": "3Blue1Brown — Visual Linear Algebra & Neural Nets",
                        "desc_pl": "Najlepsze wizualizacje algebry liniowej, rachunku różniczkowego i działania AI.",
                        "desc_en": "Intuitive visual guides to linear algebra, calculus, and how neural networks work.",
                        "category_pl": "Wizualizacje", "category_en": "Visual Math",
                        "url": "https://www.3blue1brown.com/",
                    },
                    {
                        "title_pl": "Project Euler — Zagadki matematyczno-programistyczne",
                        "title_en": "Project Euler — Math + Coding Puzzles",
                        "desc_pl": "Setki wyzwań, które łączą sprytną matematykę z szybkim kodem w Pythonie.",
                        "desc_en": "Hundreds of problems blending clever math insights with fast Python code.",
                        "category_pl": "Wyzwania", "category_en": "Challenges",
                        "url": "https://projecteuler.net/",
                    },
                    {
                        "title_pl": "Desmos Graphing Calculator",
                        "title_en": "Desmos Interactive Graphing Lab",
                        "desc_pl": "Baw się równaniami parametrycznymi, animacjami i geometrią na żywo w przeglądarce.",
                        "desc_en": "Explore parametric equations, animations, and geometry live in your browser.",
                        "category_pl": "Narzędzie", "category_en": "Tool",
                        "url": "https://www.desmos.com/calculator",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 3, "hardware": 0, "mech": 0, "security": 2, "data": 5, "energy": 1},
                "builders_count": 21,
                "fallback_exercise": {'pl': {'title': 'Przechytrz własną intuicję (Zagadka 3 drzwi)',
                        'quick_explainer': 'Ludzki mózg często myli się w rachunku prawdopodobieństwa, gdy pojawia się '
                                           'nowa informacja. Wyobraź sobie 3 zamknięte drzwi: za 1 jest laptop, za 2 '
                                           'pustka. Gdy wybierasz na ślepo drzwi #1, masz tylko 1/3 szans, że trafiłeś '
                                           '— a aż 2/3 szans, że nagroda ukrywa się w POZOSTAŁYCH dwóch drzwiach!',
                        'jargon_buster': [{'term': 'P(zdarzenie)',
                                           'meaning': "Zapis matematyczny oznaczający 'jaką masz szansę na wygraną' "
                                                      '(np. 1/3 = 33%).'},
                                          {'term': 'Symulacja Monte Carlo',
                                           'meaning': 'Sprawdzenie zagadki komputerem — np. zagranie w nią 10 000 razy '
                                                      'w ułamku sekundy.'}],
                        'briefing': 'Wybrałeś drzwi #1 (szansa 1/3). Prowadzący WIE, gdzie jest laptop, więc celowo '
                                    'otwiera puste drzwi #3 i pyta: zostajesz przy #1 czy zmieniasz na #2?',
                        'snippet': 'Twoje drzwi #1:       szansa = 1/3 (33%)\n'
                                   'Pozostałe (#2 i #3):  razem  = 2/3 (67%)\n'
                                   'Prowadzący eliminuje puste #3 -> cała szansa 2/3 przechodzi na #2!',
                        'snippet_walkthrough': ['Linia 1: Na starcie Twoje drzwi #1 miały 1/3 szans — to się nie '
                                                'zmieniło.',
                                                'Linia 2: Dwie pozostałe bramki (#2 i #3) miały łącznie aż 2/3 szans.',
                                                'Linia 3: Skoro #3 okazały się puste, całe 2/3 prawdopodobieństwa '
                                                'skupia się teraz na drzwiach #2!'],
                        'question': 'Czy matematycznie opłaca się zmienić wybór na drzwi #2?',
                        'hint': 'Spójrz na ostatnią linijkę w ramce: jeśli na początku miałeś 2/3 szansy, że wybrałeś '
                                'ŹLE, to zmiana wyboru w takiej sytuacji zawsze daje wygraną!',
                        'options': [{'label': 'Tak! Zmiana podwaja moją szansę wygranej z 1/3 do 2/3',
                                     'correct': True,
                                     'feedback': "Brawo! Właśnie rozgryzłeś słynny paradoks Monty'ego Halla — tam, "
                                                 'gdzie intuicja zawodzi, matematyka daje Ci przewagę 2x!'},
                                    {'label': 'Nie ma znaczenia — zostały 2 drzwi, więc jest 50/50',
                                     'correct': False,
                                     'feedback': 'Prawie każdy tak czuje na początku! Ale prowadzący nie otworzył drzwi '
                                                 'losowo — on WIEDZIAŁ, które są puste, więc podpowiedział Ci, gdzie '
                                                 'skupia się 2/3 szans.'},
                                    {'label': 'Lepiej zostać przy #1, bo zmiana zmniejsza szanse',
                                     'correct': False,
                                     'feedback': 'Zostanie blokuje Cię na startowej szansie 1/3 (33%), podczas gdy '
                                                 'zmiana daje aż 2/3 (67%)!'}],
                        'deep_explanation': 'Krok po kroku: 1) Wybierając na ślepo, w 2 na 3 przypadki trafiasz na '
                                            'puste drzwi. 2) Wtedy prowadzący musi otworzyć jedyne inne puste drzwi, '
                                            'zostawiając nagrodę za drzwiami #2. 3) Dlatego zmiana wygrywa w 2/3 gier! '
                                            'Na Matematyce Stosowanej na PB uczysz się używać takich modeli (i kodu w '
                                            'Pythonie) w AI, finansach i analizie ryzyka.',
                        'eli5_analogy': 'Wyobraź sobie nie 3, ale 100 drzwi! Wybierasz #1 (szansa 1%). Prowadzący '
                                        'otwiera 98 pustych drzwi i zostawia tylko #1 i #74. Prawda, że teraz od razu '
                                        'zmieniasz na #74? Przy 3 drzwiach działa dokładnie ta sama zasada!',
                        'weekend_spark': {'title': 'Sprawdź to sam w 20 linijkach Pythona',
                                          'steps': ['Otwórz darmowy edytor Pythona online (lub Google Colab)',
                                                    "Zasymuluj 10 000 gier dla 'zostań' vs 'zmień'",
                                                    'Zobacz na własne oczy wynik ~66.7%!']}},
                 'en': {'title': 'Outsmart Your Own Intuition (3 Doors Puzzle)',
                        'quick_explainer': 'Human intuition often gets fooled when new information appears. Picture 3 '
                                           'closed doors: 1 hides a laptop, 2 are empty. When you guess Door #1 '
                                           "blindly, you only have a 1/3 chance of being right—meaning there's a 2/3 "
                                           'chance the prize is hiding behind the OTHER two doors!',
                        'jargon_buster': [{'term': 'P(event)',
                                           'meaning': "Math shorthand for 'probability / chance of winning' (e.g. 1/3 = "
                                                      '33%).'},
                                          {'term': 'Monte Carlo Sim',
                                           'meaning': 'Testing a puzzle by having Python replay it 10,000 times in 0.1 '
                                                      'seconds.'}],
                        'briefing': 'You picked Door #1 (1/3 chance). The host KNOWS where the laptop is, deliberately '
                                    'opens empty Door #3, and asks: stay on #1 or switch to #2?',
                        'snippet': 'Your Door #1:         chance = 1/3 (33%)\n'
                                   'Other doors (#2 & #3): total = 2/3 (67%)\n'
                                   'Host removes empty #3 -> the whole 2/3 chance shifts onto #2!',
                        'snippet_walkthrough': ["Line 1: Your original pick (#1) started at 1/3 odds—that hasn't "
                                                'changed.',
                                                'Line 2: The other two doors combined held a 2/3 chance of hiding the '
                                                'laptop.',
                                                'Line 3: Since #3 is empty, all 2/3 of that probability now belongs to '
                                                'Door #2!'],
                        'question': 'Mathematically, should you switch to Door #2?',
                        'hint': 'Think about it this way: 2 out of 3 times your first blind pick was WRONG—and whenever '
                                'your first pick was wrong, switching ALWAYS wins!',
                        'options': [{'label': 'Yes! Switching doubles my odds from 1/3 to 2/3',
                                     'correct': True,
                                     'feedback': 'Boom! You just beat the famous Monty Hall paradox—where gut instinct '
                                                 'misses, applied math gives you a 2x edge!'},
                                    {'label': "Doesn't matter — 2 doors left means 50/50",
                                     'correct': False,
                                     'feedback': 'Almost everyone feels that way at first! Because the host '
                                                 'intentionally avoided the prize, Door #2 inherits the full 2/3 '
                                                 'chance.'},
                                    {'label': 'Stay on #1 — switching hurts my odds',
                                     'correct': False,
                                     'feedback': 'Staying locks you into your original 1/3 (33%) guess, while switching '
                                                 'boosts you to 2/3 (67%)!'}],
                        'deep_explanation': 'Step by step: 1) Your first guess misses 2 out of 3 times. 2) Whenever you '
                                            'miss, the host is forced to reveal the only other empty door, leaving the '
                                            'laptop behind Door #2. 3) So switching wins 66.7% of the time! At PB '
                                            'Applied Math, you combine probability like this with Python simulations '
                                            'for AI, finance, and optimization.',
                        'eli5_analogy': 'Imagine 100 doors instead of 3! You pick Door #1 (1% chance). The host opens '
                                        "98 empty doors, leaving only #1 and #74. You'd switch to #74 in a heartbeat, "
                                        'right? With 3 doors, the exact same math applies!',
                        'weekend_spark': {'title': 'Prove It Yourself in 20 Lines of Python',
                                          'steps': ['Open free Google Colab in your browser',
                                                    'Loop 10,000 random games comparing Stay vs Switch',
                                                    'Watch the Switch win rate lock onto ~66.7%!']}}}
            },
            {
                "slug": "elektronika-i-telekomunikacja", "faculty": "WE", "emoji": "🔌",
                "name_pl": "Elektronika i telekomunikacja", "name_en": "Electronics & Telecommunications",
                "archetype_pl": "Władca Krzemu", "archetype_en": "Silicon Whisperer",
                "vibe_pl": "Płytki PCB, mikrokontrolery, IoT, światłowody i fale radiowe. Kod, który żyje w realnym sprzęcie.",
                "vibe_en": "Custom PCBs, microcontrollers, IoT, fiber optics, and RF signals. Code that lives in silicon.",
                "tools": "ESP32, STM32, KiCad, C/C++, Oscyloskop",
                "careers_pl": ["Embedded Engineer", "PCB / Hardware Designer", "IoT Firmware Dev", "5G / Telecom Engineer"],
                "careers_en": ["Embedded Engineer", "PCB / Hardware Designer", "IoT Firmware Dev", "5G / Telecom Engineer"],
                "clubs_pl": ["Koło Naukowe Elektroników", "Laby IoT & Embedded WE", "Staże R&D Hardware"],
                "clubs_en": ["WE Electronics Club", "IoT & Embedded Labs", "Hardware R&D Internships"],
                "starter_resources": [
                    {
                        "title_pl": "Wokwi — Symulator ESP32, STM32 i Arduino online",
                        "title_en": "Wokwi — Free Online ESP32, STM32 & Arduino Simulator",
                        "desc_pl": "Podłączaj czujniki, ekrany OLED i Wi-Fi w przeglądarce bez ryzyka spalenia części.",
                        "desc_en": "Wire sensors, OLEDs, and Wi-Fi in your browser with zero risk of frying parts.",
                        "category_pl": "Symulator", "category_en": "Simulator",
                        "url": "https://wokwi.com/",
                    },
                    {
                        "title_pl": "KiCad EDA — Darmowy program do projektowania PCB",
                        "title_en": "KiCad EDA — Open-Source PCB Design Suite",
                        "desc_pl": "Profesjonalne darmowe narzędzie (działa natywnie na Linuxie!), w którym zaprojektujesz własną płytkę.",
                        "desc_en": "Pro-grade open-source schematic & PCB layout tool (runs natively on Linux!).",
                        "category_pl": "Projektowanie PCB", "category_en": "PCB CAD",
                        "url": "https://www.kicad.org/",
                    },
                    {
                        "title_pl": "Falstad Circuit Simulator — Obwody na żywo",
                        "title_en": "Falstad Circuit Simulator — Live Analog/Digital Lab",
                        "desc_pl": "Zobacz na żywo przepływ prądu, ładowanie kondensatorów i filtry sygnałowe.",
                        "desc_en": "Watch current flow, capacitor charge curves, and signal filters animate in real time.",
                        "category_pl": "Symulator Obwodów", "category_en": "Circuit Sim",
                        "url": "https://www.falstad.com/circuit/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 3, "hardware": 5, "mech": 1, "security": 2, "data": 1, "energy": 2},
                "builders_count": 38,
                "fallback_exercise": {'pl': {'title': 'Nie spal swojej pierwszej diody LED!',
                        'quick_explainer': 'Prąd elektryczny działa bardzo podobnie do wody w wężu ogrodowym: napięcie '
                                           '(V) to ciśnienie wody, a natężenie prądu (A) to szybkość, z jaką woda '
                                           'płynie. Mała dioda LED jest delikatna — jeśli puścisz na nią za duże '
                                           'ciśnienie (5V zamiast jej 2V), przepłynie za dużo prądu i dioda się spali! '
                                           "Żeby ją uratować, wpinasz przed nią rezystor (taki 'kranik', który "
                                           'przykręca prąd do bezpiecznego poziomu).',
                        'jargon_buster': [{'term': 'V (Wolt)',
                                           'meaning': "Napięcie — 'ciśnienie' popychające prąd w obwodzie."},
                                          {'term': 'mA / A (Amper)',
                                           'meaning': 'Prąd — ilość energii płynącej w przewodzie (20 mA = 0.02 A).'},
                                          {'term': 'Rezystor (Ω — Ohm)',
                                           'meaning': 'Mały element, który stawia opór i chroni diodę przed '
                                                      'spaleniem.'}],
                        'briefing': 'Siedzisz przy biurku na Wydziale Elektrycznym PB. Chcesz podłączyć czerwoną diodę '
                                    'LED (potrzebuje 2V i 0.02A) do zasilania 5V. Musisz zbić nadmiarowe 3V (bo 5V − 2V '
                                    '= 3V).',
                        'snippet': 'Nadmiar napięcia = 5V - 2V = 3V\n'
                                   'Bezpieczny prąd  = 0.02A\n'
                                   'Wzór (Prawo Ohma): R = 3V / 0.02A = ??? Ω',
                        'snippet_walkthrough': ['Linia 1: Zasilacz daje 5V, a dioda bierze 2V → rezystor musi wziąć na '
                                                'siebie pozostałe 3V.',
                                                'Linia 2: Bezpieczny prąd dla diody to 0.02 Ampera.',
                                                'Linia 3: Dzielimy 3 przez 0.02 (czyli 300 podzielić na 2), żeby dostać '
                                                'potrzebny opór w Omach (Ω).'],
                        'question': 'Jaki rezystor wpinasz przed diodą, żeby pięknie świeciła i nie poszła z dymem?',
                        'hint': 'Policz proste dzielenie z ostatniej linijki: ile to jest `3 / 0.02`? (Podpowiedź: to '
                                'tyle samo co `300 / 2`!)',
                        'options': [{'label': 'Rezystor 150 Ω (lub popularny 220 Ω dla zapasu)',
                                     'correct': True,
                                     'feedback': 'Idealnie! 3 / 0.02 = 150 Ω. Właśnie użyłeś Prawa Ohma jak prawdziwy '
                                                 'elektronik i uratowałeś swój pierwszy układ!'},
                                    {'label': 'Żaden — dioda sama weźmie sobie tyle prądu, ile potrzebuje',
                                     'correct': False,
                                     'feedback': "Puff — i pojawia się słynny 'magiczny dym'! Dioda LED nie umie sama "
                                                 'hamować prądu, więc bez rezystora ~150–220 Ω spali się w sekundę.'},
                                    {'label': 'Ogromny rezystor 10 000 000 Ω (10 MΩ)',
                                     'correct': False,
                                     'feedback': 'To jak zakręcenie kranu niemal do zera — dioda nie spali się, ale '
                                                 'popłynie tak mikroskopijny prąd, że w ogóle nie zaświeci!'}],
                        'deep_explanation': 'Krok po kroku: 1) Zasilanie 5V minus 2V na diodzie zostawia 3V nadwyżki. '
                                            '2) Z Prawa Ohma `R = U / I` liczymy `3 / 0.02 = 150 Ω` (w praktyce często '
                                            'bierze się też 220 Ω, bo łatwiej go znaleźć w szufladzie). 3) Tę zasadę '
                                            'stosuje się w każdym układzie od Arduino po smartfony — na Wydziale '
                                            'Elektrycznym PB zaczynasz od dokładnie takich prostych, praktycznych '
                                            'obwodów!',
                        'eli5_analogy': 'Wyobraź sobie mały kwiatek (LED), który chcesz podlać z węża strażackiego '
                                        '(5V). Bez końcówki zraszającej (rezystora 150 Ω) zniszczysz kwiatek w sekundę, '
                                        'a jeśli zakręcisz wodę całkowicie (10 MΩ) — nie poleci ani kropla!',
                        'weekend_spark': {'title': 'Zbuduj ten układ za darmo w przeglądarce',
                                          'steps': ['Wejdź na Wokwi.com (link poniżej) i wybierz Arduino/ESP32',
                                                    'Dodaj czerwoną diodę LED i rezystor 220 Ω',
                                                    'Kliknij Start i obserwuj bezpieczne miganie bez lutownicy!']}},
                 'en': {'title': 'Save Your Very First LED!',
                        'quick_explainer': 'Electricity behaves a lot like water in a garden hose: voltage (V) is water '
                                           'pressure, and current (A) is how fast water flows. A tiny LED is fragile—if '
                                           'you blast it with 5V pressure when it only wants 2V, too much current '
                                           'rushes through and fries it! Putting a resistor in front acts like a faucet '
                                           'valve that throttles the flow to a safe level.',
                        'jargon_buster': [{'term': 'V (Volts)',
                                           'meaning': "Electrical 'pressure' pushing current through wires."},
                                          {'term': 'mA / A (Amps)',
                                           'meaning': 'Current — how much electricity flows (20 mA = 0.02 A).'},
                                          {'term': 'Resistor (Ω — Ohms)',
                                           'meaning': 'A tiny throttle component that protects the LED from burning '
                                                      'out.'}],
                        'briefing': "You're at a PB Electrical Engineering bench connecting a red LED (wants 2V and "
                                    '0.02A) to a 5V pin. You need a resistor to absorb the extra 3V (5V − 2V = 3V).',
                        'snippet': 'Extra voltage = 5V - 2V = 3V\n'
                                   'Safe current  = 0.02A\n'
                                   "Ohm's Law:    R = 3V / 0.02A = ??? Ω",
                        'snippet_walkthrough': ['Line 1: Power gives 5V, the LED uses 2V → the resistor must soak up '
                                                'the leftover 3V.',
                                                'Line 2: Safe current for a standard LED is 0.02 Amps.',
                                                'Line 3: Divide 3 by 0.02 (same as 300 divided by 2) to get the exact '
                                                'resistor value in Ohms (Ω).'],
                        'question': 'Which resistor do you wire in series so the LED glows safely?',
                        'hint': "Do the quick division on the last line: what is `3 / 0.02`? (Tip: that's the same as "
                                '`300 / 2`!)',
                        'options': [{'label': 'A 150 Ω resistor (or a common 220 Ω for safety margin)',
                                     'correct': True,
                                     'feedback': "Boom! 3 / 0.02 = 150 Ω. You just used Ohm's Law like a real hardware "
                                                 'engineer and saved your first circuit!'},
                                    {'label': 'None — LEDs automatically limit their own current',
                                     'correct': False,
                                     'feedback': "Pop—hello magic smoke! LEDs can't throttle themselves, so without "
                                                 '~150–220 Ω it burns out instantly.'},
                                    {'label': 'A massive 10,000,000 Ω (10 MΩ) resistor',
                                     'correct': False,
                                     'feedback': "That's like shutting the faucet almost completely off—it won't fry, "
                                                 "but barely any current flows so it won't light up!"}],
                        'deep_explanation': "Step by step: 1) 5V supply minus 2V LED leaves 3V to drop. 2) Ohm's Law "
                                            '(`R = V / I`) gives `3 / 0.02 = 150 Ω` (220 Ω is also super common on lab '
                                            'benches). 3) This exact formula powers everything from ESP32 gadgets to '
                                            'phones—and PB teaches electronics from scratch in Semester 1!',
                        'eli5_analogy': 'Picture watering a tiny flower (LED) with a fire hose (5V). No nozzle (no '
                                        'resistor) destroys it instantly; shutting the valve tight (10 MΩ) lets zero '
                                        'water out—150 Ω is the gentle sprinkler setting!',
                        'weekend_spark': {'title': 'Simulate This Circuit Free in Browser',
                                          'steps': ['Open Wokwi.com (link below) and start an ESP32/Arduino project',
                                                    'Drop in a red LED and a 220 Ω resistor',
                                                    'Hit Play and watch it blink safely with zero parts needed!']}}}
            },
            {
                "slug": "cyfryzacja-przemyslu", "faculty": "WE", "emoji": "🏭",
                "name_pl": "Cyfryzacja przemysłu", "name_en": "Industrial Digitalization",
                "archetype_pl": "Inżynier Przemysłu 4.0", "archetype_en": "Industry 4.0 Builder",
                "vibe_pl": "Smart fabryki, czujniki IIoT, cyfrowe bliźniaki, SCADA i łączenie maszyn z chmurą.",
                "vibe_en": "Smart factories, industrial IoT, digital twins, SCADA dashboards, and cloud-connected machines.",
                "tools": "MQTT, Node-RED, PLC, Python, Cloud IoT",
                "careers_pl": ["Inżynier Przemysłu 4.0", "Specjalista SCADA / PLC", "Architekt IT/OT", "Inżynier IIoT"],
                "careers_en": ["Industry 4.0 Engineer", "SCADA / PLC Specialist", "IT/OT Architect", "IIoT Engineer"],
                "clubs_pl": ["Koła Automatyki WE", "Wizyty w smart-fabrykach", "Warsztaty PLC / SCADA"],
                "clubs_en": ["WE Automation Circles", "Smart Factory Visits", "PLC / SCADA Workshops"],
                "starter_resources": [
                    {
                        "title_pl": "Node-RED — Łącz czujniki i dashboardy metodą flow",
                        "title_en": "Node-RED — Low-Code IIoT & Dashboard Builder",
                        "desc_pl": "Zbuduj panel operatorski fabryki i przepływy MQTT w kilka minut na własnym PC.",
                        "desc_en": "Wire live MQTT factory telemetry and operator dashboards in minutes.",
                        "category_pl": "Narzędzie IIoT", "category_en": "IIoT Tool",
                        "url": "https://nodered.org/docs/",
                    },
                    {
                        "title_pl": "HiveMQ Public MQTT Broker — Testuj IoT na żywo",
                        "title_en": "HiveMQ WebSocket Client — Test MQTT Live",
                        "desc_pl": "Wysyłaj i odbieraj wiadomości z czujników IoT prosto z przeglądarki.",
                        "desc_en": "Publish and subscribe to live IoT sensor topics right from your browser.",
                        "category_pl": "Broker IoT", "category_en": "IoT Sandbox",
                        "url": "https://www.hivemq.com/demos/websocket-client/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 3, "hardware": 4, "mech": 2, "security": 2, "data": 3, "energy": 3},
                "builders_count": 23,
                "fallback_exercise": {'pl': {'title': 'Alarm przegrzania w Smart Fabryce!',
                        'quick_explainer': 'W nowoczesnej fabryce (Przemysł 4.0) maszyny mają czujniki, które co '
                                           'sekundę wysyłają raporty o swoim stanie (np. temperaturę silnika) do '
                                           'głównego ekranu sterowania (SCADA). Kiedy temperatura przekracza bezpieczny '
                                           'limit, system nie czeka aż ktoś to zauważy — sam natychmiast uruchamia '
                                           'procedurę bezpieczeństwa.',
                        'jargon_buster': [{'term': 'MQTT',
                                           'meaning': "Lekki 'komunikator' (jak szybki czat), przez który czujniki "
                                                      'wysyłają pomiary do serwera.'},
                                          {'term': 'SCADA',
                                           'meaning': 'Główny panel dowodzenia fabryką — pokazuje wykresy, alarmy i '
                                                      'pozwala sterować maszynami.'},
                                          {'term': 'Safe-stop',
                                           'meaning': 'Bezpieczne, kontrolowane zatrzymanie maszyny zanim się zniszczy '
                                                      'lub kogoś zrani.'}],
                        'briefing': 'Na labach Cyfryzacji Przemysłu Twój panel właśnie odebrał wiadomość z czujnika na '
                                    'silniku #3: temperatura skoczyła do 96.4°C, a bezpieczny limit to 80°C.',
                        'snippet': 'Czujnik: factory/motor_3/temp -> 96.4°C (limit: 80°C)\n'
                                   'Status:  OVERHEAT_CRITICAL (krytyczne przegrzanie!)',
                        'snippet_walkthrough': ['Linia 1: Czujnik na silniku #3 melduje 96.4°C — o ponad 16 stopni '
                                                'powyżej bezpiecznej granicy.',
                                                'Linia 2: System oznaczył sytuację jako krytyczne przegrzanie — trzeba '
                                                'działać automatycznie!'],
                        'question': 'Jaką automatyczną regułę powinien odpalić Twój system?',
                        'hint': 'W inżynierii przemysłowej pierwsza zasada brzmi: najpierw chroń ludzi i sprzęt, a '
                                'potem zapisz dowód, żeby wiedzieć, czemu doszło do awarii.',
                        'options': [{'label': 'Bezpiecznie zatrzymaj silnik (safe-stop), wyślij alarm i zapisz log '
                                              'awarii',
                                     'correct': True,
                                     'feedback': 'Profeska! W ułamku sekundy uratowałeś maszynę wartą setki tysięcy '
                                                 'złotych i dałeś ekipie dane do naprawy.'},
                                    {'label': 'Zwiększ obroty silnika, żeby wiatr go ochłodził',
                                     'correct': False,
                                     'feedback': 'Większe obroty = większy prąd i jeszcze więcej ciepła! Silnik '
                                                 'spaliłby się w minutę.'},
                                    {'label': 'Wycisz czujnik, żeby czerwony alarm zniknął z ekranu',
                                     'correct': False,
                                     'feedback': 'Zaklejenie kontrolki w aucie nie naprawia silnika — w fabryce trzeba '
                                                 'bezpiecznie zatrzymać maszynę!'}],
                        'deep_explanation': 'Krok po kroku: 1) Czujnik MQTT błyskawicznie wykrył przekroczenie progu '
                                            '80°C. 2) System SCADA/PLC wysyła komendę bezpiecznego zatrzymania, zanim '
                                            'spłoną uzwojenia. 3) Zapisanie logu pozwala później sprawdzić (np. w '
                                            'Pythonie), czy to wina łożyska czy chłodzenia. Na Cyfryzacji Przemysłu PB '
                                            'nauczysz się łączyć takie czujniki z chmurą od zupełnych podstaw!',
                        'eli5_analogy': 'To dokładnie jak czajnik elektryczny z termostatem: gdy woda jest za gorąca, '
                                        'nie wyłączasz lampki kontrolnej i nie grzejesz mocniej — czajnik sam '
                                        'bezpiecznie pstryka i odcina grzałkę!',
                        'weekend_spark': {'title': 'Zbuduj własny panel alarmowy w Node-RED',
                                          'steps': ['Otwórz dokumentację darmowego Node-RED (link poniżej)',
                                                    'Połącz klocki: symulowany czujnik → warunek `> 80` → alert',
                                                    'Zobacz jak bez pisania setek linii kodu buduje się systemy IoT']}},
                 'en': {'title': 'Smart Factory Overheat Alert!',
                        'quick_explainer': 'In a modern factory (Industry 4.0), machines wear tiny sensors that text '
                                           'live health updates (like motor temperature) every second to a central '
                                           'control dashboard (SCADA). When heat crosses the safe red line, the '
                                           "software doesn't wait for a human to walk over—it triggers an instant "
                                           'safety rule.',
                        'jargon_buster': [{'term': 'MQTT',
                                           'meaning': 'A super-fast messaging system sensors use to send live numbers '
                                                      'to a server.'},
                                          {'term': 'SCADA',
                                           'meaning': 'The mission-control dashboard monitoring and controlling factory '
                                                      'machines.'},
                                          {'term': 'Safe-stop',
                                           'meaning': 'A controlled shutdown that halts a machine before it breaks or '
                                                      'hurts anyone.'}],
                        'briefing': 'In a PB Industry 4.0 lab, your dashboard just received a live ping from Motor #3: '
                                    'temperature spiked to 96.4°C while the safe max is 80°C.',
                        'snippet': 'Sensor: factory/motor_3/temp -> 96.4°C (max safe: 80°C)\nStatus: OVERHEAT_CRITICAL',
                        'snippet_walkthrough': ["Line 1: Motor #3's sensor reports 96.4°C—over 16 degrees past its safe "
                                                'limit.',
                                                'Line 2: The alert flag flipped to CRITICAL—your automated rule must '
                                                'act now!'],
                        'question': 'Which automated rule should your SCADA system trigger?',
                        'hint': 'Golden rule of industrial engineering: protect the people and machine first, then '
                                'record what happened so engineers can fix the root cause.',
                        'options': [{'label': 'Trigger a safe-stop, alert the operator, and log the telemetry',
                                     'correct': True,
                                     'feedback': 'Textbook Industry 4.0! You just saved a half-million-dollar line in '
                                                 'milliseconds and recorded the clues for maintenance.'},
                                    {'label': 'Spin the motor even faster to create extra airflow',
                                     'correct': False,
                                     'feedback': 'Faster spinning pulls more current and generates even more heat—that '
                                                 'would melt the motor!'},
                                    {'label': 'Mute the sensor so the scary red warning disappears',
                                     'correct': False,
                                     'feedback': 'Putting tape over a check-engine light never fixes the engine—always '
                                                 'trigger a safe shutdown!'}],
                        'deep_explanation': 'Step by step: 1) The MQTT sensor flagged 96.4°C > 80°C immediately. 2) The '
                                            'SCADA/PLC controller executes a controlled safe-stop before permanent '
                                            'damage happens. 3) Logging the spike lets engineers diagnose worn bearings '
                                            'or blocked cooling later. PB Industrial Digitalization teaches these IT + '
                                            'factory systems from the ground up!',
                        'eli5_analogy': "Think of an electric kettle: when it overheats, you don't tape over the red "
                                        'light or turn the heat up—the built-in switch safely clicks off automatically!',
                        'weekend_spark': {'title': 'Build a Visual IoT Alert Flow',
                                          'steps': ['Check out free Node-RED (link below)',
                                                    'Drag-and-drop: fake sensor → check `> 80` → dashboard alert',
                                                    'Watch live gauges light up on your screen']}}}
            },
            {
                "slug": "elektromobilnosc", "faculty": "WE", "emoji": "🚗",
                "name_pl": "Elektromobilność", "name_en": "Electromobility",
                "archetype_pl": "Konstruktor EV", "archetype_en": "EV Power Builder",
                "vibe_pl": "Napędy elektryczne, baterie, BMS, ładowarki i elektronika w pojazdach przyszłości.",
                "vibe_en": "Electric drivetrains, battery management (BMS), fast chargers, and next-gen EV electronics.",
                "tools": "CAN Bus, MATLAB/Simulink, Power Electronics, BMS",
                "careers_pl": ["EV Powertrain Engineer", "Inżynier Baterii / BMS", "Automotive Embedded", "Infrastruktura Ładowania"],
                "careers_en": ["EV Powertrain Engineer", "Battery / BMS Engineer", "Automotive Embedded", "EV Charging Lead"],
                "clubs_pl": ["Projekty EV na WE PB", "Cerber Motorsport (Telemetria)", "Koła Energoelektroniki"],
                "clubs_en": ["PB EV Builds", "Cerber Motorsport (Telemetry)", "Power Electronics Clubs"],
                "starter_resources": [
                    {
                        "title_pl": "Battery University — Kompendium ogniw Li-Ion i BMS",
                        "title_en": "Battery University — Li-Ion Cells & BMS Guide",
                        "desc_pl": "Wszystko o pakietach ogniw, ładowaniu, bezpieczeństwie termicznym i żywotności baterii EV.",
                        "desc_en": "Deep, practical reference on lithium-ion packs, charging curves, and BMS design.",
                        "category_pl": "Baza Wiedzy", "category_en": "Knowledge Base",
                        "url": "https://batteryuniversity.com/",
                    },
                    {
                        "title_pl": "OpenModelica — Darmowa symulacja napędów i układów fizycznych",
                        "title_en": "OpenModelica — Open-Source Physical & EV Modeling",
                        "desc_pl": "Darmowa alternatywa dla Simulinka (działa na Linuxie!) do symulacji silników i baterii.",
                        "desc_en": "Open-source Simulink alternative (runs on Linux!) for modeling electric drivetrains.",
                        "category_pl": "Symulator", "category_en": "Simulator",
                        "url": "https://openmodelica.org/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 2, "hardware": 4, "mech": 3, "security": 0, "data": 1, "energy": 5},
                "builders_count": 27,
                "fallback_exercise": {'pl': {'title': 'Policz realny zasięg prototypu EV!',
                        'quick_explainer': 'Pojemność baterii w aucie elektrycznym (kWh) to po prostu rozmiar '
                                           "'elektrycznego baku', a zużycie (kWh na 100 km) to to, ile prądu auto "
                                           "'spala' na każdą setkę kilometrów. Żeby poznać zasięg, wystarczy podzielić "
                                           'wielkość baku przez spalanie na 100 km — dokładnie tak samo jak w zwykłym '
                                           'aucie z benzyną!',
                        'jargon_buster': [{'term': 'kWh (kilowatogodzina)',
                                           'meaning': "Jednostka ilości energii w baterii — jak 'litry' w baku paliwa."},
                                          {'term': 'BMS',
                                           'meaning': 'Komputer pilnujący bezpieczeństwa i ładowania każdego ogniwa w '
                                                      'baterii EV.'}],
                        'briefing': 'Testujesz na PB prototyp elektryka z baterią 60 kWh. Podczas spokojnej jazdy '
                                    'zużywa średnio 15 kWh na każde 100 km.',
                        'snippet': 'Pojemność baterii = 60 kWh\n'
                                   'Zużycie energii   = 15 kWh na każde 100 km\n'
                                   "Ile 'setek' km przejedzie? -> 60 / 15 = ???",
                        'snippet_walkthrough': ["Linia 1: W naszym 'elektrycznym baku' mieści się 60 porcji energii "
                                                '(kWh).',
                                                'Linia 2: Każde 100 km jazdy zabiera 15 takich porcji.',
                                                'Linia 3: Sprawdzamy ile razy 15 mieści się w 60, a potem mnożymy razy '
                                                '100 km!'],
                        'question': 'Jaki zasięg teoretyczny wyciśniesz na jednym ładowaniu?',
                        'hint': 'Policz ile razy `15` mieści się w `60` — każda taka paczka to równe `100 km` jazdy!',
                        'options': [{'label': '400 km (bo 60 / 15 = 4 paczki po 100 km)',
                                     'correct': True,
                                     'feedback': 'Perfekcyjnie! 4 × 100 km = 400 km. A na zajęciach z Elektromobilności '
                                                 'dorzucisz do tego jeszcze odzysk energii przy hamowaniu '
                                                 '(rekuperację)!'},
                                    {'label': '150 km',
                                     'correct': False,
                                     'feedback': 'Sprawdź jeszcze raz: 15 kWh wystarcza na 100 km, więc przy 60 kWh '
                                                 'pojedziesz aż 4 razy dalej (400 km)!'},
                                    {'label': '900 km',
                                     'correct': False,
                                     'feedback': '900 km byłoby marzeniem, ale tu nie mnożymy `60 × 15`, tylko dzielimy '
                                                 'pojemność baku przez zużycie: `60 / 15 × 100 = 400 km`.'}],
                        'deep_explanation': 'Krok po kroku: 1) Dzielimy pojemność baterii (60 kWh) przez zużycie na 100 '
                                            'km (15 kWh) → wychodzi 4. 2) 4 × 100 km daje 400 km zasięgu. 3) W realnym '
                                            'życiu inżynier Elektromobilności uwzględnia jeszcze mróz, opór powietrza i '
                                            'odzysk energii przy zjeździe z górki — wszystkiego nauczysz się spokojnie '
                                            'na PB!',
                        'eli5_analogy': 'Masz w plecaku 60 batonów, a na każde 100 km marszu zjadasz 15 batonów. '
                                        'Wystarczy ich na 4 odcinki po 100 km — czyli dokładnie 400 km!',
                        'weekend_spark': {'title': 'Zrób kalkulator zasięgu e-bike w 10 minut',
                                          'steps': ['Sprawdź Battery University (link poniżej), jak działają ogniwa',
                                                    'Zapisz wzór `zasięg = Wh_baterii / Wh_na_km` w Pythonie lub '
                                                    'arkuszu',
                                                    'Policz, jaki pakiet ogniw wystarczy na 50 km jazdy pod górkę']}},
                 'en': {'title': 'Calculate Your EV Prototype Range!',
                        'quick_explainer': "An EV's battery size (kWh) is just the size of its 'electric fuel tank', "
                                           'and consumption (kWh per 100 km) is how much energy it burns every 100 km. '
                                           'To find range, just divide tank size by energy used per 100 km—exact same '
                                           'math as a normal car!',
                        'jargon_buster': [{'term': 'kWh (kilowatt-hour)',
                                           'meaning': 'Unit of stored electrical energy — think of it like '
                                                      "'gallons/liters' of fuel."},
                                          {'term': 'BMS',
                                           'meaning': 'Battery Management System — the brain keeping lithium cells safe '
                                                      'and balanced.'}],
                        'briefing': "You're testing a PB electric prototype with a 60 kWh battery pack. On a smooth "
                                    'test run, it uses 15 kWh for every 100 km driven.',
                        'snippet': 'Battery pack size = 60 kWh\n'
                                   'Energy used       = 15 kWh per 100 km\n'
                                   'Chunks of 100 km  = 60 / 15 = ???',
                        'snippet_walkthrough': ["Line 1: Your 'electric tank' holds 60 units of energy (kWh).",
                                                'Line 2: Driving 100 km uses up 15 units.',
                                                'Line 3: See how many times 15 fits into 60, then multiply by 100 km!'],
                        'question': 'How far can the prototype drive on one full charge?',
                        'hint': 'How many times does `15` fit inside `60`? Each chunk equals `100 km`!',
                        'options': [{'label': '400 km (60 / 15 = 4 chunks × 100 km)',
                                     'correct': True,
                                     'feedback': "Spot on! 4 × 100 km = 400 km. On Electromobility at PB, you'll also "
                                                 'factor in aero drag, winter temps, and regenerative braking!'},
                                    {'label': '150 km',
                                     'correct': False,
                                     'feedback': 'Quick check: 15 kWh already gets you 100 km, so 60 kWh is 4 times as '
                                                 'much energy (400 km)!'},
                                    {'label': '900 km',
                                     'correct': False,
                                     'feedback': 'Dream range! Instead of multiplying `60 × 15`, divide the tank size '
                                                 'by consumption: `60 / 15 × 100 = 400 km`.'}],
                        'deep_explanation': 'Step by step: 1) Divide battery capacity (60 kWh) by consumption per 100 '
                                            'km (15 kWh) → 4. 2) Multiply 4 × 100 km = 400 km. 3) Real EV engineers '
                                            'then layer on temperature, wind resistance, and brake energy recovery—all '
                                            'taught from scratch at PB!',
                        'eli5_analogy': 'Imagine packing 60 granola bars for a trip and eating 15 bars every 100 km. '
                                        'You have enough fuel for 4 stretches of 100 km—so 400 km total!',
                        'weekend_spark': {'title': 'Build a Mini E-Bike Range Estimator',
                                          'steps': ['Browse Battery University (link below) for 5 mins',
                                                    'Write `range = battery_Wh / Wh_per_km` in Python or a spreadsheet',
                                                    "Test how hills change your e-bike's real-world range"]}}}
            },
            {
                "slug": "elektrotechnika", "faculty": "WE", "emoji": "⚡",
                "name_pl": "Elektrotechnika (+ studia dualne)", "name_en": "Electrical Engineering (+ Dual Study)",
                "archetype_pl": "Mistrz Wysokich Mocy", "archetype_en": "High-Voltage Master",
                "vibe_pl": "Systemy zasilania, inteligentne budynki (KNX), energetyka i płatne studia dualne z firmami.",
                "vibe_en": "Power systems, smart buildings (KNX), grid automation, and paid dual-study industry tracks.",
                "tools": "AutoCAD Electrical, PLC, KNX, Smart Grid",
                "careers_pl": ["Projektant Instalacji / Smart Grid", "Inżynier Smart Home (KNX)", "Automatyk Energetyki", "Inżynier Utrzymania Ruchu"],
                "careers_en": ["Power / Smart Grid Engineer", "Smart Building (KNX) Lead", "Grid Automation Engineer", "Licensed Project Engineer"],
                "clubs_pl": ["Studia Dualne PB", "Hala Wysokich Napięć WE", "Uprawnienia SEP"],
                "clubs_en": ["PB Dual-Study Track", "High-Voltage Lab WE", "Hands-on Grid Labs"],
                "starter_resources": [
                    {
                        "title_pl": "Tinkercad Circuits — Darmowy symulator układów i czujników",
                        "title_en": "Tinkercad Circuits — Free Interactive Circuit Lab",
                        "desc_pl": "Buduj układy przekaźnikowe, czujniki ruchu i automatykę domową w przeglądarce.",
                        "desc_en": "Prototype relay logic, motion sensors, and smart-room circuits in your browser.",
                        "category_pl": "Symulator", "category_en": "Simulator",
                        "url": "https://www.tinkercad.com/circuits",
                    },
                    {
                        "title_pl": "Home Assistant — Open-Source Smart Building",
                        "title_en": "Home Assistant — Open-Source Smart Home Platform",
                        "desc_pl": "Zobacz jak integruje się czujniki, liczniki energii i automatykę budynkową w praktyce.",
                        "desc_en": "Explore real-world sensor, energy meter, and smart-building automation.",
                        "category_pl": "Smart Building", "category_en": "Smart Building",
                        "url": "https://www.home-assistant.io/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 1, "hardware": 4, "mech": 2, "security": 0, "data": 1, "energy": 5},
                "builders_count": 25,
                "fallback_exercise": {'pl': {'title': 'Dlaczego w pokoju wywaliło korki?',
                        'quick_explainer': 'Kable w ścianie mają bezpieczny limit prądu, który mogą przewodzić, zanim '
                                           'zaczną się niebezpiecznie nagrzewać. Bezpiecznik (wyłącznik 16 A) działa '
                                           'jak strażnik na bramce: w zwykłym polskim gniazdku 230 V przepuszcza '
                                           'maksymalnie ok. 3680 W (bo `230 V × 16 A = 3680 W`). Jeśli podłączysz '
                                           'urządzenia o większej łącznej mocy — strażnik natychmiast odcina prąd, żeby '
                                           'uchronić dom przed pożarem!',
                        'jargon_buster': [{'term': 'W (Wat)',
                                           'meaning': "Moc urządzenia — ile energii 'ciągnie' w danej chwili (np. "
                                                      'czajnik to ~2000 W).'},
                                          {'term': '16 A (Amper)',
                                           'meaning': 'Maksymalny prąd, jaki bezpiecznik wpuści do obwodu gniazdek.'},
                                          {'term': 'Wyłącznik nadprądowy',
                                           'meaning': "Nowoczesny 'korek' w rozdzielnicy — sam przeskakuje w dół przy "
                                                      'przeciążeniu.'}],
                        'briefing': 'W warsztacie podłączasz do JEDNEGO przedłużacza (na bezpieczniku 16 A) grzejnik '
                                    '2000 W oraz spawarkę 2200 W i włączasz oba naraz.',
                        'snippet': 'Grzejnik + Spawarka = 2000 W + 2200 W = 4200 W\n'
                                   'Bezpieczny limit    = 230 V × 16 A    = 3680 W',
                        'snippet_walkthrough': ['Linia 1: Dwa mocne urządzenia razem potrzebują 4200 W mocy.',
                                                'Linia 2: Nasz obwód 16 A może bezpiecznie udźwignąć maksymalnie 3680 '
                                                'W.'],
                        'question': 'Co wydarzy się sekundę po włączeniu obu urządzeń?',
                        'hint': 'Porównaj dwie liczby w ramce: `4200 W` jest większe niż limit `3680 W`. Co wtedy robi '
                                "nasz 'strażnik' w skrzynce?",
                        'options': [{'label': 'Wyłącznik 16 A zadziała i odetnie prąd, chroniąc kable w ścianie',
                                     'correct': True,
                                     'feedback': 'Dokładnie! Bezpiecznik właśnie wykonał swoją robotę — odciął '
                                                 'przeciążony obwód zanim przewody zdążyły się rozgrzać.'},
                                    {'label': 'Gniazdko samo podniesie napięcie do 400 V',
                                     'correct': False,
                                     'feedback': 'Bezpiecznik nie zmienia napięcia w sieci — on działa jak automatyczny '
                                                 'wyłącznik, który po prostu rozłącza prąd przy przekroczeniu limitu.'},
                                    {'label': 'Nic się nie stanie — 16 A spokojnie wytrzyma nawet 10 000 W',
                                     'correct': False,
                                     'feedback': 'Limit to ok. 3680 W (`230 × 16`). Przy 4200 W (a tym bardziej 10 000 '
                                                 'W) bezpiecznik natychmiast zadziała!'}],
                        'deep_explanation': 'Krok po kroku: 1) Sumujemy moce urządzeń: `2000 + 2200 = 4200 W`. 2) '
                                            'Maksymalna moc dla bezpiecznika 16 A przy 230 V to `230 × 16 = 3680 W`. 3) '
                                            'Ponieważ `4200 > 3680`, prąd przekracza 16 A (~18.3 A) i bezpiecznik '
                                            'odcina zasilanie. Na Elektrotechnice PB (także na studiach dualnych!) '
                                            'nauczysz się projektować instalacje i systemy Smart Home od zupełnych '
                                            'podstaw!',
                        'eli5_analogy': 'To jak winda z udźwigiem 368 kg. Kiedy wsiądzie grupa ważąca 420 kg, winda nie '
                                        'jedzie szybciej — po prostu piszczy i nie rusza, żeby nie zerwać liny!',
                        'weekend_spark': {'title': 'Zbuduj Smart-Oświetlenie w symulatorze',
                                          'steps': ['Otwórz darmowy Tinkercad Circuits (link poniżej)',
                                                    'Połącz czujnik ruchu PIR z diodą lub żarówką',
                                                    'Przetestuj automatyczne światło bez żadnego ryzyka']}},
                 'en': {'title': 'Why Did the Circuit Breaker Trip?',
                        'quick_explainer': 'Wires inside your walls have a safe current limit before they start '
                                           'overheating. A 16 A circuit breaker acts like a safety guard: on a standard '
                                           '230 V outlet, its max safe power is about 3680 W (`230 V × 16 A = 3680 W`). '
                                           'Plug in more watts than that, and the breaker flips OFF to prevent a fire!',
                        'jargon_buster': [{'term': 'W (Watts)',
                                           'meaning': 'Power — how hard an appliance pulls energy (a kettle is ~2000 '
                                                      'W).'},
                                          {'term': '16 A (Amps)',
                                           'meaning': "The max current limit allowed through that outlet's breaker."},
                                          {'term': 'Circuit Breaker',
                                           'meaning': 'An automatic safety switch that cuts power if a wire gets '
                                                      'overloaded.'}],
                        'briefing': 'In the workshop, you plug a 2000 W heater AND a 2200 W welder into ONE 230 V / 16 '
                                    'A circuit and switch both on together.',
                        'snippet': 'Heater + Welder = 2000 W + 2200 W = 4200 W\n'
                                   'Safe 16 A limit = 230 V × 16 A    = 3680 W',
                        'snippet_walkthrough': ['Line 1: Both appliances together demand 4200 W of power.',
                                                'Line 2: That 16 A circuit can only safely deliver up to 3680 W.'],
                        'question': 'What happens right after you flip both machines ON?',
                        'hint': 'Compare the two numbers in the box: `4200 W` is higher than the `3680 W` limit—so what '
                                'does the safety guard switch do?',
                        'options': [{'label': 'The 16 A breaker trips OFF to protect the wiring',
                                     'correct': True,
                                     'feedback': 'Spot on! The breaker did its exact job—cutting power before the '
                                                 'cables inside the wall could overheat.'},
                                    {'label': 'The outlet boosts voltage up to 400 V',
                                     'correct': False,
                                     'feedback': "Breakers can't change grid voltage—they're simply safety switches "
                                                 'that disconnect overloaded circuits.'},
                                    {'label': 'Nothing, a 16 A breaker easily handles 10,000 W',
                                     'correct': False,
                                     'feedback': 'At 230 V, 16 A tops out around 3680 W, so 4200 W (and definitely '
                                                 '10,000 W) trips it right away!'}],
                        'deep_explanation': 'Step by step: 1) Total load is `2000 + 2200 = 4200 W`. 2) The 16 A limit '
                                            'at 230 V is `230 × 16 = 3680 W`. 3) Since `4200 > 3680`, the breaker trips '
                                            'safely. At PB Electrical Engineering (including the paid Dual Study '
                                            'track!), you learn power design and Smart Buildings from scratch!',
                        'eli5_analogy': "Think of an elevator rated for 368 kg. When 420 kg steps inside, it doesn't "
                                        'try harder—its safety sensor simply refuses to move so the cables stay safe!',
                        'weekend_spark': {'title': 'Simulate a Smart Room Light',
                                          'steps': ['Open free Tinkercad Circuits (link below)',
                                                    'Wire a PIR motion sensor to a lamp/LED',
                                                    'Test hands-free room automation right in your browser']}}}
            },
            {
                "slug": "ekoenergetyka", "faculty": "WE", "emoji": "☀️",
                "name_pl": "Ekoenergetyka", "name_en": "Eco-Energy Engineering",
                "archetype_pl": "Inżynier Zielonej Energii", "archetype_en": "Green Grid Hacker",
                "vibe_pl": "Fotowoltaika, magazyny energii, wiatraki i realna inżynieria transformacji energetycznej.",
                "vibe_en": "Solar arrays, battery storage, wind systems, and hard engineering for clean energy.",
                "tools": "PV*SOL, Smart Metering, Energy Storage, IoT",
                "careers_pl": ["Projektant Farm PV / OZE", "Inżynier Magazynów Energii", "Audytor Energetyczny", "Smart Grid Analyst"],
                "careers_en": ["Solar / Wind Engineer", "Battery Storage (BESS) Lead", "Energy Auditor", "Smart Grid Analyst"],
                "clubs_pl": ["Koło Naukowe Eko-Energia", "Instalacja PV na kampusie PB", "Partnerstwa OZE"],
                "clubs_en": ["Eco-Energy Student Circle", "PB Campus PV Testbed", "Clean-Tech Partners"],
                "starter_resources": [
                    {
                        "title_pl": "PVGIS (Komisja Europejska) — Symulator farmy słonecznej",
                        "title_en": "EU PVGIS — Solar Irradiance & Off-Grid Simulator",
                        "desc_pl": "Policz realną produkcję energii z paneli PV dla Białegostoku lub dowolnego miejsca na Ziemi.",
                        "desc_en": "Simulate real solar array & off-grid battery performance anywhere on Earth.",
                        "category_pl": "Symulator OZE", "category_en": "Solar Sim",
                        "url": "https://re.jrc.ec.europa.eu/pvg_tools/en/",
                    },
                    {
                        "title_pl": "Electricity Maps — Miks energetyczny świata na żywo",
                        "title_en": "Electricity Maps — Live Global Power Grid Telemetry",
                        "desc_pl": "Obserwuj na żywo skąd płynie prąd w Polsce i Europie (OZE vs reszta) godzina po godzinie.",
                        "desc_en": "Explore live hourly renewable vs grid power flows across Poland and Europe.",
                        "category_pl": "Dane na żywo", "category_en": "Live Grid Data",
                        "url": "https://app.electricitymaps.com/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 1, "hardware": 3, "mech": 1, "security": 0, "data": 2, "energy": 5},
                "builders_count": 22,
                "fallback_exercise": {'pl': {'title': 'Rozwiąż zagadkę słonecznego południa!',
                        'quick_explainer': 'Panele słoneczne (fotowoltaika) mają jeden ciekawy haczyk: produkują '
                                           'najwięcej darmowego prądu w słoneczne południe (około 13:00), kiedy '
                                           'większość ludzi jest w szkole lub pracy. Tymczasem wieczorem (o 20:00), '
                                           'kiedy wszyscy wracają i włączają światła oraz komputery — słońca już nie '
                                           "ma! Inżynier Ekoenergetyki musi znaleźć sposób, jak 'przenieść' energię z "
                                           '13:00 na 20:00.',
                        'jargon_buster': [{'term': 'PV (Fotowoltaika)',
                                           'meaning': 'Panele zamieniające światło słoneczne bezpośrednio w prąd '
                                                      'elektryczny.'},
                                          {'term': 'BESS',
                                           'meaning': 'Magazyn energii (duży akumulator) przechowujący prąd na '
                                                      'później.'},
                                          {'term': 'Smart Grid',
                                           'meaning': 'Inteligentna sieć, która sprytnie rozdziela prąd tam, gdzie jest '
                                                      'potrzebny.'}],
                        'briefing': 'Na dachu kampusu PB instalacja słoneczna daje nadmiar prądu o 13:00, ale o 20:00 '
                                    'produkcja spada do zera, gdy zużycie jest największe.',
                        'snippet': '13:00 -> Słońce: MAX prądu | Zużycie w domach: NISKIE\n'
                                   '20:00 -> Słońce: ZERO      | Zużycie w domach: SZCZYT',
                        'snippet_walkthrough': ['Linia 1: W południe mamy wielką nadwyżkę zielonego prądu, której nikt '
                                                'jeszcze nie zużywa.',
                                                'Linia 2: Wieczorem zapada zmrok i brakuje prądu akurat wtedy, gdy '
                                                'wszyscy go potrzebują!'],
                        'question': 'Jak inżynier Ekoenergetyki spina te dwie godziny w działający system?',
                        'hint': 'Pomyśl, jak przechowujesz prąd w telefonie, żeby użyć go kilka godzin po odłączeniu od '
                                'ładowarki — tutaj robimy to samo, tylko w większej skali!',
                        'options': [{'label': 'Magazyny energii (BESS) + inteligentne zarządzanie siecią (Smart Grid)',
                                     'correct': True,
                                     'feedback': 'W samo sedno! Ładujemy magazyny darmowym słońcem w południe i '
                                                 'oddajemy energię wieczorem — to dziś najgorętsza technologia w OZE.'},
                                    {'label': 'Wyłączyć panele w dzień i włączyć je dopiero w nocy',
                                     'correct': False,
                                     'feedback': 'Panele słoneczne potrzebują światła słońca, więc w nocy nic nie '
                                                 'wyprodukują — trzeba ZMAGAZYNOWAĆ prąd z południa!'},
                                    {'label': 'Zakazać używania prądu po godzinie 18:00',
                                     'correct': False,
                                     'feedback': 'Inżynierowie budują mądre rozwiązania (magazyny energii i Smart '
                                                 'Grid), zamiast wyłączać ludziom światło!'}],
                        'deep_explanation': 'Krok po kroku: 1) OZE są zależne od pogody i pory dnia, więc sama '
                                            'produkcja nie wystarczy. 2) Magazyny energii (BESS) działają jak '
                                            'gigantyczne powerbanki zbierające nadwyżkę o 13:00. 3) Wieczorem o 20:00 '
                                            'oddają ten prąd do sieci. Na Ekoenergetyce na PB badacie takie instalacje '
                                            'na żywo na własnym kampusie — od podstaw!',
                        'eli5_analogy': 'To dokładnie jak zbieranie deszczówki do beczki podczas ulewy, żeby podlać '
                                        "ogródek wieczorem, kiedy już nie pada. Magazyn energii (BESS) to taka 'beczka "
                                        "na prąd ze słońca'!",
                        'weekend_spark': {'title': 'Sprawdź potencjał słońca w Białymstoku',
                                          'steps': ['Otwórz darmowy symulator EU PVGIS (link poniżej)',
                                                    'Kliknij Białystok lub swoją miejscowość na mapie',
                                                    'Zobacz ile kWh rocznie wyprodukuje mały panel na Twoim dachu']}},
                 'en': {'title': 'Solve the Midday Solar Puzzle!',
                        'quick_explainer': 'Solar panels have one funny catch: they generate peak free electricity '
                                           'around 1 PM when most people are at school or work. Then at 8 PM—when '
                                           'everyone comes home and flips on lights, TVs, and PCs—the sun is gone! An '
                                           "Eco-Energy engineer's job is moving that surplus energy from 1 PM to 8 PM.",
                        'jargon_buster': [{'term': 'PV (Photovoltaics)',
                                           'meaning': 'Solar panels that turn sunlight straight into electricity.'},
                                          {'term': 'BESS',
                                           'meaning': 'Battery Energy Storage System — a giant rechargeable bank for '
                                                      'the grid.'},
                                          {'term': 'Smart Grid',
                                           'meaning': 'An intelligent power network that balances supply and demand '
                                                      'automatically.'}],
                        'briefing': "PB's rooftop solar array pumps out surplus electricity at 1 PM, yet drops to zero "
                                    'at 8 PM right when homes hit peak demand.',
                        'snippet': '13:00 -> Solar: MAX power | Home demand: LOW\n'
                                   '20:00 -> Solar: ZERO      | Home demand: PEAK',
                        'snippet_walkthrough': ['Line 1: At noon we have way more clean electricity than people are '
                                                'using.',
                                                'Line 2: After sunset, solar drops to zero right when everyone needs '
                                                'power most!'],
                        'question': 'How does an Eco-Energy engineer bridge that gap?',
                        'hint': 'Think about how a power bank lets you charge your phone hours after leaving the wall '
                                'outlet—same exact idea at building or city scale!',
                        'options': [{'label': 'Battery Energy Storage (BESS) + Smart Grid load shifting',
                                     'correct': True,
                                     'feedback': 'Nailed it! Storing midday sunshine in battery banks and releasing it '
                                                 'at 8 PM is the heart of modern clean-tech.'},
                                    {'label': 'Run the solar panels at night instead',
                                     'correct': False,
                                     'feedback': "Solar panels need sunlight to generate power, so they can't produce "
                                                 'at 8 PM—you have to STORE the noon surplus!'},
                                    {'label': 'Ban electricity use after 6 PM',
                                     'correct': False,
                                     'feedback': 'Engineers design smart storage and grids so people keep the lights on '
                                                 '24/7!'}],
                        'deep_explanation': 'Step by step: 1) Solar output peaks at noon while human demand peaks in '
                                            'the evening. 2) Battery Energy Storage (BESS) absorbs the cheap midday '
                                            'surplus. 3) At 8 PM, it feeds that stored clean power back into homes. PB '
                                            'Eco-Energy teaches renewable systems and real campus solar labs from '
                                            'scratch!',
                        'eli5_analogy': "It's just like collecting rainwater in a barrel during a storm so you can "
                                        "water your garden on a dry evening. A BESS is basically a giant 'rain barrel "
                                        "for sunshine'!",
                        'weekend_spark': {'title': 'Simulate Solar Output in Your Town',
                                          'steps': ['Open the free EU PVGIS tool (link below)',
                                                    'Click your town on the map',
                                                    'See month-by-month how much electricity a rooftop array '
                                                    'produces']}}}
            },
            {
                "slug": "automatyka-i-robotyka", "faculty": "WM", "emoji": "🤖",
                "name_pl": "Automatyka i robotyka", "name_en": "Automation & Robotics",
                "archetype_pl": "Pogromca Robotów", "archetype_en": "Robot Tamer",
                "vibe_pl": "Łaziki marsjańskie, drony, ramiona robotyczne, ROS 2, wizja komputerowa i sterowniki PLC.",
                "vibe_en": "Mars rovers, drones, robotic arms, ROS 2, computer vision, and PLCs.",
                "tools": "ROS 2, C++, Python, PLC, OpenCV, STM32",
                "careers_pl": ["Robotics Software (ROS/C++)", "Automatyk PLC", "Drony & Computer Vision", "Inżynier R&D"],
                "careers_en": ["Robotics Software (ROS/C++)", "PLC Automation Lead", "Drones & Vision Dev", "Autonomous R&D"],
                "clubs_pl": ["Koło Robotyków (SumoMasters / Łaziki)", "Cerber Motorsport", "Laby Robotów Przemysłowych WM"],
                "clubs_en": ["PB Robotics Club (SumoMasters & Rovers)", "Cerber Motorsport", "Industrial Robot Labs"],
                "starter_resources": [
                    {
                        "title_pl": "ROS 2 Official Tutorials — Start w Robotyce",
                        "title_en": "ROS 2 Official Tutorials — Robotics Starter Track",
                        "desc_pl": "Poznaj system operacyjny używany w łazikach, dronach i robotach autonomicznych na PB.",
                        "desc_en": "Learn the exact robotics middleware powering Mars rovers, drones, and cobots.",
                        "category_pl": "Dokumentacja ROS 2", "category_en": "ROS 2 Docs",
                        "url": "https://docs.ros.org/en/humble/Tutorials.html",
                    },
                    {
                        "title_pl": "Wokwi — Przetestuj czujniki i serwa robota online",
                        "title_en": "Wokwi — Simulate Robot Sensors & Servos Online",
                        "desc_pl": "Złóż wirtualny układ z czujnikiem ultradźwiękowym, silnikami i kodem C++ w 3 minuty.",
                        "desc_en": "Wire ultrasonic sensors, servos, and C++ autonomy code in your browser.",
                        "category_pl": "Symulator", "category_en": "Simulator",
                        "url": "https://wokwi.com/",
                    },
                    {
                        "title_pl": "OpenCV Python Tutorials — Wizja Komputerowa",
                        "title_en": "OpenCV Python Tutorials — Give Robots Sight",
                        "desc_pl": "Naucz swój komputer wykrywać kolory, twarze i przeszkody z kamery internetowej.",
                        "desc_en": "Teach your webcam to track colors, shapes, and obstacles in real time.",
                        "category_pl": "Wizja AI", "category_en": "Computer Vision",
                        "url": "https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 3, "hardware": 4, "mech": 5, "security": 0, "data": 2, "energy": 1},
                "builders_count": 53,
                "fallback_exercise": {'pl': {'title': 'Nie rozbij autonomicznego łazika!',
                        'quick_explainer': 'Autonomiczny robot nie ma oczu jak człowiek — używa czujnika odległości '
                                           "(np. lasera LiDAR), który cały czas podaje mu jedną liczbę: 'ile "
                                           "centymetrów jest do najbliższej przeszkody'. Program robota działa jak "
                                           'prosta reguła: JEŚLI (`if`) przeszkoda jest bliżej (czyli MNIEJ `<`) niż '
                                           'bezpieczny zapas 40 cm — natychmiast hamuj i skręć!',
                        'jargon_buster': [{'term': 'LiDAR',
                                           'meaning': "Laserowy 'zmysł wzroku' robota — mierzy dokładną odległość od "
                                                      'ścian i skał.'},
                                          {'term': 'if (jeśli)',
                                           'meaning': 'Instrukcja warunkowa: robot wykonuje akcję tylko wtedy, gdy '
                                                      'warunek jest prawdziwy.'},
                                          {'term': '< vs >',
                                           'meaning': "`<` oznacza 'mniejsze niż' (bliżej), a `>` oznacza 'większe niż' "
                                                      '(dalej).'}],
                        'briefing': 'Testujesz studenckiego łazika na Wydziale Mechanicznym PB. Czujnik LiDAR widzi '
                                    'skałę już 25 cm przed zderzakiem, a strefa hamowania to 40 cm.',
                        'snippet': 'dist_cm = read_lidar()   # czujnik zwraca: 25 cm\n'
                                   'if ???:\n'
                                   '    stop_and_evade()     # hamuj i omiń skałę!',
                        'snippet_walkthrough': ['Linia 1: Robot pyta czujnik o odległość — dostaje wynik `25` (czyli '
                                                'skała jest bardzo blisko!).',
                                                'Linia 2: Tu wpisujemy warunek: kiedy robot ma uruchomić hamowanie?',
                                                'Linia 3: Komenda `stop_and_evade()` zatrzymuje koła i omija '
                                                'przeszkodę.'],
                        'question': 'Który warunek sprawi, że łazik zahamuje bezpiecznie przed skałą?',
                        'hint': 'Skoro skała jest w odległości `25 cm`, a my chcemy hamować wszystko bliższe niż `40 '
                                "cm`, wybierz znak oznaczający 'mniejsze niż 40'!",
                        'options': [{'label': 'if dist_cm < 40:  (jeśli odległość jest MNIEJSZA niż 40 cm)',
                                     'correct': True,
                                     'feedback': 'Łazik uratowany! 25 jest mniejsze niż 40, więc warunek odpala '
                                                 'natychmiast i łazik zgrabnie omija skałę!'},
                                    {'label': 'if dist_cm > 40:  (jeśli odległość jest WIĘKSZA niż 40 cm)',
                                     'correct': False,
                                     'feedback': 'ŁUP! Taki warunek kazałby łazikowi hamować na pustym polu (np. 200 '
                                                 'cm), a przy 25 cm pojechałby prosto w skałę!'},
                                    {'label': 'if dist_cm == 0:  (dopiero gdy odległość wynosi równe 0 cm)',
                                     'correct': False,
                                     'feedback': 'Przy 0 cm zderzak łazika właśnie przytulił się do skały — hamować '
                                                 'trzeba ZANIM dojdzie do zera!'}],
                        'deep_explanation': 'Krok po kroku: 1) Czujnik podał `dist_cm = 25`. 2) Sprawdzamy warunek `25 '
                                            '< 40` → PRAWDA! 3) Robot od razu uruchamia `stop_and_evade()` z '
                                            '25-centymetrowym zapasem. Cała robotyka (od prostych autek po łaziki '
                                            'marsjańskie na WM PB) zaczyna się od takich prostych pętli: czujnik → '
                                            'decyzja → silniki!',
                        'eli5_analogy': 'Kiedy idziesz korytarzem i widzisz ścianę bliżej niż na wyciągnięcie ręki (`< '
                                        '40 cm`), skręcasz. Gdybyś skręcał tylko przy `> 40 cm`, kręciłbyś się w kółko '
                                        'na środku pokoju i wbiegł w ścianę!',
                        'weekend_spark': {'title': 'Zbuduj czujnik przeszkód online w 5 minut',
                                          'steps': ['Wejdź na Wokwi.com (link poniżej)',
                                                    'Dodaj płytkę Arduino i czujnik odległości HC-SR04',
                                                    'Przesuwaj wirtualną przeszkodę i sprawdź warunek `< 40` na '
                                                    'żywo!']}},
                 'en': {'title': "Don't Crash the Autonomous Rover!",
                        'quick_explainer': "A robot doesn't have human eyes—it uses a distance sensor (like a laser "
                                           "LiDAR) that constantly gives it one simple number: 'how many centimeters "
                                           "away is the nearest obstacle?' The robot's brain runs a simple rule: IF "
                                           '(`if`) the rock is closer (LESS THAN `<`) than our 40 cm safety buffer, '
                                           'brake and steer away!',
                        'jargon_buster': [{'term': 'LiDAR',
                                           'meaning': "A robot's laser 'eyes' — measures exact distance to walls and "
                                                      'rocks.'},
                                          {'term': 'if',
                                           'meaning': 'A decision rule: only run the action underneath when the '
                                                      'condition is true.'},
                                          {'term': '< vs >',
                                           'meaning': "`<` means 'less than' (closer); `>` means 'greater than' "
                                                      '(farther away).'}],
                        'briefing': "You're testing a student rover at PB Mechanical Faculty. LiDAR spots a rock 25 cm "
                                    'ahead, and your safety buffer is 40 cm.',
                        'snippet': 'dist_cm = read_lidar()   # sensor returns: 25 cm\n'
                                   'if ???:\n'
                                   '    stop_and_evade()     # brake and steer around!',
                        'snippet_walkthrough': ['Line 1: The rover reads its laser sensor and gets `25` (a rock is very '
                                                'close!).',
                                                'Line 2: We need the rule deciding WHEN to trigger emergency braking.',
                                                'Line 3: `stop_and_evade()` halts the motors and steers away.'],
                        'question': 'Which condition safely stops the rover before it hits the rock?',
                        'hint': 'The rock is `25 cm` away, and we want to stop whenever something is closer than `40 '
                                "cm`—pick the symbol for 'less than 40'!",
                        'options': [{'label': 'if dist_cm < 40:  (if distance is LESS than 40 cm)',
                                     'correct': True,
                                     'feedback': 'Rover saved! 25 is less than 40, so the brake triggers immediately '
                                                 'and the rover glides around the rock!'},
                                    {'label': 'if dist_cm > 40:  (if distance is GREATER than 40 cm)',
                                     'correct': False,
                                     'feedback': 'CRASH! With `> 40`, it would panic in open space (like 200 cm) and '
                                                 'drive straight into the rock at 25 cm!'},
                                    {'label': 'if dist_cm == 0:  (only when distance equals 0 cm)',
                                     'correct': False,
                                     'feedback': 'At 0 cm, the bumper has already smashed into the rock—you have to '
                                                 'brake BEFORE reaching zero!'}],
                        'deep_explanation': 'Step by step: 1) LiDAR returned `dist_cm = 25`. 2) `25 < 40` evaluates to '
                                            'TRUE. 3) The rover calls `stop_and_evade()` with 25 cm to spare. Every '
                                            "robot—from tiny desk bots to PB's Mars rovers—starts with this exact Sense "
                                            '→ Decide → Act loop taught from scratch in Year 1!',
                        'eli5_analogy': "Walking through a room, you turn when a wall is closer than arm's reach (`< 40 "
                                        "cm`). If you only turned at `> 40 cm`, you'd spin in the middle of the room "
                                        'and walk straight into the wall!',
                        'weekend_spark': {'title': 'Simulate an Obstacle Sensor in 5 Mins',
                                          'steps': ['Open free Wokwi.com (link below)',
                                                    'Wire an Arduino + HC-SR04 ultrasonic sensor',
                                                    'Drag the virtual obstacle closer than 40 cm and watch your code '
                                                    'react!']}}}
            },
            {
                "slug": "mechatronika", "faculty": "WM", "emoji": "🦾",
                "name_pl": "Mechatronika", "name_en": "Mechatronics",
                "archetype_pl": "Konstruktor Prototypów", "archetype_en": "Full-Stack Hardware Maker",
                "vibe_pl": "Mechanika + druk 3D + elektronika + kod. Projektujesz w CAD, drukujesz, lutujesz i ożywiasz.",
                "vibe_en": "Mechanics + 3D printing + electronics + code. Design in CAD, print, wire, and animate.",
                "tools": "SolidWorks, Druk 3D, Arduino, C++, Czujniki",
                "careers_pl": ["Mechatronics Prototype Eng", "Hardware Product Designer", "CNC & Smart Manufacturing", "MedTech / Bionika"],
                "careers_en": ["Mechatronics Prototype Eng", "Hardware Product Designer", "CNC & Manufacturing Lead", "MedTech / Bionics"],
                "clubs_pl": ["Koła Druku 3D & CAD WM", "Cerber Motorsport", "Koło Naukowe Robotyków"],
                "clubs_en": ["WM 3D Printing & CAD Makers", "Cerber Motorsport", "PB Robotics Club"],
                "starter_resources": [
                    {
                        "title_pl": "Onshape Free — Profesjonalny CAD 3D w przeglądarce",
                        "title_en": "Onshape Free — Cloud Parametric 3D CAD",
                        "desc_pl": "Projektuj części 3D, przekładnie i złożenia bez instalacji (działa świetnie na Linuxie!).",
                        "desc_en": "Model parametric parts, gears, and assemblies right in your Linux browser.",
                        "category_pl": "CAD 3D", "category_en": "3D CAD",
                        "url": "https://www.onshape.com/en/products/free",
                    },
                    {
                        "title_pl": "Printables — Baza gotowych mechanizmów do druku 3D",
                        "title_en": "Printables — Open 3D-Printable Mechanisms Library",
                        "desc_pl": "Zainspiruj się przekładniami planetarnymi, chwytakami i projektami mechatronicznymi.",
                        "desc_en": "Explore planetary gears, robotic grippers, and open hardware builds.",
                        "category_pl": "Druk 3D", "category_en": "3D Printing",
                        "url": "https://www.printables.com/",
                    },
                    PB_OFFICIAL_LINK,
                ],
                "weights": {"code": 2, "hardware": 4, "mech": 5, "security": 0, "data": 1, "energy": 2},
                "builders_count": 35,
                "fallback_exercise": {'pl': {'title': 'Ramię 3D nie daje rady podnieść kubka!',
                        'quick_explainer': 'W mechanice istnieje super prosta wymiana między PRĘDKOŚCIĄ obrotów (RPM) a '
                                           'SIŁĄ skręcania (momentem obrotowym). Pomyśl o rowerze pod stromą górkę: na '
                                           'ciężkim biegu kręcisz wolno i brakuje Ci siły, ale gdy przerzucisz na lekki '
                                           'bieg (przekładnia redukcyjna), pedałujesz szybciej, koło kręci się wolniej '
                                           '— ale masz ogromną siłę, żeby wjechać na sam szczyt!',
                        'jargon_buster': [{'term': 'RPM',
                                           'meaning': 'Obroty na minutę — jak szybko kręci się oś silnika.'},
                                          {'term': 'Moment obrotowy (Torque)',
                                           'meaning': 'Siła skręcająca — to ona decyduje, czy ramię udźwignie ciężki '
                                                      'przedmiot.'},
                                          {'term': 'Przekładnia redukcyjna',
                                           'meaning': 'Układ kół zębatych (jak przerzutka w rowerze), który zamienia '
                                                      'szybkość na siłę.'}],
                        'briefing': 'Wydrukowałeś na drukarce 3D ramię mechatroniczne. Mały silniczek kręci się bardzo '
                                    'szybko na pusto, ale gdy zakładasz kubek — zatrzymuje się bez siły.',
                        'snippet': 'Twój silnik:  Bardzo szybki (High RPM), słaby (Low Torque)\n'
                                   'Cel projektu: Płynnie podnieść ciężki kubek',
                        'snippet_walkthrough': ['Linia 1: Mamy dużo niepotrzebnej prędkości, ale za mało siły '
                                                'podnoszenia.',
                                                'Linia 2: Chcemy zamienić nadmiar prędkości na solidną siłę!'],
                        'question': 'Co dodajesz między silnikiem a ramieniem, żeby rozwiązać problem?',
                        'hint': 'Przypomnij sobie przykład z rowerem pod górkę ze ściągawki u góry — co działa '
                                "dokładnie jak 'lekki bieg'?",
                        'options': [{'label': 'Przekładnię redukcyjną (koła zębate zamieniające szybkość na siłę)',
                                     'correct': True,
                                     'feedback': 'Czysta inżynieria! Małe kółko na silniku napędza duże kółko na '
                                                 'ramieniu — ramię rusza wolniej, ale podnosi kubek bez wysiłku!'},
                                    {'label': 'Dłuższe ramię zrobione z cięższej stali',
                                     'correct': False,
                                     'feedback': 'Dłuższe i cięższe ramię działa jak większa dźwignia PRZECIWKO '
                                                 'silnikowi — miałby jeszcze trudniej!'},
                                    {'label': 'Kolorowy pasek LED na przegubie',
                                     'correct': False,
                                     'feedback': '+10 do stylu na prezentacji, ale 0 do siły podnoszenia — tu pomoże '
                                                 'przekładnia redukcyjna!'}],
                        'deep_explanation': 'Krok po kroku: 1) Małe silniki elektryczne z natury kręcą się szybko, ale '
                                            'słabo. 2) Przekładnia redukcyjna (np. 5:1) spowalnia wyjście 5 razy, ale '
                                            'jednocześnie ZWIĘKSZA siłę (moment) prawie 5 razy! 3) W Mechatronice na PB '
                                            'projektujesz takie przekładnie w 3D (CAD), drukujesz i łączysz z '
                                            'elektroniką już od pierwszych projektów!',
                        'eli5_analogy': "To dokładnie jak przerzutka w rowerze: na 'jedynce' nie pojedziesz 40 km/h, "
                                        'ale za to bez problemu wjedziesz pod pionową górkę! Przekładnia daje silnikowi '
                                        "taką samą 'jedynkę'.",
                        'weekend_spark': {'title': 'Zaprojektuj swoją pierwszą część 3D',
                                          'steps': ['Załóż darmowe konto na Onshape (działa w przeglądarce — link '
                                                    'poniżej)',
                                                    'Narysuj prosty prostokąt i wyciągnij go w 3D (Extrude)',
                                                    'Zobacz jak łatwo tworzy się modele gotowe do druku 3D!']}},
                 'en': {'title': "Your 3D-Printed Arm Can't Lift a Mug!",
                        'quick_explainer': "In mechanics, there's an awesome trade-off between SPEED (RPM) and TWISTING "
                                           'STRENGTH (Torque). Think of riding a bike up a steep hill: in a high gear '
                                           'you stall, so you shift down to a low gear (a gear reduction)—your legs '
                                           'spin faster, the wheel turns slower, and suddenly you have tons of strength '
                                           'to climb!',
                        'jargon_buster': [{'term': 'RPM',
                                           'meaning': 'Revolutions Per Minute — how fast the motor shaft spins.'},
                                          {'term': 'Torque',
                                           'meaning': 'Twisting force — the muscle that lets a robotic arm lift heavy '
                                                      'objects.'},
                                          {'term': 'Reduction Gearbox',
                                           'meaning': 'A set of gears (like low gear on a bike) that trades speed for '
                                                      'strength.'}],
                        'briefing': 'You 3D-printed a robotic arm in the PB maker lab. The motor spins super fast when '
                                    'empty, yet stalls immediately when you try to lift a mug.',
                        'snippet': 'Your motor:  High Speed (RPM), Low Muscle (Torque)\n'
                                   'Your goal:   Lift a heavy mug smoothly',
                        'snippet_walkthrough': ['Line 1: You have plenty of extra speed, just not enough lifting force.',
                                                'Line 2: You need to trade that extra speed for serious lifting '
                                                'muscle!'],
                        'question': 'What mechanical part do you add between the motor and the arm?',
                        'hint': 'Think back to the bicycle hill-climb analogy above—what acts just like shifting into '
                                'low gear?',
                        'options': [{'label': 'A reduction gearbox (small gear driving a larger gear to boost torque)',
                                     'correct': True,
                                     'feedback': 'Engineering gold! The arm moves smoothly at a controllable speed and '
                                                 'lifts the mug effortlessly.'},
                                    {'label': 'Make the arm longer and heavier out of solid steel',
                                     'correct': False,
                                     'feedback': 'A longer, heavier arm creates more leverage AGAINST the motor, making '
                                                 'it stall even faster!'},
                                    {'label': 'Stick RGB LED strips on the joint',
                                     'correct': False,
                                     'feedback': '+10 style points, zero lifting torque—a reduction gearbox is the real '
                                                 'fix!'}],
                        'deep_explanation': 'Step by step: 1) Small electric motors naturally spin fast with low '
                                            'torque. 2) Adding a 5:1 reduction gearbox slows the arm down 5× while '
                                            'multiplying its lifting torque nearly 5×! 3) On PB Mechatronics, you '
                                            'design gears in 3D CAD, 3D-print them, and wire them up from scratch!',
                        'eli5_analogy': "It's literally shifting your bike into 1st gear: you won't hit highway speed, "
                                        'but you can pedal straight up a steep hill without breaking a sweat!',
                        'weekend_spark': {'title': 'Model Your First 3D Part in Browser',
                                          'steps': ['Open free Onshape CAD (works on Linux browser — link below)',
                                                    "Sketch a simple shape and click 'Extrude' into 3D",
                                                    'Export a real .STL file ready for any 3D printer!']}}}
            },
        ]

        for m in majors:
            Major.objects.create(**m)

        # 126 diverse, hand-crafted swipe cards across all 6 traits & 3 adaptive tiers (21 cards per trait)
        raw_cards = [
            # ==================== 1. CODE (21 cards) ====================
            ("code", 1, "project", ["mat_inf", "other_tech"], "💻", "PROJEKT WEB", "WEB BUILD",
             "Zbudować od zera apkę webową, z której codziennie korzystają uczniowie w Twojej szkole",
             "Build a web app from scratch that students at your school actually use every day",
             "Backend, baza danych i szybki deploy", "Backend, database & live deploy", {"code": 4, "data": 1}),
            ("code", 1, "project", ["mat_inf", "other_tech"], "🎮", "GAME DEV", "GAME DEV",
             "Stworzyć własną grę indie 2D/3D z fizyką, przeciwnikami i własnym systemem walki",
             "Create an indie 2D/3D game with custom physics, enemies, and combat mechanics",
             "Godot / Unity / C++ i game feel", "Godot / Unity / C++ & game feel", {"code": 4, "mech": 1}),
            ("code", 1, "project", ["mat_inf"], "⚡", "DEV TOOLS", "DEV TOOLS",
             "Napisać własne narzędzie w terminalu (CLI), które automatyzuje nudną robotę w 2 sekundy",
             "Write a fast CLI tool in Python or Rust that automates boring tasks in 2 seconds",
             "Czysta produktywność i kontrola nad systemem", "Pure productivity & OS mastery", {"code": 4, "security": 1}),
            ("code", 1, "vibe", ["mat_inf", "other_tech"], "🧩", "VIBE CHECK", "VIBE CHECK",
             "Uwielbiam uczucie, gdy po godzinie debugowania wszystko wreszcie kompiluje się na zielono",
             "Nothing beats the dopamine hit when everything finally compiles green after debugging",
             "Logika, cierpliwość i satysfakcja", "Logic, grit & pure satisfaction", {"code": 3, "security": 1}),
            ("code", 1, "project", ["mat_inf", "other_tech"], "📱", "MOBILE APP", "MOBILE APP",
             "Zaprojektować aplikację na telefon z powiadomieniami, mapą i trybem offline",
             "Build a mobile app with push notifications, live maps, and offline sync",
             "Od pomysłu na kartce do ikony na ekranie", "From sketch to home-screen icon", {"code": 4}),
            ("code", 1, "project", ["mat_inf"], "🌐", "OPEN SOURCE", "OPEN SOURCE",
             "Wrzucić własną bibliotekę na GitHuba i zobaczyć, że inni programiści dają jej gwiazdki",
             "Publish an open-source library on GitHub and watch developers star and use it",
             "Kod, który żyje własnym życiem", "Code that lives beyond your laptop", {"code": 4, "data": 1}),
            ("code", 1, "vibe", ["mat_inf", "other_tech"], "🎨", "CREATIVE CODE", "CREATIVE CODE",
             "Kodować wizualizacje muzyki, shadery 3D albo generatywną grafikę w czasie rzeczywistym",
             "Code real-time audio visualizers, 3D shaders, or generative art",
             "Gdzie matematyka spotyka design", "Where math meets visual design", {"code": 3, "data": 2}),
            # Tier 2 Code
            ("code", 2, "followup", ["mat_inf"], "🚀", "POGŁĘBIENIE • SKALA", "DEEP DIVE • SCALE",
             "Zaprojektować backend i bazę danych, które wytrzymają 100 000 użytkowników naraz",
             "Architect a backend & database that survives 100,000 live users at once",
             "Cache, kolejki, Docker i rozproszone serwery", "Caching, queues, Docker & distributed systems", {"code": 4, "data": 1}),
            ("code", 2, "followup", ["mat_inf"], "🕹️", "POGŁĘBIENIE • MULTIPLAYER", "DEEP DIVE • MULTIPLAYER",
             "Napisać serwer gry multiplayer bez lagów, z synchronizacją pozycji co 16 milisekund",
             "Code a low-latency multiplayer game server syncing player state every 16 ms",
             "WebSockets, UDP i predykcja ruchu", "WebSockets, UDP & client-side prediction", {"code": 4, "security": 1}),
            ("code", 2, "followup", ["mat_inf"], "⚙️", "POGŁĘBIENIE • NISKI POZIOM", "DEEP DIVE • LOW LEVEL",
             "Pisać superszybki kod w C++ lub Rust i wyciskać maksimum z pamięci RAM i CPU",
             "Write blazing-fast C++ or Rust code squeezing every drop out of RAM and CPU",
             "Zero zbędnych narzutów, pełna kontrola", "Zero overhead, total hardware control", {"code": 4, "hardware": 1}),
            ("code", 2, "followup", ["mat_inf", "other_tech"], "🤖", "POGŁĘBIENIE • BOTY", "DEEP DIVE • BOTS",
             "Stworzyć bota na Discorda lub Telegrama z własnym API i bazą danych dla ekipy",
             "Build a custom Discord or Telegram bot with webhooks and persistent stats",
             "Integracje API i automatyzacja społeczności", "API integrations & community automation", {"code": 4}),
            ("code", 2, "followup", ["mat_inf"], "🐳", "POGŁĘBIENIE • DEVOPS", "DEEP DIVE • DEVOPS",
             "Zautomatyzować wdrażanie aplikacji w kontenerach Docker, żeby każdy push sam leciał na serwer",
             "Automate app deployments in Docker containers so every git push ships live",
             "CI/CD, Linux i chmura bez klikania", "CI/CD pipelines, Linux & cloud automation", {"code": 3, "security": 2}),
            ("code", 2, "followup", ["mat_inf"], "🧠", "POGŁĘBIENIE • API + AI", "DEEP DIVE • API + AI",
             "Podpiąć modele językowe i wyszukiwanie wektorowe pod własną aplikację webową",
             "Wire LLMs and vector search into your own full-stack web product",
             "Nowoczesny AI engineering w praktyce", "Modern AI product engineering", {"code": 3, "data": 3}),
            ("code", 2, "followup", ["mat_inf", "other_tech"], "🗂️", "POGŁĘBIENIE • BAZY", "DEEP DIVE • DATABASES",
             "Zoptymalizować wolne zapytanie SQL tak, żeby zamiast 8 sekund wykonywało się w 4 milisekundy",
             "Optimize a slow SQL query so it drops from 8 seconds down to 4 milliseconds",
             "Indeksy, struktury danych i sprytne algorytmy", "Indexes, data structures & smart queries", {"code": 3, "data": 2}),
            ("code", 2, "followup", ["mat_inf"], "🖥️", "POGŁĘBIENIE • SYSTEMY", "DEEP DIVE • OS",
             "Zrozumieć jak działa system operacyjny od środka i napisać własny mini-shell w C",
             "Understand OS internals and write your own mini Unix shell in C",
             "Procesy, wątki, pamięć i syscalle", "Processes, threads, memory & syscalls", {"code": 4, "security": 1}),
            # Tier 3 Boss Code
            ("code", 3, "boss", ["mat_inf"], "👑", "BOSS LEVEL • COMPILER", "BOSS LEVEL • COMPILER",
             "Napisać od zera własny mini-język programowania wraz z parserem i interpreterem",
             "Build your own programming language from scratch with a lexer, parser & VM",
             "Czysta magia informatyki na najwyższym poziomie", "Pure computer science wizardry", {"code": 5, "data": 1}),
            ("code", 3, "boss", ["mat_inf"], "🌌", "BOSS LEVEL • SILNIK 3D", "BOSS LEVEL • 3D ENGINE",
             "Zbudować własny renderer 3D w OpenGL/Vulkan od czystego okna do oświetlenia sceny",
             "Code a custom 3D renderer in OpenGL/Vulkan from a blank window to dynamic lighting",
             "Macierze, shadery i 144 FPS", "Matrices, shaders & 144 FPS", {"code": 5, "data": 2}),
            ("code", 3, "boss", ["mat_inf"], "🏗️", "BOSS LEVEL • STARTUP", "BOSS LEVEL • STARTUP",
             "Zaprojektować i dowieźć cały produkt SaaS od pierwszego commita do pierwszych płacących userów",
             "Architect and ship a complete SaaS product from first commit to paying users",
             "Full-stack + produkt + skala", "Full-stack + product + scale", {"code": 5}),
            ("code", 3, "boss", ["mat_inf"], "🧬", "BOSS LEVEL • ROZPROSZONE", "BOSS LEVEL • DISTRIBUTED",
             "Zbudować rozproszoną bazę danych odporną na awarię połowy serwerów w klastrze",
             "Build a distributed consensus engine that survives half the cluster crashing",
             "Algorytmy Raft, replikacja i niezawodność", "Raft consensus, replication & fault tolerance", {"code": 5, "security": 1}),
            ("code", 3, "boss", ["mat_inf"], "🐧", "BOSS LEVEL • KERNEL", "BOSS LEVEL • KERNEL",
             "Napisać własny sterownik do jądra Linuxa i zobaczyć swój kod w dmesg",
             "Write a custom Linux kernel module and see your own messages in dmesg",
             "Najgłębsza warstwa oprogramowania", "The deepest layer of software", {"code": 4, "hardware": 2}),
            ("code", 3, "boss", ["mat_inf"], "🏆", "BOSS LEVEL • HACKATHON", "BOSS LEVEL • HACKATHON",
             "W 24 godziny bez snu zbudować z ekipą działające demo i wygrać główny finał hackathonu",
             "Build a working prototype in a 24-hour hackathon sprint and take first place",
             "Adrenalina, pizza i czyste tworzenie", "Adrenaline, teamwork & shipping fast", {"code": 4, "data": 1}),

            # ==================== 2. HARDWARE / ELECTRONICS (21 cards) ====================
            ("hardware", 1, "project", ["tech_hw", "mat_fiz"], "🔌", "LUTOWNICA W DŁOŃ", "SOLDERING TIME",
             "Zaprojektować własną płytkę PCB i zlutować smart-gadżet na ESP32",
             "Design a custom PCB and solder an ESP32 smart gadget from scratch",
             "Zapach kalafonii > debugowanie CSS", "Smell of solder > debugging CSS", {"hardware": 4, "code": 1}),
            ("hardware", 1, "vibe", ["tech_hw", "other_tech"], "💡", "VIBE CHECK", "VIBE CHECK",
             "Jeśli mój projekt nie świeci, nie brzęczy albo nie reaguje na dotyk — szybko się nudzę",
             "If my project doesn't blink, buzz, or react to touch — I get bored fast",
             "Fizyczny sprzęt > 8h w samym edytorze", "Physical builds > staring only at screens", {"hardware": 4, "mech": 2}),
            ("hardware", 1, "project", ["tech_hw", "mat_fiz"], "🎹", "AUDIO HARDWARE", "AUDIO HARDWARE",
             "Zbudować własny syntezator dźwięku albo efekt gitarowy na układach elektronicznych",
             "Build a custom hardware synth or guitar pedal from electronic components",
             "Fale dźwiękowe, filtry i pokrętła", "Sound waves, analog filters & knobs", {"hardware": 4, "energy": 1}),
            ("hardware", 1, "project", ["tech_hw", "other_tech"], "🌡️", "SMART POKÓJ", "SMART ROOM",
             "Zrobić stację pogodową na ESP32 z ekranem OLED mierzącą CO2, temperaturę i wilgotność",
             "Build an ESP32 desk weather station with an OLED screen tracking CO2 and temp",
             "Czujniki I2C i dane na żywo w telefonie", "I2C sensors & live readings on your phone", {"hardware": 4, "code": 2}),
            ("hardware", 1, "project", ["tech_hw", "mat_fiz"], "📡", "RADIO & SYGNAŁY", "RADIO & SIGNALS",
             "Odebrać na własnej antenie zdjęcia satelitarne NOAA albo sygnały z samolotów ADS-B",
             "Receive live NOAA weather satellite images or aircraft ADS-B signals on your own antenna",
             "SDR, fale radiowe i fizyka w praktyce", "SDR, radio waves & real-world physics", {"hardware": 4, "security": 1}),
            ("hardware", 1, "vibe", ["tech_hw", "other_tech"], "🔍", "VIBE CHECK", "VIBE CHECK",
             "Gdy zepsuje się stary pad albo ładowarka, od razu biorę śrubokręt i szukam co padło",
             "When a controller or charger breaks, I grab a screwdriver to find which component died",
             "Multimetr w ręku i czysta ciekawość", "Multimeter in hand & pure curiosity", {"hardware": 4, "energy": 1}),
            ("hardware", 1, "project", ["tech_hw", "mat_fiz"], "⌚", "WEARABLE TECH", "WEARABLE TECH",
             "Złożyć własny inteligentny zegarek lub opaskę mierzącą puls i kroki",
             "Assemble a custom wearable wristband tracking heart rate and motion",
             "Miniaturyzacja, baterie i czujniki", "Miniaturization, batteries & sensors", {"hardware": 4, "code": 1}),
            # Tier 2 Hardware
            ("hardware", 2, "followup", ["tech_hw", "mat_fiz"], "📟", "POGŁĘBIENIE • OSCYLOSKOP", "DEEP DIVE • SCOPE",
             "Oglądać przebiegi SPI, I2C i PWM na oscyloskopie, żeby złapać zakłócenia w układzie",
             "Probe live SPI, I2C, and PWM waveforms on an oscilloscope to hunt signal noise",
             "Diagnostyka sprzętu jak w laboratorium R&D", "R&D lab hardware debugging", {"hardware": 5}),
            ("hardware", 2, "followup", ["tech_hw"], "🏭", "POGŁĘBIENIE • PRZEMYSŁ 4.0", "DEEP DIVE • IIoT",
             "Podłączyć całą halę maszyn do chmury i sterować fabryką z jednego ekranu SCADA",
             "Wire an entire factory floor to the cloud and monitor it from one SCADA screen",
             "PLC, MQTT, czujniki przemysłowe i chmura", "PLCs, MQTT, industrial sensors & cloud", {"hardware": 3, "code": 2, "energy": 2}),
            ("hardware", 2, "followup", ["tech_hw", "mat_fiz"], "🔦", "POGŁĘBIENIE • ŚWIATŁOWODY", "DEEP DIVE • OPTICS",
             "Przesyłać dane wiązką lasera przez światłowód i badać optoelektronikę",
             "Transmit high-speed data through optical fibers and engineer optoelectronics",
             "Telekomunikacja z prędkością światła", "Telecom at the speed of light", {"hardware": 4, "energy": 1}),
            ("hardware", 2, "followup", ["tech_hw", "mat_inf"], "🧠", "POGŁĘBIENIE • EMBEDDED C", "DEEP DIVE • EMBEDDED",
             "Programować mikrokontroler STM32 bez gotowych bibliotek — bezpośrednio na rejestrach w C",
             "Program an STM32 bare-metal in C — flipping hardware registers directly",
             "Przerwania, DMA i zegary co do nanosekundy", "Interrupts, DMA & nanosecond timers", {"hardware": 4, "code": 3}),
            ("hardware", 2, "followup", ["tech_hw"], "🔬", "POGŁĘBIENIE • LUTOWANIE SMD", "DEEP DIVE • SMD",
             "Lutować mikroskopijne elementy SMD pod lupą za pomocą hot-aira i pasty lutowniczej",
             "Solder tiny SMD chips under magnification using hot air and solder paste",
             "Precyzja chirurga w elektronice", "Surgeon-level electronics precision", {"hardware": 5}),
            ("hardware", 2, "followup", ["tech_hw", "mat_fiz"], "📶", "POGŁĘBIENIE • 5G / LoRa", "DEEP DIVE • 5G / LoRa",
             "Zbudować sieć czujników LoRa przesyłającą dane na 10 kilometrów na jednej małej baterii",
             "Build a LoRa sensor link sending telemetry 10 km on a single tiny battery",
             "Daleki zasięg i ultra-niski pobór mocy", "Long range & ultra-low power", {"hardware": 4, "energy": 2}),
            ("hardware", 2, "followup", ["tech_hw"], "🎛️", "POGŁĘBIENIE • KICAD PCB", "DEEP DIVE • PCB",
             "Zaprojektować 4-warstwową płytkę PCB w KiCad i zamówić jej produkcję z fabryki",
             "Route a 4-layer PCB in KiCad and order real manufactured boards from a fab",
             "Od schematu do własnej zielonej płytki", "From schematic to custom manufactured board", {"hardware": 5, "code": 1}),
            ("hardware", 2, "followup", ["tech_hw", "mat_inf"], "🤖", "POGŁĘBIENIE • EDGE AI", "DEEP DIVE • EDGE AI",
             "Uruchomić rozpoznawanie głosu lub gestów bezpośrednio na małym chipie ESP32 bez internetu",
             "Run voice or gesture recognition directly on a tiny ESP32 chip with zero internet",
             "TinyML — sztuczna inteligencja w krzemie", "TinyML — AI running right on silicon", {"hardware": 4, "data": 2, "code": 2}),
            # Tier 3 Boss Hardware
            ("hardware", 3, "boss", ["tech_hw", "mat_fiz"], "💎", "BOSS LEVEL • FPGA", "BOSS LEVEL • FPGA",
             "Zaprojektować własny procesor CPU w języku Verilog/VHDL i uruchomić go na układzie FPGA",
             "Design your own custom CPU in Verilog/VHDL and run it live on an FPGA chip",
             "Nie piszesz programu — tworzysz sam procesor", "You don't write code—you build the processor", {"hardware": 5, "code": 2}),
            ("hardware", 3, "boss", ["tech_hw", "mat_fiz"], "🛰️", "BOSS LEVEL • CUBESAT", "BOSS LEVEL • CUBESAT",
             "Zaprojektować elektronikę i łączność radiową dla miniaturowego satelity CubeSat",
             "Engineer the avionics and radio telemetry board for a miniature CubeSat satellite",
             "Kosmiczna niezawodność i komunikacja orbitalna", "Space-grade reliability & orbital radio", {"hardware": 5, "energy": 2}),
            ("hardware", 3, "boss", ["tech_hw"], "⚡", "BOSS LEVEL • FALOWNIK", "BOSS LEVEL • INVERTER",
             "Zbudować od zera własny sterownik bezszczotkowego silnika BLDC (ESC) o mocy kilku kW",
             "Build a custom multi-kilowatt brushless BLDC motor controller (ESC) from scratch",
             "Energoelektronika, MOSFET-y i sterowanie FOC", "Power electronics, MOSFETs & FOC control", {"hardware": 4, "energy": 4}),
            ("hardware", 3, "boss", ["tech_hw"], "🩺", "BOSS LEVEL • BIO-SENSOR", "BOSS LEVEL • BIO-SENSOR",
             "Zbudować własny wzmacniacz EKG/EMG odczytujący impulsy elektryczne z Twoich mięśni",
             "Build a custom ECG/EMG bio-amplifier reading live electrical signals from your muscles",
             "Przetwarzanie słabych sygnałów analogowych", "Precision low-noise analog signal design", {"hardware": 5, "data": 1}),
            ("hardware", 3, "boss", ["tech_hw"], "📻", "BOSS LEVEL • RADAR", "BOSS LEVEL • RADAR",
             "Złożyć własny radar dopplerowski mierzący prędkość przejeżdżających aut na ulicy",
             "Assemble a DIY Doppler radar measuring the speed of passing cars down the street",
             "Mikrofale, FFT i przetwarzanie sygnałów", "Microwaves, FFT & real-time DSP", {"hardware": 5, "data": 2}),
            ("hardware", 3, "boss", ["tech_hw"], "🔋", "BOSS LEVEL • BMS", "BOSS LEVEL • BMS",
             "Zaprojektować inteligentny system balansowania ogniw litowych (BMS) z zabezpieczeniem termicznym",
             "Design an active lithium-cell Battery Management System (BMS) with thermal cutoffs",
             "Serce każdego pojazdu elektrycznego", "The safety brain of every EV", {"hardware": 4, "energy": 4}),

            # ==================== 3. MECH / ROBOTICS (21 cards) ====================
            ("mech", 1, "project", ["tech_hw", "mat_fiz", "other_tech"], "🤖", "ROBOTYKA PB", "PB ROBOTICS",
             "Zbudować autonomicznego łazika lub drona, który sam omija przeszkody",
             "Build an autonomous rover or drone that dodges obstacles by itself",
             "Silniki + czujniki + kod sterujący", "Motors + sensors + control code", {"mech": 4, "hardware": 2, "code": 2}),
            ("mech", 1, "project", ["tech_hw", "mat_fiz", "other_tech"], "🦾", "DRUK 3D + RUCH", "3D PRINT + MOTION",
             "Zaprojektować w 3D mechaniczne ramię, wydrukować je i sterować nim z telefonu",
             "CAD-model a mechanical arm, 3D print it, and control it from your phone",
             "Mechanika + elektronika w jednym", "Mechanics + electronics fused", {"mech": 4, "hardware": 2}),
            ("mech", 1, "project", ["mat_fiz", "tech_hw"], "🚁", "DRONY FPV", "FPV DRONES",
             "Złożyć od zera drona wyścigowego lub autonomicznego i dostroić jego stabilizację PID",
             "Assemble a custom racing or autonomous drone and tune its PID flight loops",
             "Aerodynamika, żyroskopy i bezszczotkowe silniki", "Aerodynamics, gyros & brushless motors", {"mech": 4, "hardware": 2, "energy": 1}),
            ("mech", 1, "vibe", ["tech_hw", "mat_fiz", "other_tech"], "⚙️", "VIBE CHECK", "VIBE CHECK",
             "Uwielbiam patrzeć na sprytne mechanizmy — przekładnie, przeguby, siłowniki i roboty w ruchu",
             "I love watching clever mechanisms — gears, linkages, actuators, and robots in motion",
             "Kiedy kod wprawia w ruch fizyczny świat", "When code moves the physical world", {"mech": 4, "hardware": 1}),
            ("mech", 1, "project", ["mat_fiz", "tech_hw"], "🏎️", "FORMULA STUDENT", "FORMULA STUDENT",
             "Projektować zawieszenie, aerodynamikę albo telemetrię do studenckiego bolidu wyścigowego",
             "Engineer suspension, aero, or telemetry for a student Formula race car",
             "Prawdziwy motorsport na uczelni (Cerber PB!)", "Real university motorsport (Cerber PB!)", {"mech": 4, "energy": 2, "hardware": 2}),
            ("mech", 1, "project", ["tech_hw", "other_tech"], "⚖️", "BALANSUJĄCY BOT", "SELF-BALANCING BOT",
             "Zbudować dwukołowego robota, który sam utrzymuje pion jak Segway dzięki żyroskopowi",
             "Build a two-wheeled robot that balances itself upright like a Segway using an IMU",
             "Fizyka odwróconego wahadła na żywo", "Inverted pendulum physics in action", {"mech": 4, "code": 2, "hardware": 2}),
            ("mech", 1, "project", ["tech_hw", "other_tech"], "🖨️", "WŁASNA DRUKARKA 3D", "CUSTOM 3D PRINTER",
             "Zbudować lub zmodyfikować szybką drukarkę 3D CoreXY drukującą z prędkością 400 mm/s",
             "Build or mod a high-speed CoreXY 3D printer ripping at 400 mm/s",
             "Silniki krokowe, kinematyka i Klipper", "Stepper motors, kinematics & Klipper", {"mech": 4, "hardware": 2}),
            # Tier 2 Mech
            ("mech", 2, "followup", ["mat_inf", "mat_fiz"], "👁️", "POGŁĘBIENIE • WIZJA", "DEEP DIVE • VISION",
             "Podpiąć kamerę i OpenCV do robota, żeby sam śledził cel i reagował w locie",
             "Hook a camera + OpenCV to a robot so it tracks moving targets live",
             "Wizja komputerowa + ROS 2 + C++", "Computer vision + ROS 2 + C++", {"mech": 3, "code": 3, "data": 2}),
            ("mech", 2, "followup", ["tech_hw", "mat_fiz"], "🦾", "POGŁĘBIENIE • BIONIKA", "DEEP DIVE • BIONICS",
             "Zaprojektować bioniczną dłoń reagującą na ruchy Twoich palców w czasie rzeczywistym",
             "Engineer a bionic robotic hand mirroring your own finger movements in real time",
             "Mechatronika, czujniki ugięcia i MedTech", "Mechatronics, flex sensors & MedTech", {"mech": 5, "hardware": 3}),
            ("mech", 2, "followup", ["tech_hw"], "🏭", "POGŁĘBIENIE • KUKA / ABB", "DEEP DIVE • COBOTS",
             "Programować 6-osiowe ramię robota przemysłowego, żeby układało detale co do 0.1 mm",
             "Program a 6-axis industrial robot arm to place parts with 0.1 mm precision",
             "Kinematyka odwrotna i automatyka fabryk", "Inverse kinematics & factory automation", {"mech": 4, "code": 2, "hardware": 2}),
            ("mech", 2, "followup", ["mat_fiz", "tech_hw"], "📐", "POGŁĘBIENIE • SYMULACJA CAD", "DEEP DIVE • FEA CAD",
             "Zrobić symulację wytrzymałości (MES) części w SolidWorks i odchudzić ją o 40% przed drukiem",
             "Run a stress simulation (FEA) in SolidWorks and cut part weight by 40% before printing",
             "Inżynieria jak w lotnictwie i F1", "Aerospace & F1-style structural design", {"mech": 5}),
            ("mech", 2, "followup", ["tech_hw", "mat_inf"], "🗺️", "POGŁĘBIENIE • LIDAR SLAM", "DEEP DIVE • SLAM",
             "Użyć skanera LiDAR, żeby robot sam narysował mapę nieznanego budynku i znalazł wyjście",
             "Use a LiDAR scanner so a robot maps an unknown building and navigates out solo",
             "Algorytmy SLAM i autonomiczna nawigacja", "SLAM algorithms & autonomous navigation", {"mech": 4, "code": 3, "data": 2}),
            ("mech", 2, "followup", ["tech_hw"], "🥊", "POGŁĘBIENIE • ROBO-SUMO", "DEEP DIVE • ROBO-SUMO",
             "Zbudować superszybkiego robota Sumo z magnesami dociskowymi i czujnikami krawędzi ringu",
             "Build a high-speed Sumo robot with downforce magnets and edge-detection sensors",
             "Słynna specjalność drużyny SumoMasters z PB!", "Signature specialty of PB's SumoMasters!", {"mech": 4, "hardware": 3}),
            ("mech", 2, "followup", ["tech_hw"], "🔧", "POGŁĘBIENIE • CNC", "DEEP DIVE • CNC",
             "Wyciąć własną aluminiową część na frezarce CNC na podstawie swojego modelu 3D",
             "Machine a custom aluminum part on a CNC mill straight from your 3D CAD file",
             "Od wirtualnego modelu do litego metalu", "From virtual CAD to solid machined metal", {"mech": 5}),
            ("mech", 2, "followup", ["mat_fiz", "code"], "🎮", "POGŁĘBIENIE • GAZEBO SIM", "DEEP DIVE • SIM",
             "Przetestować zachowanie roju 10 dronów w symulatorze fizycznym Gazebo zanim wzbiją się w powietrze",
             "Simulate a swarm of 10 autonomous drones in Gazebo physics before real flight",
             "Cyfrowe bliźniaki robotów w ROS 2", "Digital twin robotics in ROS 2", {"mech": 4, "code": 3}),
            # Tier 3 Boss Mech
            ("mech", 3, "boss", ["mat_fiz", "tech_hw"], "🪐", "BOSS LEVEL • MARS ROVER", "BOSS LEVEL • MARS ROVER",
             "Zaprojektować zawieszenie rocker-bogie i ramię badawcze dla łazika na zawody University Rover Challenge",
             "Engineer a rocker-bogie suspension and science arm for a Mars rover competition",
             "Legenda Wydziału Mechanicznego PB!", "The legend of PB Mechanical Faculty!", {"mech": 5, "hardware": 3, "code": 2}),
            ("mech", 3, "boss", ["mat_fiz", "tech_hw"], "🐕", "BOSS LEVEL • ROBO-PIES", "BOSS LEVEL • QUADRUPED",
             "Zbudować 4-nożnego robota kroczącego (jak Spot) z 12 siłownikami i kinematyką chodu",
             "Build a 12-DOF quadruped walking robot (like Spot) with real-time gait kinematics",
             "Najwyższy poziom mechatroniki i sterowania", "Peak mechatronics & dynamic control", {"mech": 5, "code": 3, "hardware": 3}),
            ("mech", 3, "boss", ["mat_fiz", "tech_hw"], "🚀", "BOSS LEVEL • RAKIETA", "BOSS LEVEL • ROCKETRY",
             "Zaprojektować aktywne lotki sterujące torem lotu rakiety eksperymentalnej z komputerem pokładowym",
             "Design active stabilizing fins and flight computer for an experimental rocket",
             "Aerodynamika + czujniki IMU + szybkie serwa", "Aerodynamics + IMU sensors + fast servos", {"mech": 5, "hardware": 3}),
            ("mech", 3, "boss", ["tech_hw"], "🦾", "BOSS LEVEL • EGZOSZKIELET", "BOSS LEVEL • EXOSKELETON",
             "Stworzyć wspomagany egzoszkielet ramienia odciążający człowieka przy podnoszeniu ciężarów",
             "Build a powered arm exoskeleton that amplifies human lifting strength",
             "Połączenie biomechaniki, silników i czujników", "Biomechanics, actuators & force sensors", {"mech": 5, "hardware": 2, "energy": 2}),
            ("mech", 3, "boss", ["tech_hw", "code"], "🛸", "BOSS LEVEL • VTOL", "BOSS LEVEL • VTOL",
             "Zbudować samolot pionowego startu (VTOL), który startuje jak dron, a potem leci jak odrzutowiec",
             "Engineer a tilt-rotor VTOL aircraft that hovers like a drone and cruises like a plane",
             "Przejście między trybem zawisu a lotem poziomym", "Hover-to-forward-flight control transition", {"mech": 5, "code": 3, "energy": 2}),
            ("mech", 3, "boss", ["tech_hw"], "🏭", "BOSS LEVEL • DARK FACTORY", "BOSS LEVEL • DARK FACTORY",
             "Zaprojektować w pełni autonomiczną mini-linię produkcyjną z robotem sortującym wizyjnie",
             "Architect a fully autonomous mini-factory cell with vision-guided robotic sorting",
             "Pełna automatyzacja od surowca do gotowego produktu", "End-to-end lights-out automation", {"mech": 4, "hardware": 3, "code": 2}),

            # ==================== 4. SECURITY / CYBER (21 cards) ====================
            ("security", 1, "project", ["mat_inf", "other_tech"], "🕵️", "MISJA CYBER", "CYBER MISSION",
             "Włamać się legalnie na serwer testowy i znaleźć lukę zanim zrobi to haker",
             "Legally break into a test server and patch the hole before attackers do",
             "Terminal Linuxa, sieci, CTF i adrenalina", "Linux terminal, networks & CTFs", {"security": 4, "code": 2}),
            ("security", 1, "vibe", ["mat_inf", "other_tech"], "🔓", "VIBE CHECK", "VIBE CHECK",
             "Zawsze zastanawiam się, jak obejść zabezpieczenie albo gdzie twórca systemu popełnił błąd",
             "I always wonder how a security lock can be bypassed or where the developer slipped up",
             "Myślenie 'outside the box' (White Hat)", "White-hat adversarial mindset", {"security": 4, "code": 1}),
            ("security", 1, "project", ["mat_inf", "other_tech"], "🔐", "KRYPTOGRAFIA", "CRYPTOGRAPHY",
             "Łamać szyfry, pisać własny komunikator end-to-end i rozumieć jak działa szyfrowanie w bankach",
             "Crack ciphers, code an end-to-end encrypted chat, and learn banking-grade crypto",
             "Matematyka + bezpieczeństwo danych", "Math + data privacy in action", {"security": 4, "data": 2}),
            ("security", 1, "project", ["mat_inf"], "🌐", "PENTESTY WEB", "WEB PENTESTING",
             "Testować bezpieczeństwo stron WWW (SQLi, XSS, CSRF) i pisać raporty jak etyczny haker",
             "Hunt web vulnerabilities (SQLi, XSS, CSRF) and write ethical pentest reports",
             "Burp Suite, HTTP i bezpieczeństwo aplikacji", "Burp Suite, HTTP & AppSec", {"security": 4, "code": 2}),
            ("security", 1, "project", ["mat_inf", "tech_hw"], "📶", "WI-FI & SIEĆ", "WI-FI & NETWORK",
             "Zbudować domowy lab sieciowy z firewallem, VPN-em i wykrywaniem intruzów w sieci Wi-Fi",
             "Build a home network lab with a firewall, VPN, and rogue-device Wi-Fi alerts",
             "Routing, pakiety i pełna kontrola nad siecią", "Routing, packets & network defense", {"security": 4, "hardware": 1}),
            ("security", 1, "project", ["mat_inf", "other_tech"], "🔎", "OSINT & ŚLEDZTWO", "OSINT & FORENSICS",
             "Prowadzić cyfrowe śledztwo (OSINT) i odtwarzać ślady ataku z ukrytych metadanych plików",
             "Run digital investigations (OSINT) and trace attacks from hidden file metadata",
             "Cyber-detektywistyka i analiza śladów", "Cyber detective work & digital clues", {"security": 4}),
            ("security", 1, "vibe", ["mat_inf"], "🐧", "LINUX POWER", "LINUX POWER",
             "Wolę czarny ekran terminala Linuxa i skrypty Bash niż przeklikiwanie się przez okienka",
             "I prefer a black Linux terminal and Bash scripts over clicking through GUI menus",
             "Szybkość, automatyzacja i kontrola", "Speed, scripting & total control", {"security": 3, "code": 3}),
            # Tier 2 Security
            ("security", 2, "followup", ["mat_inf"], "🦈", "POGŁĘBIENIE • WIRESHARK", "DEEP DIVE • WIRESHARK",
             "Przechwytywać pakiety w Wiresharku i wyłapać ukryte hasło albo złośliwy ruch w sieci",
             "Capture live packets in Wireshark and spot hidden credentials or malware traffic",
             "Blue Team, forensics i analiza protokołów", "Blue Team, forensics & protocol dissection", {"security": 5, "code": 1}),
            ("security", 2, "followup", ["mat_inf"], "🧬", "POGŁĘBIENIE • REVERSE ENG", "DEEP DIVE • REVERSING",
             "Rozłożyć skompilowany program w Ghidrze na asembler, żeby odkryć ukryty klucz licencyjny",
             "Disassemble a compiled binary in Ghidra to uncover a hidden secret key",
             "Inżynieria wsteczna i analiza malware'u", "Reverse engineering & malware analysis", {"security": 5, "code": 2}),
            ("security", 2, "followup", ["mat_inf", "tech_hw"], "🔌", "POGŁĘBIENIE • HARDWARE HACK", "DEEP DIVE • HW HACK",
             "Podpiąć się pod złącze UART/JTAG na płytce routera i zrzucić jego firmware do analizy",
             "Hook onto a router's UART/JTAG pins and dump its firmware for security analysis",
             "Gdzie cyberbezpieczeństwo spotyka elektronikę", "Where cybersecurity meets hardware", {"security": 4, "hardware": 3}),
            ("security", 2, "followup", ["mat_inf"], "🛡️", "POGŁĘBIENIE • RED VS BLUE", "DEEP DIVE • RED VS BLUE",
             "Brać udział w bitwach Red Team vs Blue Team — bronić serwera przed atakami na żywo",
             "Compete in live Red Team vs Blue Team drills — defending servers under active attack",
             "Praca pod presją i szybkie łatanie luk", "High-stakes defense & rapid patching", {"security": 5, "code": 1}),
            ("security", 2, "followup", ["mat_inf"], "☁️", "POGŁĘBIENIE • CLOUD SEC", "DEEP DIVE • CLOUD SEC",
             "Zabezpieczać klastry chmurowe i wykrywać wycieki kluczy API zanim zrobią to boty",
             "Harden cloud clusters and catch leaked API keys before automated bots find them",
             "DevSecOps i nowoczesna infrastruktura", "DevSecOps & modern cloud defense", {"security": 4, "code": 2}),
            ("security", 2, "followup", ["mat_inf"], "🔑", "POGŁĘBIENIE • ZERO TRUST", "DEEP DIVE • ZERO TRUST",
             "Wdrożyć uwierzytelnianie kryptograficzne (Passkeys / JWT) odporne na phishing",
             "Implement cryptographic Passkey / JWT auth resistant to phishing attacks",
             "Bezpieczeństwo tożsamości w sieci", "Modern identity & auth security", {"security": 4, "code": 2}),
            ("security", 2, "followup", ["mat_inf", "tech_hw"], "📻", "POGŁĘBIENIE • RF REPLAY", "DEEP DIVE • RF SEC",
             "Zbadać jak działają bezprzewodowe piloty i kluczyki samochodowe oraz jak chroni je rolling-code",
             "Analyze wireless key-fob signals and learn how rolling codes stop replay attacks",
             "Bezpieczeństwo systemów bezprzewodowych", "Wireless & automotive security", {"security": 4, "hardware": 2}),
            ("security", 2, "followup", ["mat_inf"], "🐍", "POGŁĘBIENIE • EXPLOIT DEV", "DEEP DIVE • EXPLOITS",
             "Pisać własne skrypty w Pythonie automatyzujące skanowanie podatności w sieci testowej",
             "Write custom Python scripts automating vulnerability discovery in a sandbox",
             "Automatyzacja pentestów", "Automated offensive security tooling", {"security": 4, "code": 3}),
            # Tier 3 Boss Security
            ("security", 3, "boss", ["mat_inf"], "🏴‍☠️", "BOSS LEVEL • ZERO-DAY", "BOSS LEVEL • ZERO-DAY",
             "Znaleźć nieznaną wcześniej podatność (0-day) w oprogramowaniu open-source i zgłosić łatkę",
             "Discover a brand-new vulnerability in open-source software and submit a responsible patch",
             "Elita światowego cyberbezpieczeństwa", "The elite tier of global cybersecurity", {"security": 5, "code": 3}),
            ("security", 3, "boss", ["mat_inf"], "💣", "BOSS LEVEL • BUFFER OVERFLOW", "BOSS LEVEL • BINARY",
             "Zrozumieć przepełnienie bufora (Buffer Overflow) na stosie i jak nowoczesne systemy je blokują",
             "Master stack buffer overflows and how ASLR/DEP defenses stop memory corruption",
             "Niskopoziomowe bezpieczeństwo pamięci", "Low-level memory exploitation & defense", {"security": 5, "code": 3}),
            ("security", 3, "boss", ["mat_inf"], "🏛️", "BOSS LEVEL • SOC COMMAND", "BOSS LEVEL • SOC",
             "Zbudować własny system SIEM zbierający logi z 20 maszyn i wykrywający włamanie w 5 sekund",
             "Build a mini-SIEM aggregating logs from 20 machines and alerting on intrusions in 5s",
             "Centrum operacyjne bezpieczeństwa (SOC)", "Security Operations Center architecture", {"security": 5, "data": 2}),
            ("security", 3, "boss", ["mat_inf"], "🔐", "BOSS LEVEL • ZERO-KNOWLEDGE", "BOSS LEVEL • ZK PROOFS",
             "Użyć dowodów z wiedzą zerową (Zero-Knowledge Proofs), by udowodnić hasło bez wysyłania go",
             "Use Zero-Knowledge Proofs to verify a secret without ever revealing the secret itself",
             "Kryptografia nowej generacji", "Next-generation applied cryptography", {"security": 5, "data": 3}),
            ("security", 3, "boss", ["mat_inf", "tech_hw"], "🏭", "BOSS LEVEL • ICS / SCADA", "BOSS LEVEL • ICS SEC",
             "Chronić elektrownie i wodociągi przed cyberatakami na sterowniki przemysłowe PLC",
             "Defend power grids and water plants from cyberattacks targeting industrial PLCs",
             "Bezpieczeństwo infrastruktury krytycznej", "Critical infrastructure cyber defense", {"security": 5, "hardware": 2, "energy": 2}),
            ("security", 3, "boss", ["mat_inf"], "🏆", "BOSS LEVEL • FINAŁ CTF", "BOSS LEVEL • CTF FINALS",
             "Poprowadzić drużynę z PB w ogólnopolskim finale CTF i zdobyć podium w 8-godzinnym maratonie",
             "Lead a PB student squad in a national CTF finals marathon and take the podium",
             "Praca zespołowa i czysta wiedza techniczna", "Teamwork & deep technical mastery", {"security": 5, "code": 2}),

            # ==================== 5. DATA / AI / APPLIED MATH (21 cards) ====================
            ("data", 1, "project", ["mat_inf", "mat_fiz"], "🧠", "PROJEKT AI", "AI PROJECT",
             "Wytrenować własny model AI, który rozpoznaje obiekty lub gesty z kamery na żywo",
             "Train your own AI model that recognizes objects or hand gestures live from a webcam",
             "Python, sieci neuronowe i realne dane", "Python, neural nets & real datasets", {"data": 4, "code": 2}),
            ("data", 1, "vibe", ["mat_inf", "mat_fiz"], "📊", "VIBE CHECK", "VIBE CHECK",
             "Matma to dla mnie supermoc — lubię rozumieć, DLACZEGO algorytm działa, a nie tylko klikać",
             "Math is a superpower — I love understanding WHY an algorithm works under the hood",
             "Optymalizacja, statystyka i czysta logika", "Optimization, stats & pure logic", {"data": 4, "code": 1}),
            ("data", 1, "project", ["mat_inf", "other_tech"], "🎵", "ALGORYTM SPOTIFY", "SPOTIFY ENGINE",
             "Zbudować własny system rekomendacji polecający muzykę lub filmy lepiej niż algorytm",
             "Build a recommendation engine suggesting music or movies better than mainstream apps",
             "Wektory podobieństwa i dane użytkowników", "Embedding vectors & user similarity", {"data": 4, "code": 2}),
            ("data", 1, "project", ["mat_fiz", "mat_inf"], "🎲", "SYMULACJE", "SIMULATIONS",
             "Napisać symulację Monte Carlo przewidującą wyniki turnieju albo korki w Białymstoku",
             "Write a Monte Carlo simulation predicting tournament odds or city traffic jams",
             "Prawdopodobieństwo i modelowanie świata", "Probability & real-world modeling", {"data": 4, "code": 2}),
            ("data", 1, "project", ["mat_inf", "other_tech"], "🗣️", "LOKALNY ASYSTENT AI", "LOCAL AI AGENT",
             "Uruchomić model językowy lokalnie na swoim PC bez wysyłania danych w chmurę",
             "Run an open-weights LLM locally on your own PC with zero cloud dependency",
             "Python, RAG i własna baza wiedzy", "Python, RAG & custom knowledge base", {"data": 4, "code": 2}),
            ("data", 1, "project", ["mat_fiz", "other_tech"], "🩺", "AI W MEDYCYNIE", "MEDICAL AI",
             "Wytrenować sieć neuronową pomagającą lekarzom wykrywać zmiany na zdjęciach RTG",
             "Train a neural network helping doctors spot anomalies on medical X-ray scans",
             "Sztuczna inteligencja ratująca zdrowie", "AI making real healthcare impact", {"data": 4, "code": 1}),
            ("data", 1, "vibe", ["mat_inf", "mat_fiz"], "📈", "DATA STORY", "DATA STORY",
             "Lubię brać ogromny, chaotyczny plik z milionem wierszy i wyciągać z niego ukryte wzorce",
             "I love taking a chaotic dataset with a million rows and uncovering hidden patterns",
             "Detektyw danych + Python/SQL", "Data detective + Python/SQL", {"data": 4, "code": 1}),
            # Tier 2 Data
            ("data", 2, "followup", ["mat_inf", "mat_fiz"], "🔥", "POGŁĘBIENIE • PYTORCH", "DEEP DIVE • PYTORCH",
             "Zbudować architekturę sieci neuronowej od zera w PyTorch i śledzić spadek funkcji straty",
             "Build a neural network architecture from scratch in PyTorch and tune its loss curve",
             "Gradienty, tensory i trenowanie na GPU", "Gradients, tensors & GPU training", {"data": 5, "code": 2}),
            ("data", 2, "followup", ["mat_fiz", "mat_inf"], "🧭", "POGŁĘBIENIE • OPTYMALIZACJA", "DEEP DIVE • OPTIMIZATION",
             "Napisać algorytm genetyczny lub grafowy wyznaczający najszybszą trasę dla 50 kurierów",
             "Code a genetic or graph algorithm finding the fastest route for 50 delivery vans",
             "Matematyka dyskretna i oszczędność milionów", "Discrete math & real-world efficiency", {"data": 5, "code": 2}),
            ("data", 2, "followup", ["mat_inf", "mat_fiz"], "💹", "POGŁĘBIENIE • QUANT / FINTECH", "DEEP DIVE • QUANT",
             "Modelować ryzyko finansowe i testować strategie algorytmiczne na danych historycznych",
             "Model financial risk and backtest algorithmic strategies on historical market data",
             "Stochastyka, statystyka i Python", "Stochastic modeling, stats & Python", {"data": 5, "code": 1}),
            ("data", 2, "followup", ["mat_inf"], "👁️", "POGŁĘBIENIE • YOLO VISION", "DEEP DIVE • YOLO",
             "Wytrenować własny detektor YOLO śledzący piłkę i zawodników na nagraniu meczu",
             "Train a custom YOLO object detector tracking the ball and players in match footage",
             "Analiza wideo w czasie rzeczywistym", "Real-time sports video analytics", {"data": 4, "code": 2, "mech": 1}),
            ("data", 2, "followup", ["mat_fiz"], "🌊", "POGŁĘBIENIE • RÓWNANIA", "DEEP DIVE • PDE SIM",
             "Symulować przepływ powietrza wokół skrzydła albo rozchodzenie się ciepła w silniku",
             "Simulate airflow over a wing or heat dissipation inside an electric motor",
             "Matematyka stosowana w inżynierii", "Applied math powering engineering", {"data": 5, "mech": 2}),
            ("data", 2, "followup", ["mat_inf"], "📚", "POGŁĘBIENIE • RAG SEARCH", "DEEP DIVE • RAG",
             "Zbudować wyszukiwarkę semantyczną po 1000 PDF-ów rozumiejącą sens pytania, a nie tylko słowa",
             "Build a semantic search engine over 1,000 PDFs understanding meaning, not just keywords",
             "Embeddingi i bazy wektorowe", "Embeddings & vector databases", {"data": 4, "code": 3}),
            ("data", 2, "followup", ["mat_inf", "mat_fiz"], "🎮", "POGŁĘBIENIE • RL AGENT", "DEEP DIVE • RL",
             "Nauczyć agenta Reinforcement Learning przechodzić poziom gry metodą prób i błędów",
             "Train a Reinforcement Learning agent to beat a game level through trial and reward",
             "AI uczące się przez działanie", "AI learning through interaction", {"data": 5, "code": 2}),
            ("data", 2, "followup", ["mat_fiz"], "🔐", "POGŁĘBIENIE • KRZYWE ELIPTYCZNE", "DEEP DIVE • ECC MATH",
             "Zgłębić teorię liczb i krzywe eliptyczne stojące za bezpieczeństwem całego internetu",
             "Dive into number theory and elliptic curves securing the entire modern internet",
             "Czysta matematyka w służbie cyberbezpieczeństwa", "Pure math powering cybersecurity", {"data": 4, "security": 3}),
            # Tier 3 Boss Data
            ("data", 3, "boss", ["mat_inf", "mat_fiz"], "🧬", "BOSS LEVEL • TRANSFORMER", "BOSS LEVEL • TRANSFORMER",
             "Zaimplementować mechanizm Self-Attention i mini-Transformer w czystym NumPy/PyTorch",
             "Implement Self-Attention and a mini-Transformer from scratch in NumPy/PyTorch",
             "Zrozumieć architekturę stojącą za nowoczesnym AI", "Master the architecture behind modern AI", {"data": 5, "code": 3}),
            ("data", 3, "boss", ["mat_inf", "mat_fiz"], "🏅", "BOSS LEVEL • KAGGLE MEDAL", "BOSS LEVEL • KAGGLE",
             "Wystartować w światowym konkursie Kaggle i przebić się do top 5% najlepszych modeli",
             "Compete in a global Kaggle challenge and climb into the top 5% leaderboard",
             "Feature engineering, ensembling i walka o 0.001", "Feature engineering & leaderboard grind", {"data": 5, "code": 2}),
            ("data", 3, "boss", ["mat_fiz"], "🌪️", "BOSS LEVEL • DIGITAL TWIN", "BOSS LEVEL • TWIN",
             "Stworzyć matematyczny cyfrowy bliźniak farmy wiatrowej przewidujący produkcję energii co 15 min",
             "Build a mathematical digital twin of a wind farm forecasting power every 15 mins",
             "Modelowanie + dane + zielona energia", "Modeling + telemetry + clean energy", {"data": 5, "energy": 3}),
            ("data", 3, "boss", ["mat_inf", "mat_fiz"], "🧠", "BOSS LEVEL • NEURO-AI", "BOSS LEVEL • BCI",
             "Analizować sygnały fal mózgowych EEG za pomocą uczenia maszynowego, by sterować kursorem",
             "Decode EEG brainwave signals with machine learning to move a cursor hands-free",
             "Interfejs mózg-komputer (BCI)", "Brain-Computer Interface (BCI) ML", {"data": 5, "hardware": 2}),
            ("data", 3, "boss", ["mat_fiz"], "📈", "BOSS LEVEL • ALGO ENGINE", "BOSS LEVEL • QUANT SYS",
             "Zaprojektować silnik optymalizacji portfela i wyceny opcji w czasie rzeczywistym",
             "Architect a real-time portfolio optimization and derivatives pricing engine",
             "Matematyka finansowa na poziomie pro", "Pro-level quantitative finance math", {"data": 5, "code": 2}),
            ("data", 3, "boss", ["mat_inf"], "🚀", "BOSS LEVEL • MLOPS PIPELINE", "BOSS LEVEL • MLOPS",
             "Wdrożyć model AI, który sam się dotrenowuje na nowych danych i monitoruje dryf predykcji",
             "Deploy a self-updating ML pipeline with automated drift detection and retraining",
             "Sztuczna inteligencja gotowa na produkcję", "Production-grade AI systems", {"data": 4, "code": 3}),

            # ==================== 6. ENERGY / EV / POWER (21 cards) ====================
            ("energy", 1, "project", ["mat_fiz", "tech_hw"], "⚡", "PRZYSZŁOŚĆ EV", "EV FUTURE",
             "Złożyć napęd elektryczny, pakiet baterii albo stację szybkiego ładowania EV",
             "Engineer an electric drivetrain, battery pack, or fast-charging EV station",
             "Duże prądy, realna moc, zero spalin", "Real power, smart batteries, zero exhaust", {"energy": 4, "hardware": 2, "mech": 1}),
            ("energy", 1, "project", ["mat_fiz", "other_tech"], "☀️", "GREEN TECH", "GREEN TECH",
             "Zaprojektować off-gridowy dom zasilany słońcem i inteligentnym magazynem energii",
             "Design an off-grid smart house powered by solar panels and intelligent batteries",
             "Twarda inżynieria zamiast gadania", "Real climate engineering", {"energy": 4, "hardware": 1, "data": 1}),
            ("energy", 1, "project", ["tech_hw", "mat_fiz"], "🏠", "SMART BUILDING", "SMART BUILDING",
             "Zautomatyzować cały budynek (KNX/IoT), żeby sam oszczędzał prąd i ogrzewanie",
             "Automate a whole building (KNX/IoT) so it optimizes lighting, HVAC, and power solo",
             "Inteligentne budynki przyszłości", "Intelligent buildings of tomorrow", {"energy": 4, "hardware": 2}),
            ("energy", 1, "project", ["mat_fiz", "tech_hw"], "🚲", "CUSTOM E-BIKE", "CUSTOM E-BIKE",
             "Przerobić zwykły rower na mocnego elektryka z odzyskiem energii przy hamowaniu",
             "Convert a regular bike into a high-torque e-bike with regenerative braking",
             "Silniki w piaście, sterowniki i ogniwa 18650", "Hub motors, controllers & 18650 cells", {"energy": 4, "mech": 2, "hardware": 2}),
            ("energy", 1, "vibe", ["mat_fiz", "tech_hw"], "🔋", "VIBE CHECK", "VIBE CHECK",
             "Kręci mnie praca z prawdziwą mocą — silniki, transformatory, baterie i sieci zasilające miasta",
             "I love working with real power — motors, transformers, batteries, and city power grids",
             "Konkretny zawód inżyniera na dekady", "Rock-solid engineering career for decades", {"energy": 4, "hardware": 1}),
            ("energy", 1, "project", ["mat_fiz", "other_tech"], "🌬️", "TURBINA WIATROWA", "WIND TURBINE",
             "Zaprojektować łopaty i generator domowej turbiny wiatrowej ładującej bank energii",
             "Design the blades and generator of a micro wind turbine charging a battery bank",
             "Aerodynamika + elektromagnetyzm", "Aerodynamics + electromagnetism", {"energy": 4, "mech": 2}),
            ("energy", 1, "vibe", ["tech_hw", "mat_fiz"], "🤝", "STUDIA DUALNE", "DUAL STUDY",
             "Chcę łączyć studia na PB z płatną praktyką bezpośrednio w nowoczesnej firmie z branży",
             "I want to combine PB studies with paid hands-on work directly inside an industry company",
             "Elektrotechnika — studia dualne na WE PB!", "Electrical Engineering Dual Study at PB!", {"energy": 4, "hardware": 2}),
            # Tier 2 Energy
            ("energy", 2, "followup", ["mat_fiz", "tech_hw"], "🚘", "POGŁĘBIENIE • CAN BUS EV", "DEEP DIVE • CAN BUS",
             "Odczytywać na żywo temperaturę ogniw, obroty silnika i moc z magistrali CAN Bus w aucie EV",
             "Read live cell temps, motor RPM, and kilowatt draw off an EV's CAN Bus",
             "Diagnostyka i telemetria pojazdów elektrycznych", "EV telemetry & diagnostics", {"energy": 4, "hardware": 3, "code": 1}),
            ("energy", 2, "followup", ["mat_fiz", "tech_hw"], "⚡", "POGŁĘBIENIE • WYSOKIE NAPIĘCIA", "DEEP DIVE • HV LAB",
             "Testować izolatory i wyładowania elektryczne w hali wysokich napięć na Wydziale Elektrycznym",
             "Test insulators and high-voltage arcs inside PB's High-Voltage Engineering Hall",
             "Fizyka wyładowań i bezpieczeństwo sieci", "High-voltage physics & grid safety", {"energy": 5, "hardware": 2}),
            ("energy", 2, "followup", ["mat_fiz", "data"], "🌐", "POGŁĘBIENIE • SMART GRID", "DEEP DIVE • SMART GRID",
             "Bilansować inteligentną sieć energetyczną reagującą w sekundę na chmury nad farmą PV",
             "Balance a smart power grid reacting in seconds when clouds pass over solar farms",
             "Algorytmy + magazyny energii BESS", "Smart algorithms + BESS battery storage", {"energy": 5, "data": 2}),
            ("energy", 2, "followup", ["tech_hw", "mat_fiz"], "🔌", "POGŁĘBIENIE • ŁADOWARKA DC", "DEEP DIVE • FAST CHARGER",
             "Projektować energoelektronikę szybkiej ładowarki EV ładującej auto w 15 minut",
             "Design the power electronics of an ultra-fast DC charger topping up an EV in 15 mins",
             "Przetwornice wysokiej mocy i chłodzenie", "High-power converters & thermal design", {"energy": 5, "hardware": 3}),
            ("energy", 2, "followup", ["mat_fiz"], "🌡️", "POGŁĘBIENIE • TERMOWIZJA", "DEEP DIVE • THERMAL",
             "Szukać strat energii w budynkach i rozdzielniach za pomocą kamery termowizyjnej",
             "Hunt heat leaks in buildings and overloaded switchgear using a thermal camera",
             "Audyt energetyczny i efektywność", "Energy auditing & efficiency", {"energy": 4, "hardware": 1}),
            ("energy", 2, "followup", ["tech_hw"], "🏗️", "POGŁĘBIENIE • AUTOCAD EL", "DEEP DIVE • CAD POWER",
             "Projektować kompletne instalacje elektryczne dla biurowców i hal produkcyjnych w CAD",
             "Draft complete electrical power systems for office towers and factories in CAD",
             "Uprawnienia budowlane i wielkie inwestycje", "Licensed design & major infrastructure", {"energy": 5}),
            ("energy", 2, "followup", ["mat_fiz", "tech_hw"], "🧲", "POGŁĘBIENIE • SILNIK AXIAL", "DEEP DIVE • AXIAL MOTOR",
             "Zaprojektować kompaktowy silnik elektryczny o strumieniu osiowym (axial flux) jak w supersamochodach",
             "Design a compact axial-flux electric motor with supercar power-to-weight ratio",
             "Pole magnetyczne, uzwojenia i wysoka sprawność", "Magnetic flux, windings & peak efficiency", {"energy": 5, "mech": 3}),
            ("energy", 2, "followup", ["mat_fiz", "code"], "📊", "POGŁĘBIENIE • LICZNIKI IOT", "DEEP DIVE • SMART METER",
             "Zbudować inteligentny licznik energii analizujący zużycie każdego urządzenia w domu w czasie rzeczywistym",
             "Build a smart energy meter identifying every appliance's power draw in real time",
             "Przekładniki prądowe + ESP32 + wykresy", "Current clamps + ESP32 + live analytics", {"energy": 4, "hardware": 3, "code": 2}),
            # Tier 3 Boss Energy
            ("energy", 3, "boss", ["mat_fiz", "tech_hw"], "🏎️", "BOSS LEVEL • NAPĘD BOLIDU", "BOSS LEVEL • EV RACE",
             "Zaprojektować kompletny układ napędowy i akumulatorowy dla elektrycznego bolidu wyścigowego",
             "Engineer the complete electric powertrain and battery pack for a Formula race car",
             "Maksymalna moc przy minimalnej masie", "Peak kilowatt output at minimum weight", {"energy": 5, "mech": 3, "hardware": 3}),
            ("energy", 3, "boss", ["mat_fiz"], "🏙️", "BOSS LEVEL • MIKROSIEĆ", "BOSS LEVEL • MICROGRID",
             "Zaprojektować autonomiczną mikrosieć zasilającą cały kampus uczelni z OZE i magazynów energii",
             "Architect an autonomous campus microgrid powered by renewables and grid-scale batteries",
             "Niezależność energetyczna w skali makro", "Macro-scale energy independence", {"energy": 5, "data": 2}),
            ("energy", 3, "boss", ["mat_fiz", "tech_hw"], "🔋", "BOSS LEVEL • V2G", "BOSS LEVEL • V2G",
             "Stworzyć system Vehicle-to-Grid (V2G), w którym zaparkowane auta elektryczne stabilizują sieć kraju",
             "Build a Vehicle-to-Grid (V2G) controller letting parked EVs stabilize the national grid",
             "Dwukierunkowe falowniki i inteligentna sieć", "Bidirectional inverters & smart grid", {"energy": 5, "hardware": 2, "code": 2}),
            ("energy", 3, "boss", ["mat_fiz", "tech_hw"], "📡", "BOSS LEVEL • WIRELESS POWER", "BOSS LEVEL • WPT",
             "Zaprojektować indukcyjne ładowanie bezprzewodowe o wysokiej sprawności dla robotów i pojazdów",
             "Engineer high-efficiency wireless inductive charging pads for robots and EVs",
             "Rezonans magnetyczny bez żadnych kabli", "Magnetic resonance with zero cables", {"energy": 5, "hardware": 3}),
            ("energy", 3, "boss", ["mat_fiz"], "🧪", "BOSS LEVEL • WODÓR", "BOSS LEVEL • HYDROGEN",
             "Połączyć farmę fotowoltaiczną z elektrolizerem produkującym zielony wodór i ogniwem paliwowym",
             "Couple a solar array to a green-hydrogen electrolyzer and fuel-cell backup system",
             "Technologie energetyczne przyszłości", "Next-gen clean energy storage", {"energy": 5, "mech": 1}),
            ("energy", 3, "boss", ["mat_fiz", "tech_hw"], "🖥️", "BOSS LEVEL • DATA CENTER", "BOSS LEVEL • DATA CENTER",
             "Zaprojektować gwarantowane zasilanie (UPS, agregaty, chłodzenie) dla wielkiego centrum danych AI",
             "Engineer redundant uninterruptible power & cooling for a hyperscale AI data center",
             "99.999% dostępności i megawaty mocy", "99.999% uptime & megawatt power design", {"energy": 5, "hardware": 2}),
        ]

        assert len(raw_cards) >= 120, f"Expected 120+ cards, got {len(raw_cards)}"
        seen_slugs = set()

        for idx, item in enumerate(raw_cards, start=1):
            trait, tier, ctype, pfit, emoji, tag_pl, tag_en, pr_pl, pr_en, sub_pl, sub_en, w = item
            slug = f"t{tier}-{trait}-{idx}"
            assert slug not in seen_slugs
            seen_slugs.add(slug)
            SwipeCard.objects.create(
                slug=slug,
                order=idx,
                tier=tier,
                card_type=ctype,
                primary_trait=trait,
                profile_fit=pfit,
                emoji=emoji,
                tag_pl=tag_pl,
                tag_en=tag_en,
                prompt_pl=pr_pl,
                prompt_en=pr_en,
                subtext_pl=sub_pl,
                subtext_en=sub_en,
                weights=w,
            )

        quotes = [
            ("Każdy inżynier zaczynał od jednej mrugającej diody LED. Zacznij dzisiaj.",
             "Every great engineer started with one blinking LED. Start today."),
            ("Nie czekaj na indeks — Twój pierwszy projekt może powstać jeszcze w ten weekend.",
             "Don't wait for university — your first real build can happen this weekend."),
            ("Brzydki prototyp, który działa > idealny pomysł tylko w Twojej głowie.",
             "An ugly prototype that works > a perfect idea trapped in your head."),
            ("Świat należy do ludzi, którzy budują, a nie tylko scrollują.",
             "The future belongs to people who build, not people who only scroll."),
            ("Zepsułeś kod albo spaliłeś rezystor? Gratulacje, właśnie nauczyłeś się więcej niż z 5 wykładów.",
             "Broke your code or fried a resistor? Congrats—you just learned more than 5 lectures."),
            ("Nie musisz wiedzieć wszystkiego przed startem. Wystarczy ciekawość i pierwszy krok.",
             "You don't need to know everything before starting. Curiosity beats perfection."),
            ("Jeden mały projekt w portfolio otwiera więcej drzwi niż tysiąc ocen.",
             "One small project you actually built opens more doors than perfection."),
            ("Od pierwszej linijki kodu do łazika marsjańskiego — najtrudniej kliknąć Run.",
             "From line one of code to a Mars rover—the hardest part is hitting Run."),
            ("Twoja przyszła ekipa z koła naukowego na PB już czeka na ludzi, którym się chce.",
             "Your future PB student lab crew is waiting for builders who just show up and try."),
            ("Nie pytaj czy dasz radę — odpal symulator albo edytor i sprawdź w 15 minut.",
             "Don't wonder if you're ready—open a simulator or editor and test an idea in 15 minutes."),
        ]

        for pl, en in quotes:
            MotivationMessage.objects.create(text_pl=pl, text_en=en)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded 11 PB majors with starter toolkits, {len(raw_cards)} diverse swipe cards, and {len(quotes)} quotes!"
            )
        )
