import json
import math
import random
from django.db.models import F
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .ai_service import (
    PROFILES,
    evaluate_custom_idea,
    explain_simpler,
    format_resources,
    generate_ai_exercise,
    has_live_gemini_key,
)
from .models import Major, MotivationMessage, SwipeCard

TRAITS = ["code", "hardware", "mech", "security", "data", "energy"]
ALLOWED_DECK_LENGTHS = (12, 20, 30)

TRAIT_LABELS = {
    "pl": {
        "code": "💻 Kod",
        "hardware": "🔌 Sprzęt",
        "mech": "🤖 Roboty",
        "security": "🛡️ Cyber",
        "data": "🧠 AI/Matma",
        "energy": "⚡ Energia",
    },
    "en": {
        "code": "💻 Code",
        "hardware": "🔌 Hardware",
        "mech": "🤖 Robotics",
        "security": "🛡️ Cyber",
        "data": "🧠 AI/Math",
        "energy": "⚡ Energy",
    },
}


def get_lang(request):
    return request.session.get("lang", "pl")


def get_motivations(lang):
    return [
        m.text_pl if lang == "pl" else m.text_en
        for m in MotivationMessage.objects.all()
    ]


def serialize_card(card, lang, reason=None):
    return {
        "id": card.id,
        "type": card.card_type,
        "tier": card.tier,
        "primary_trait": card.primary_trait,
        "emoji": card.emoji,
        "tag": card.tag_pl if lang == "pl" else card.tag_en,
        "prompt": card.prompt_pl if lang == "pl" else card.prompt_en,
        "subtext": card.subtext_pl if lang == "pl" else card.subtext_en,
        "weights": card.weights,
        "reason": reason,
    }


def pick_next_card(seen_ids, scores, profile_key, last_card=None, last_direction=None, lang="pl"):
    """
    Dynamically selects from the 126-card pool:
    - Swiped RIGHT/UP on Tier 1 -> unlocks a Tier-2 follow-up on that same trait!
    - Swiped RIGHT/UP on Tier 2 -> unlocks a Tier-3 Boss-Level card on that same trait!
    - Swiped LEFT -> pivots away from that trait to a less-explored domain.
    - Adds randomized selection among equally matching candidates so replays feel fresh.
    """
    unseen = list(SwipeCard.objects.exclude(id__in=seen_ids))
    if not unseen:
        return None, None

    # 1. Escalate deeper if the user liked or loved the previous card
    if last_card and last_direction in ("right", "up"):
        next_tier = min(3, last_card.tier + 1)
        escalated = [
            c for c in unseen
            if c.primary_trait == last_card.primary_trait and c.tier == next_tier
        ]
        if escalated:
            chosen = random.choice(escalated)
            if next_tier == 3:
                reason = (
                    "🔥 Boss Level — wchodzimy na poziom PRO!"
                    if lang == "pl"
                    else "🔥 Boss Level — going pro on your vibe!"
                )
            else:
                reason = (
                    "🔗 Dopasowane do Twojego ostatniego wyboru!"
                    if lang == "pl"
                    else "🔗 Follow-up based on your last swipe!"
                )
            return chosen, reason

        same_trait = [c for c in unseen if c.primary_trait == last_card.primary_trait]
        if same_trait:
            chosen = random.choice(same_trait)
            reason = (
                "🔗 Lecimy głębiej w ten klimat!"
                if lang == "pl"
                else "🔗 Going deeper into this vibe!"
            )
            return chosen, reason

    # 2. Pivot cleanly away if they passed (LEFT)
    if last_card and last_direction == "left":
        different = [c for c in unseen if c.primary_trait != last_card.primary_trait]
        if different:
            # Prefer Tier-1 exploratory cards from traits with lowest score so far
            min_score = min(scores.get(c.primary_trait, 0.0) for c in different)
            fresh_pool = [
                c for c in different
                if c.tier == 1 and scores.get(c.primary_trait, 0.0) <= min_score + 1.5
            ] or [c for c in different if c.tier == 1] or different
            chosen = random.choice(fresh_pool)
            reason = (
                "🔄 Zmieniamy klimat — sprawdź inne podejście!"
                if lang == "pl"
                else "🔄 Pivoting to a fresh direction!"
            )
            return chosen, reason

    # 3. Opening or neutral pick: match school profile first, then top emerging traits
    profile_starters = [
        c for c in unseen if c.tier == 1 and profile_key in (c.profile_fit or [])
    ]
    if profile_starters:
        chosen = random.choice(profile_starters)
        reason = None
        if not seen_ids:
            prof = PROFILES.get(profile_key, PROFILES["other_tech"])
            p_name = prof["name_pl"] if lang == "pl" else prof["name_en"]
            reason = (
                f"🎯 Start pod Twój profil: {p_name}"
                if lang == "pl"
                else f"🎯 Tailored start for: {p_name}"
            )
        return chosen, reason

    tier1 = [c for c in unseen if c.tier == 1]
    if tier1:
        return random.choice(tier1), None

    return random.choice(unseen), None


