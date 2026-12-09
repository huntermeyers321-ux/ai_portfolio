from django.contrib import admin
from .models import Project, Skill, Experience, ContactMessage


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "required", "order", "completed")
    list_editable = ("order",)
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ("category", "required")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "group", "level", "order")
    list_editable = ("level", "order")
    list_filter = ("group",)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "kind", "start", "end", "order")
    list_editable = ("order",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "sent_at")
    readonly_fields = ("sent_at",)
