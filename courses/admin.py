from django.contrib import admin
from .models import Bookmark, Lesson, LessonProgress, Note, Phase

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0

@admin.register(Phase)
class PhaseAdmin(admin.ModelAdmin):
    list_display = ("number", "title", "slug")
    inlines = [LessonInline]

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "phase", "order", "minutes")
    list_filter = ("phase",)
    prepopulated_fields = {"slug": ("title",)}

admin.site.register((LessonProgress, Bookmark, Note))
