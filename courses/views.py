from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import NoteForm, SignUpForm
from .models import Bookmark, Lesson, LessonProgress, Note, Phase

def home(request):
    phases = Phase.objects.prefetch_related("lessons")
    return render(request, "courses/home.html", {"phases": phases, "phase_count": phases.count()})

@login_required
def dashboard(request):
    phases = Phase.objects.prefetch_related("lessons")
    completed = set(LessonProgress.objects.filter(user=request.user).values_list("lesson_id", flat=True))
    bookmarks = set(Bookmark.objects.filter(user=request.user).values_list("lesson_id", flat=True))
    return render(request, "courses/dashboard.html", {"phases": phases, "completed": completed, "bookmarks": bookmarks, "completed_count": len(completed), "lesson_count": Lesson.objects.count()})

def signup(request):
    if request.user.is_authenticated: return redirect("dashboard")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome to PyPath. Your learning space is ready.")
        return redirect("dashboard")
    return render(request, "registration/signup.html", {"form": form})

def phase_detail(request, phase_slug):
    phase = get_object_or_404(Phase.objects.prefetch_related("lessons"), slug=phase_slug)
    completed = set(LessonProgress.objects.filter(user=request.user).values_list("lesson_id", flat=True)) if request.user.is_authenticated else set()
    return render(request, "courses/phase.html", {"phase": phase, "completed": completed})

def lesson_detail(request, phase_slug, lesson_slug):
    lesson = get_object_or_404(Lesson.objects.select_related("phase"), phase__slug=phase_slug, slug=lesson_slug)
    complete = bookmarked = False
    if request.user.is_authenticated:
        complete = LessonProgress.objects.filter(user=request.user, lesson=lesson).exists()
        bookmarked = Bookmark.objects.filter(user=request.user, lesson=lesson).exists()
    return render(request, "courses/lesson.html", {"lesson": lesson, "complete": complete, "bookmarked": bookmarked})

@login_required
@require_POST
def complete_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
    messages.success(request, "Lesson marked complete.")
    return redirect(lesson.get_absolute_url())

@login_required
@require_POST
def toggle_bookmark(request, lesson_id):
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    item, created = Bookmark.objects.get_or_create(user=request.user, lesson=lesson)
    if not created: item.delete()
    return redirect(lesson.get_absolute_url())

@login_required
def notes(request):
    form = NoteForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        note = form.save(commit=False)
        note.user = request.user
        note.save()
        messages.success(request, "Note saved.")
        return redirect("notes")
    return render(request, "courses/notes.html", {"form": form, "notes": Note.objects.filter(user=request.user).select_related("lesson")})

@login_required
def saved_lessons(request):
    items = Bookmark.objects.filter(user=request.user).select_related("lesson", "lesson__phase")
    return render(request, "courses/bookmarks.html", {"items": items})

@login_required
@require_POST
def delete_note(request, note_id):
    note = get_object_or_404(Note, pk=note_id, user=request.user)
    note.delete()
    messages.success(request, "Note deleted.")
    return redirect("notes")
