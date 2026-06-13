from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Review
from django.contrib.auth import get_user_model

@login_required
def review_new(request, designer_username):

    designer = get_object_or_404(get_user_model(), username=designer_username)

    if request.method == "POST":

        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        Review.objects.update_or_create(
            user=request.user,
            designer=designer,
            defaults={
                "rating": rating,
                "comment": comment
            }
        )

        return redirect("public_designer_profile", username=designer.username)

    return render(request, "review/review_new.html", {"designer": designer})

