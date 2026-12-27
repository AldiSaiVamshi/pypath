from django.conf import settings
from django.db import models
from django.urls import reverse

class Phase(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    project = models.CharField(max_length=240)
    class Meta:
        ordering = ["number"]
    def __str__(self): return self.title

class Lesson(models.Model):
    phase = models.ForeignKey(Phase, related_name="lessons", on_delete=models.CASCADE)
    title = models.CharField(max_length=160)
    slug = models.SlugField()
    summary = models.TextField()
    content = models.TextField(help_text="Lesson content in Markdown-like plain text.")
    code_example = models.TextField(blank=True)
    quiz_question = models.CharField(max_length=240, blank=True)
    quiz_answer = models.CharField(max_length=240, blank=True)
    order = models.PositiveSmallIntegerField(default=1)
    minutes = models.PositiveSmallIntegerField(default=12)
    class Meta:
        ordering = ["order"]
        constraints = [models.UniqueConstraint(fields=["phase", "slug"], name="unique_lesson_slug_per_phase")]
    def __str__(self): return self.title
    def get_absolute_url(self): return reverse("lesson", args=[self.phase.slug, self.slug])

class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="lesson_progress", on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, related_name="progress_records", on_delete=models.CASCADE)
    completed_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "lesson"], name="unique_user_lesson_progress")]

class Bookmark(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="bookmarks", on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, related_name="bookmarks", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "lesson"], name="unique_user_lesson_bookmark")]

class Note(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="learning_notes", on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, related_name="notes", null=True, blank=True, on_delete=models.SET_NULL)
    title = models.CharField(max_length=160)
    body = models.TextField(max_length=10000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-updated_at"]
