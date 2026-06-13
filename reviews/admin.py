from django.contrib import admin
from .models import Review

class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        "designer",
        "user",
        "rating",
        "created_at"
    )

    list_filter = ("rating", "created_at")

    search_fields = ("user__username", "designer__username")

admin.site.register(Review, ReviewAdmin)