def toggle_lang(request):
    current = get_lang(request)
    request.session["lang"] = "en" if current == "pl" else "pl"
    return redirect(request.META.get("HTTP_REFERER", "profile_select"))


def reset_quiz(request):
    for key in ("scores", "seen_ids", "liked_prompts", "swiped_count"):
        request.session.pop(key, None)
    return redirect("profile_select")


def profile_select_view(request):
    lang = get_lang(request)
    total_pool = SwipeCard.objects.count()
    selected_len = request.session.get("deck_length", 12)
    profile_list = [
        {
            "key": k,
            "emoji": v["emoji"],
            "name": v["name_pl"] if lang == "pl" else v["name_en"],
            "desc": v["desc_pl"] if lang == "pl" else v["desc_en"],
        }
        for k, v in PROFILES.items()
    ]
    return render(
        request,
        "finder/profile_select.html",
        {
            "lang": lang,
            "profiles": profile_list,
            "total_pool": total_pool,
            "selected_len": selected_len,
            "motivations_json": get_motivations(lang),
        },
    )


@require_POST
def set_profile_view(request):
    profile_key = request.POST.get("profile", "other_tech")
    if profile_key not in PROFILES:
        profile_key = "other_tech"

    try:
        deck_length = int(request.POST.get("deck_length", 12))
    except (TypeError, ValueError):
        deck_length = 12
    if deck_length not in ALLOWED_DECK_LENGTHS:
        deck_length = 12

    scores = {t: 0.0 for t in TRAITS}
    for trait, val in PROFILES[profile_key]["seed_scores"].items():
        if trait in scores:
            scores[trait] = float(val)

    request.session["profile"] = profile_key
    request.session["deck_length"] = deck_length
    request.session["scores"] = scores
    request.session["seen_ids"] = []
    request.session["liked_prompts"] = []
    request.session["swiped_count"] = 0
    request.session.modified = True
    return redirect("deck")


def deck_view(request):
    lang = get_lang(request)
    profile_key = request.session.get("profile")
    if not profile_key:
        return redirect("profile_select")

    deck_length = request.session.get("deck_length", 12)
    scores = {t: 0.0 for t in TRAITS}
    for trait, val in PROFILES[profile_key]["seed_scores"].items():
        if trait in scores:
            scores[trait] = float(val)

    request.session["scores"] = scores
    request.session["seen_ids"] = []
    request.session["liked_prompts"] = []
    request.session["swiped_count"] = 0
    request.session.modified = True

    first_card, reason = pick_next_card([], scores, profile_key, lang=lang)
    total_pool = SwipeCard.objects.count()
    total_available = min(deck_length, total_pool)

    prof = PROFILES[profile_key]
    return render(
        request,
        "finder/deck.html",
        {
            "lang": lang,
            "profile_name": prof["name_pl"] if lang == "pl" else prof["name_en"],
            "profile_emoji": prof["emoji"],
            "first_card_json": serialize_card(first_card, lang, reason) if first_card else None,
            "initial_scores_json": scores,
            "trait_labels_json": TRAIT_LABELS[lang],
            "motivations_json": get_motivations(lang),
            "total_cards": total_available,
            "total_pool": total_pool,
        },
    )


