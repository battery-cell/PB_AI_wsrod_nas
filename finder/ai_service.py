import json
import os


PROFILES = {
    "mat_inf": {
        "emoji": "💻",
        "name_pl": "Mat-Inf / Technik Informatyk",
        "name_en": "Math-CS / IT Technician",
        "desc_pl": "Kod, algorytmy, sieci, bazy danych i matma rozszerzona.",
        "desc_en": "Code, algorithms, networking, databases, and advanced math.",
        "seed_scores": {"code": 1.2, "data": 0.8, "security": 0.6},
        "ai_context": "High school student from a Math-CS / IT Technician profile. Knows basic logic, but may STILL be a total beginner in the specific major matched (e.g. electronics, robotics, cybersecurity, or energy).",
    },
    "mat_fiz": {
        "emoji": "⚡",
        "name_pl": "Mat-Fiz (Liceum)",
        "name_en": "Math-Physics Track",
        "desc_pl": "Fizyka, wzory, mechanika, prąd i analityczne myślenie.",
        "desc_en": "Physics, formulas, mechanics, electricity, and analytical thinking.",
        "seed_scores": {"energy": 1.0, "mech": 0.9, "hardware": 0.7, "data": 0.6},
        "ai_context": "High school student from a Math-Physics profile. Good analytical intuition, but likely has little or no hands-on coding, soldering, or engineering lab experience yet.",
    },
    "tech_hw": {
        "emoji": "🔧",
        "name_pl": "Technik Elektronik / Mechatronik / Elektryk",
        "name_en": "Electronics / Mechatronics / Electrical Tech School",
        "desc_pl": "Lutownica, schematy, mikrokontrolery, PLC i praktyka w warsztacie.",
        "desc_en": "Soldering, circuits, microcontrollers, PLCs, and hands-on lab work.",
        "seed_scores": {"hardware": 1.3, "mech": 1.0, "energy": 0.8},
        "ai_context": "Vocational/technical high school student (electronics, mechatronics, or electrical). Likes practical builds, but may still be completely new to the specific matched major's software, math, or domain tools.",
    },
    "other_tech": {
        "emoji": "🚀",
        "name_pl": "Inny profil — wchodzę w Tech!",
        "name_en": "Other Profile — Breaking into Tech!",
        "desc_pl": "Biol-Chem, Human albo ogólny, ale kręci mnie technologia i budowanie.",
        "desc_en": "Non-tech school track, but excited to learn and start building.",
        "seed_scores": {},
        "ai_context": "Complete beginner from a non-tech high school profile. Zero assumed technical background — explain every concept with everyday analogies and warm encouragement.",
    },
}


def has_live_gemini_key():
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    return bool(key and key != "your-gemini-api-key-here")


def _extract_json(text):
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return json.loads(text)


def format_resources(major, lang="pl"):
    out = []
    for r in major.starter_resources or []:
        out.append({
            "title": r.get("title_pl") if lang == "pl" else r.get("title_en"),
            "desc": r.get("desc_pl") if lang == "pl" else r.get("desc_en"),
            "category": r.get("category_pl") if lang == "pl" else r.get("category_en"),
            "url": r.get("url", "https://kandydacipb.edu.pl/kierunki-studiow/"),
        })
    return out


