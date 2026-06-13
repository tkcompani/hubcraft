from django.contrib import admin
from .models import Work

class WorkAdmin(admin.ModelAdmin):
    model = Work
    list_display = ("title", "is_completed", "created_at")

admin.site.register(Work, WorkAdmin)

