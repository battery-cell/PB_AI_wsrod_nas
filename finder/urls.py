from django.urls import path
from . import views

urlpatterns = [
    path("", views.profile_select_view, name="profile_select"),
    path("set-profile/", views.set_profile_view, name="set_profile"),
    path("deck/", views.deck_view, name="deck"),
    path("swipe/", views.swipe_action, name="swipe"),
    path("results/", views.results_view, name="results"),
    path("reset/", views.reset_quiz, name="reset"),
    path("lang/", views.toggle_lang, name="toggle_lang"),
    path("majors/", views.all_majors_view, name="all_majors"),
    path("major/<slug:slug>/exercise/", views.ai_exercise_view, name="ai_exercise"),
    path("major/<slug:slug>/exercise/generate/", views.api_generate_exercise, name="api_generate_exercise"),
    path("major/<slug:slug>/exercise/evaluate/", views.api_evaluate_idea, name="api_evaluate_idea"),
    path("major/<slug:slug>/exercise/explain/", views.api_explain_simpler, name="api_explain_simpler"),
    path("major/<slug:slug>/commit/", views.commit_project, name="commit_project"),
]