@require_POST
def swipe_action(request):
    lang = get_lang(request)
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"ok": False, "error": "Invalid JSON"}, status=400)

    card = get_object_or_404(SwipeCard, id=data.get("card_id"))
    direction = data.get("direction")

    scores = request.session.get("scores", {t: 0.0 for t in TRAITS})
    seen_ids = request.session.get("seen_ids", [])
    liked_prompts = request.session.get("liked_prompts", [])
    profile_key = request.session.get("profile", "other_tech")
    deck_length = request.session.get("deck_length", 12)

    multiplier = {"right": 1.0, "up": 2.0, "left": -0.4}.get(direction, 0.0)
    for trait, weight in card.weights.items():
        if trait in scores:
            scores[trait] = scores.get(trait, 0.0) + (weight * multiplier)

    if card.id not in seen_ids:
        seen_ids.append(card.id)

    if direction in ("right", "up"):
        prompt_text = card.prompt_pl if lang == "pl" else card.prompt_en
        liked_prompts.append(prompt_text)

    swiped_count = len(seen_ids)
    request.session["scores"] = scores
    request.session["seen_ids"] = seen_ids
    request.session["liked_prompts"] = liked_prompts
    request.session["swiped_count"] = swiped_count
    request.session.modified = True

    total_target = min(deck_length, SwipeCard.objects.count())
    if swiped_count >= total_target:
        return JsonResponse({"ok": True, "done": True, "scores": scores, "swiped": swiped_count})

    next_card, reason = pick_next_card(
        seen_ids, scores, profile_key, last_card=card, last_direction=direction, lang=lang
    )
    if not next_card:
        return JsonResponse({"ok": True, "done": True, "scores": scores, "swiped": swiped_count})

    return JsonResponse({
        "ok": True,
        "done": False,
        "scores": scores,
        "swiped": swiped_count,
        "next_card": serialize_card(next_card, lang, reason),
    })


def results_view(request):
    lang = get_lang(request)
    user_scores = request.session.get("scores")
    profile_key = request.session.get("profile", "other_tech")

    if not user_scores:
        return redirect("profile_select")

    majors = list(Major.objects.all())
    if not majors:
        return redirect("profile_select")

    ranked = []
    for major in majors:
        dot = sum(user_scores.get(t, 0.0) * major.weights.get(t, 0) for t in TRAITS)
        mag = math.sqrt(sum(v ** 2 for v in major.weights.values())) or 1.0
        raw_score = dot / mag
        ranked.append((raw_score, major))

    ranked.sort(key=lambda x: x[0], reverse=True)

    top_raw = ranked[0][0]
    min_raw = ranked[-1][0]
    span = (top_raw - min_raw) or 1.0

    results = []
    for raw, m in ranked[:3]:
        norm = (raw - min_raw) / span
        pct = int(68 + norm * 30) if top_raw > 0 else int(60 + norm * 22)
        results.append({
            "slug": m.slug,
            "emoji": m.emoji,
            "faculty": m.faculty,
            "name": m.name_pl if lang == "pl" else m.name_en,
            "archetype": m.archetype_pl if lang == "pl" else m.archetype_en,
            "vibe": m.vibe_pl if lang == "pl" else m.vibe_en,
            "tools": [t.strip() for t in m.tools.split(",") if t.strip()],
            "resources": format_resources(m, lang),
            "match_pct": min(99, max(58, pct)),
        })

    prof = PROFILES.get(profile_key, PROFILES["other_tech"])
    return render(
        request,
        "finder/results.html",
        {
            "lang": lang,
            "profile_name": prof["name_pl"] if lang == "pl" else prof["name_en"],
            "profile_emoji": prof["emoji"],
            "top_match": results[0],
            "runners_up": results[1:],
            "has_live_ai": has_live_gemini_key(),
            "motivations_json": get_motivations(lang),
        },
    )