def generate_ai_exercise(major, profile_key, lang="pl", round_num=1, liked_prompts=None):
    """
    Generates a beginner-friendly, self-contained 'first taste' lab exercise using Gemini API.
    Always includes a 20-second crash course, jargon buster, line-by-line snippet translation,
    a gentle hint, and a step-by-step post-answer explanation so complete beginners never feel lost.
    """
    profile = PROFILES.get(profile_key, PROFILES["other_tech"])
    liked_prompts = liked_prompts or []
    resources = format_resources(major, lang)

    if has_live_gemini_key():
        try:
            from google import genai

            client = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip())
            model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
            lang_name = (
                "Polish (natural, warm, beginner-friendly student tone — zero condescending jargon)"
                if lang == "pl"
                else "English (warm, clear, beginner-friendly student tone — zero gatekeeping)"
            )
            major_name = major.name_pl if lang == "pl" else major.name_en

            prompt = f"""
You are a friendly, encouraging student mentor at Politechnika Białostocka (PB).
Create Round #{round_num} of a beginner-first, "first taste" mini lab exercise so a high school student can experience what studying "{major_name}" ({major.faculty}) feels like — WITHOUT needing any prior skill in this major.

Student school profile: {profile['ai_context']}
Major tools/tech: {major.tools}
Things the student liked in the swipe deck: {', '.join(liked_prompts[:6]) or 'hands-on building'}
Output language: {lang_name}

CRITICAL BEGINNER-FRIENDLY RULES:
1. ASSUME ZERO PRIOR SKILL in "{major_name}". The student may have never seen this code, circuit, formula, or tool before!
2. TEACH BEFORE TESTING: Start with a 20-second plain-language `quick_explainer` using an everyday real-world analogy.
3. SELF-CONTAINED PUZZLE: The question MUST be 100% solvable using ONLY the `quick_explainer`, `jargon_buster`, and common sense — never require memorized syntax, formulas, or specialist knowledge.
4. DECODE ALL JARGON: Include 2-3 items in `jargon_buster` explaining every technical term or symbol used in the task.
5. TRANSLATE THE SNIPPET: Include `snippet_walkthrough` (2-4 short plain-language bullets explaining what each line of the snippet means in everyday words).
6. SAFETY NET + REAL LEARNING: Include a gentle `hint` (doesn't spoil the answer) AND a clear `deep_explanation` shown after they answer, walking step-by-step through WHY the right answer works and reassuring them that PB teaches this from scratch in Year 1.
7. Keep every sentence short, punchy, and scannable for short attention spans.

Return ONLY valid JSON matching this exact schema:
{{
  "lab_badge": "short 2-4 word badge, e.g. Lab #{round_num} • PB {major.faculty}",
  "zero_experience_note": "1 warm sentence reassuring them they don't need prior knowledge to try this.",
  "title": "punchy 4-8 word title",
  "quick_explainer": "2-3 crystal-clear sentences teaching the core idea with an everyday analogy BEFORE the challenge.",
  "jargon_buster": [
    {{"term": "technical word or symbol", "meaning": "simple 6-14 word everyday meaning"}},
    {{"term": "second term", "meaning": "simple 6-14 word everyday meaning"}}
  ],
  "briefing": "1-2 short sentences setting the fun scene in a PB lab.",
  "snippet": "3-5 line super-readable code, terminal log, circuit math, or sensor readout",
  "snippet_walkthrough": [
    "Line 1 -> plain-language translation",
    "Line 2 -> plain-language translation"
  ],
  "question": "1 crisp intuition-based question asking what they'd do next",
  "hint": "1 helpful nudge pointing them to the clue without revealing the answer letter",
  "options": [
    {{"label": "clear, readable option A", "correct": true, "feedback": "1-2 hyped sentences confirming why their intuition nailed it"}},
    {{"label": "clear, readable option B", "correct": false, "feedback": "1-2 kind sentences explaining gently what would happen instead"}},
    {{"label": "clear, readable option C", "correct": false, "feedback": "1-2 kind sentences explaining gently what would happen instead"}}
  ],
  "deep_explanation": "2-3 clear step-by-step sentences explaining WHY the correct answer works in plain language, and mentioning how PB teaches this from scratch in Semester 1.",
  "eli5_analogy": "2 super-simple everyday-life sentences re-explaining the whole puzzle as if to a curious friend who has never touched tech.",
  "weekend_spark": {{
    "title": "short catchy beginner mini-project title they can try this weekend",
    "steps": ["step 1 (under 12 words)", "step 2 (under 12 words)", "step 3 (under 12 words)"]
  }}
}}
"""
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config={"response_mime_type": "application/json", "temperature": 0.8},
            )
            parsed = _extract_json(response.text)
            if "options" in parsed and len(parsed["options"]) >= 2:
                parsed["ai_mode"] = "live"
                parsed["model_name"] = model_name
                parsed["starter_resources"] = resources
                return parsed
        except Exception as exc:
            fallback = _build_fallback(major, profile, lang, round_num)
            fallback["ai_mode"] = "fallback"
            fallback["ai_error"] = str(exc)[:140]
            fallback["starter_resources"] = resources
            return fallback

    fallback = _build_fallback(major, profile, lang, round_num)
    fallback["ai_mode"] = "demo"
    fallback["starter_resources"] = resources
    return fallback


def explain_simpler(major, profile_key, exercise_title, exercise_briefing, snippet, eli5_fallback="", lang="pl"):
    """
    On-demand 'Explain Even Simpler (ELI5)' helper if a beginner still feels stuck on the task.
    """
    profile = PROFILES.get(profile_key, PROFILES["other_tech"])
    major_name = major.name_pl if lang == "pl" else major.name_en

    if has_live_gemini_key():
        try:
            from google import genai

            client = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip())
            model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
            lang_name = "Polish" if lang == "pl" else "English"

            prompt = f"""
You are a super patient, friendly older student at Politechnika Białostocka helping a complete beginner understand a mini lab task for "{major_name}".
Student profile: {profile['ai_context']}
Task title: "{exercise_title}"
Task scene: "{exercise_briefing}"
Snippet: "{snippet}"
Language: {lang_name}

Rules:
- Explain what is happening using ONE super relatable everyday analogy (cooking, biking, video games, light switches, etc.).
- Zero unexplained technical words.
- Do NOT spoil the exact answer, just make the problem 100% click so they can solve it themselves with confidence!
- Keep it to 3 short, friendly sentences max.
Return ONLY valid JSON: {{"explanation": "..."}}
"""
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config={"response_mime_type": "application/json", "temperature": 0.7},
            )
            parsed = _extract_json(response.text)
            if parsed.get("explanation"):
                return {"explanation": parsed["explanation"], "ai_mode": "live"}
        except Exception:
            pass

    if eli5_fallback:
        return {"explanation": eli5_fallback, "ai_mode": "demo"}

    if lang == "pl":
        return {
            "explanation": f"Wyobraź sobie to bez żadnego żargonu: na kierunku {major_name} zawsze szukamy prostej przyczyny i skutku. Przeczytaj jeszcze raz 20-sekundową ściągawkę u góry i kliknij „Przetłumacz zapis na ludzki” pod ramką — od razu zobaczysz, która odpowiedź ma największy sens!",
            "ai_mode": "demo",
        }
    return {
        "explanation": f"Forget all the tech jargon for a second: on {major_name}, every lab task is just simple cause-and-effect. Re-read the 20-second crash course above and tap 'Plain-English translation' under the box—the logical choice will jump right out!",
        "ai_mode": "demo",
    }


