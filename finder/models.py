from django.db import models


class Major(models.Model):
    FACULTY_CHOICES = [
        ("WI", "Wydział Informatyki / Faculty of Computer Science"),
        ("WE", "Wydział Elektryczny / Faculty of Electrical Engineering"),
        ("WM", "Wydział Mechaniczny / Faculty of Mechanical Engineering"),
    ]

    slug = models.SlugField(unique=True)
    faculty = models.CharField(max_length=2, choices=FACULTY_CHOICES)
    emoji = models.CharField(max_length=10, default="⚡")
    name_pl = models.CharField(max_length=120)
    name_en = models.CharField(max_length=120)
    archetype_pl = models.CharField(max_length=80)
    archetype_en = models.CharField(max_length=80)
    vibe_pl = models.TextField()
    vibe_en = models.TextField()
    tools = models.CharField(max_length=200, help_text="Comma-separated tools/tech")

    careers_pl = models.JSONField(default=list)
    careers_en = models.JSONField(default=list)
    clubs_pl = models.JSONField(default=list)
    clubs_en = models.JSONField(default=list)

    # Curated clickable tools, simulators, courses & PB links to help the student start creating
    starter_resources = models.JSONField(default=list)

    # Trait profile (0 to 5 scale): code, hardware, mech, security, data, energy
    weights = models.JSONField(default=dict)

    # Fallback exercise data used if GEMINI_API_KEY isn't configured yet
    fallback_exercise = models.JSONField(default=dict)

    builders_count = models.PositiveIntegerField(default=15)

    def __str__(self):
        return f"[{self.faculty}] {self.name_pl}"


class SwipeCard(models.Model):
    CARD_TYPES = [
        ("project", "Build Project"),
        ("vibe", "Vibe Check"),
        ("followup", "Deep Follow-Up"),
        ("boss", "Boss Level Build"),
    ]

    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)
    card_type = models.CharField(max_length=12, choices=CARD_TYPES, default="project")
    primary_trait = models.CharField(max_length=20, default="code")
    tier = models.PositiveSmallIntegerField(default=1, help_text="1 = starter, 2 = follow-up, 3 = deep boss")
    profile_fit = models.JSONField(
        default=list,
        help_text="School profiles this card fits especially well, e.g. ['mat_inf', 'mat_fiz']",
    )
    emoji = models.CharField(max_length=10, default="⚡")
    tag_pl = models.CharField(max_length=45)
    tag_en = models.CharField(max_length=45)
    prompt_pl = models.CharField(max_length=220)
    prompt_en = models.CharField(max_length=220)
    subtext_pl = models.CharField(max_length=180, blank=True)
    subtext_en = models.CharField(max_length=180, blank=True)

    weights = models.JSONField(default=dict)

    class Meta:
        ordering = ["tier", "order"]

    def __str__(self):
        return f"[T{self.tier}:{self.primary_trait}] {self.prompt_pl[:45]}"


class MotivationMessage(models.Model):
    text_pl = models.CharField(max_length=180)
    text_en = models.CharField(max_length=180)

    def __str__(self):
        return self.text_pl[:50]
