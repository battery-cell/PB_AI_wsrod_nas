# PB Maker Match v5 — Beginner-Friendly AI Lab Exercises, 126 Adaptive Cards & Starter Toolkit

A fast, mobile-first Django app for high school students exploring IT, electronics, robotics, mechatronics, and energy majors at **Politechnika Białostocka**.

## What's New in v5 (Built for Zero Prior Experience!)
1. **Teach Before Testing (`quick_explainer` + `jargon_buster`):** Every AI exercise (both Live Gemini AI and all 11 built-in offline exercises in PL & EN) now opens with a reassuring zero-experience banner, a **20-Second Crash Course** using everyday analogies, and a **Mini-Glossary** decoding every technical term or symbol before the student sees the question.
2. **Line-by-Line Plain-Language Translation (`snippet_walkthrough`):** Beginners can tap a toggle right under any code, SQL, circuit, or sensor snippet to read what every line means in plain human words.
3. **Safety Nets Without Spoiling (`hint` + `Explain Even Simpler` AI Button):** Stuck users can reveal a gentle hint OR hit **"Explain Even Simpler"** (`/major/<slug>/exercise/explain/`) for an instant everyday-life (ELI5) analogy.
4. **Step-by-Step Post-Answer Breakdown (`deep_explanation`):** Right or wrong, answering reveals a clear step-by-step explanation of *why* the solution works and reassures students that PB teaches these skills from scratch in Semester 1.
5. **Everything from v4 Kept Intact:** School profile onboarding, 126 multi-tier adaptive swipe cards (12 / 20 / 30 card runs), live Gemini AI mentor, and clickable free starter tools & PB links.

## Quick Start (Linux)

```bash
unzip pb_maker_match_v5.zip
cd pb_maker_match_v5
chmod +x run.sh
./run.sh
```

Use `./run.sh --lan` to open the app on your phone over local Wi-Fi, or `./run.sh --reseed` to reset the database defaults.

### Enable Live Gemini AI (Free Tier)
```bash
cp .env.example .env
# Edit .env and set GEMINI_API_KEY=... from https://aistudio.google.com/apikey
./run.sh
```
