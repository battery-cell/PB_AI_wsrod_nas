from django.contrib import admin
from .models import Major, MotivationMessage, SwipeCard


@admin.register(Major)
class MajorAdmin(admin.ModelAdmin):
    list_display = ("name_pl", "faculty", "archetype_pl", "builders_count")
    list_filter = ("faculty",)
    search_fields = ("name_pl", "name_en", "tools")
    prepopulated_fields = {"slug": ("name_pl",)}


@admin.register(SwipeCard)
class SwipeCardAdmin(admin.ModelAdmin):
    list_display = ("order", "tier", "primary_trait", "emoji", "prompt_pl")
    list_display_links = ("prompt_pl",)
    list_filter = ("tier", "primary_trait", "card_type")
    list_editable = ("order",)


@admin.register(MotivationMessage)
class MotivationMessageAdmin(admin.ModelAdmin):
    list_display = ("text_pl", "text_en")
