from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("learn/", views.dashboard, name="dashboard"),
    path("join/", views.signup, name="signup"),
    path("phase/<slug:phase_slug>/", views.phase_detail, name="phase"),
    path("phase/<slug:phase_slug>/<slug:lesson_slug>/", views.lesson_detail, name="lesson"),
    path("lesson/<int:lesson_id>/complete/", views.complete_lesson, name="complete_lesson"),
    path("lesson/<int:lesson_id>/bookmark/", views.toggle_bookmark, name="toggle_bookmark"),
    path("notes/", views.notes, name="notes"),
    path("bookmarks/", views.saved_lessons, name="saved_lessons"),
    path("notes/<int:note_id>/delete/", views.delete_note, name="delete_note"),
]
