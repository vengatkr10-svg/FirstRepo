from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "job_type", "status", "recruiter")
    list_filter = ("job_type", "status")
    search_fields = ("title", "location")


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("jobseeker", "job", "status", "applied_at")
    list_filter = ("status",)