def ai_exercise_view(request, slug):
    lang = get_lang(request)
    major = get_object_or_404(Major, slug=slug)
    profile_key = request.session.get("profile", "other_tech")
    prof = PROFILES.get(profile_key, PROFILES["other_tech"])
    committed_slugs = request.session.get("committed_majors", [])

    major_payload = {
        "slug": major.slug,
        "faculty": major.faculty,
        "emoji": major.emoji,
        "name": major.name_pl if lang == "pl" else major.name_en,
        "archetype": major.archetype_pl if lang == "pl" else major.archetype_en,
        "tools": [t.strip() for t in major.tools.split(",") if t.strip()],
        "careers": major.careers_pl if lang == "pl" else major.careers_en,
        "clubs": major.clubs_pl if lang == "pl" else major.clubs_en,
        "resources": format_resources(major, lang),
        "builders_count": major.builders_count,
        "already_committed": major.slug in committed_slugs,
    }

    return render(
        request,
        "finder/ai_exercise.html",
        {
            "lang": lang,
            "major": major_payload,
            "profile_name": prof["name_pl"] if lang == "pl" else prof["name_en"],
            "profile_emoji": prof["emoji"],
            "has_live_ai": has_live_gemini_key(),
            "motivations_json": get_motivations(lang),
        },
    )


@require_POST
def api_generate_exercise(request, slug):
    lang = get_lang(request)
    major = get_object_or_404(Major, slug=slug)
    profile_key = request.session.get("profile", "other_tech")
    liked_prompts = request.session.get("liked_prompts", [])

    try:
        data = json.loads(request.body) if request.body else {}
    except json.JSONDecodeError:
        data = {}

    round_num = int(data.get("round", 1))
    exercise = generate_ai_exercise(
        major=major,
        profile_key=profile_key,
        lang=lang,
        round_num=round_num,
        liked_prompts=liked_prompts,
    )
    return JsonResponse({"ok": True, "exercise": exercise})


@require_POST
def api_evaluate_idea(request, slug):
    lang = get_lang(request)
    major = get_object_or_404(Major, slug=slug)
    profile_key = request.session.get("profile", "other_tech")

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"ok": False}, status=400)

    user_idea = (data.get("idea") or "").strip()[:300]
    exercise_title = (data.get("title") or "").strip()[:120]
    if not user_idea:
        return JsonResponse({"ok": False, "error": "Empty idea"}, status=400)

    result = evaluate_custom_idea(major, profile_key, exercise_title, user_idea, lang=lang)
    return JsonResponse({"ok": True, **result})


@require_POST
def api_explain_simpler(request, slug):
    lang = get_lang(request)
    major = get_object_or_404(Major, slug=slug)
    profile_key = request.session.get("profile", "other_tech")

    try:
        data = json.loads(request.body) if request.body else {}
    except json.JSONDecodeError:
        data = {}

    title = (data.get("title") or "").strip()[:140]
    briefing = (data.get("briefing") or "").strip()[:300]
    snippet = (data.get("snippet") or "").strip()[:400]
    eli5_fallback = (data.get("eli5_fallback") or "").strip()[:500]

    result = explain_simpler(
        major=major,
        profile_key=profile_key,
        exercise_title=title,
        exercise_briefing=briefing,
        snippet=snippet,
        eli5_fallback=eli5_fallback,
        lang=lang,
    )
    return JsonResponse({"ok": True, **result})


@require_POST
def commit_project(request, slug):
    major = get_object_or_404(Major, slug=slug)
    committed = request.session.get("committed_majors", [])

    if slug not in committed:
        Major.objects.filter(pk=major.pk).update(builders_count=F("builders_count") + 1)
        major.refresh_from_db()
        committed.append(slug)
        request.session["committed_majors"] = committed
        request.session.modified = True

    return JsonResponse({"ok": True, "builders_count": major.builders_count})


def all_majors_view(request):
    lang = get_lang(request)
    majors = [
        {
            "slug": m.slug,
            "faculty": m.faculty,
            "emoji": m.emoji,
            "name": m.name_pl if lang == "pl" else m.name_en,
            "archetype": m.archetype_pl if lang == "pl" else m.archetype_en,
            "builders_count": m.builders_count,
        }
        for m in Major.objects.all().order_by("faculty", "name_pl")
    ]
    return render(
        request,
        "finder/all_majors.html",
        {
            "lang": lang,
            "majors": majors,
            "motivations_json": get_motivations(lang),
        },
    )