def evaluate_custom_idea(major, profile_key, exercise_title, user_idea, lang="pl"):
    profile = PROFILES.get(profile_key, PROFILES["other_tech"])
    major_name = major.name_pl if lang == "pl" else major.name_en

    if has_live_gemini_key():
        try:
            from google import genai

            client = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip())
            model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
            lang_name = "Polish" if lang == "pl" else "English"

            prompt = f"""
You are a warm, encouraging student mentor at Politechnika Białostocka for "{major_name}".
Remember: the student is likely a complete beginner in this major — never make them feel silly if they guess or phrase things informally!
Student profile: {profile['ai_context']}
Lab challenge: "{exercise_title}"
Student's own idea/question: "{user_idea}"
Language: {lang_name}

Reply in 2-3 clear, friendly sentences:
1. Validate what's smart about their intuition (or gently explain in plain language if they're unsure/off-track).
2. Connect it to one real tool/concept they'll learn from scratch on "{major_name}" at PB.
Return ONLY valid JSON: {{"reply": "...", "xp_bonus": 40}}
"""
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config={"response_mime_type": "application/json", "temperature": 0.7},
            )
            parsed = _extract_json(response.text)
            return {
                "reply": parsed.get("reply", "Great engineering thinking!"),
                "xp_bonus": int(parsed.get("xp_bonus", 40)),
                "ai_mode": "live",
            }
        except Exception:
            pass

    first_tool = major.tools.split(",")[0].strip() if major.tools else "PB Labs"
    if lang == "pl":
        return {
            "reply": f"Super intuicja! Nawet jeśli dopiero zaczynasz, dokładnie takie pytania i pomysły są punktem wyjścia na kierunku {major_name} (w 1. semestrze poznasz to od zera, m.in. na przykładzie {first_tool}). Sprawdź darmowe narzędzia poniżej, żeby przetestować to bez ryzyka!",
            "xp_bonus": 35,
            "ai_mode": "demo",
        }
    return {
        "reply": f"Awesome instinct! Even if you're totally new to this, asking questions and testing ideas like yours is exactly how {major_name} starts in Semester 1 (using tools like {first_tool}). Tap any free tool below to try it out hands-on!",
        "xp_bonus": 35,
        "ai_mode": "demo",
    }


def _build_fallback(major, profile, lang, round_num):
    base = (major.fallback_exercise or {}).get(lang) or (major.fallback_exercise or {}).get("pl") or {}
    profile_name = profile["name_pl"] if lang == "pl" else profile["name_en"]
    default_zero_note = (
        f"Zero doświadczenia w tym kierunku? Spokojnie! Na PB uczysz się tego od 1. semestru — ta 20-sekundowa ściągawka pod profil „{profile_name}” wystarczy, żeby rozwiązać zadanie."
        if lang == "pl"
        else f"Zero experience in this major? Totally fine! PB teaches this from Semester 1 — this 20-second crash course for '{profile_name}' gives you everything you need."
    )
    return {
        "lab_badge": f"Lab #{round_num} • PB {major.faculty}",
        "zero_experience_note": base.get("zero_experience_note", default_zero_note),
        "title": base.get("title", major.name_pl if lang == "pl" else major.name_en),
        "quick_explainer": base.get("quick_explainer", ""),
        "jargon_buster": base.get("jargon_buster", []),
        "briefing": base.get("briefing", ""),
        "snippet": base.get("snippet", ""),
        "snippet_walkthrough": base.get("snippet_walkthrough", []),
        "question": base.get("question", ""),
        "hint": base.get("hint", ""),
        "options": base.get("options", []),
        "deep_explanation": base.get("deep_explanation", ""),
        "eli5_analogy": base.get("eli5_analogy", ""),
        "weekend_spark": base.get("weekend_spark", {"title": "", "steps": []}),
    }
