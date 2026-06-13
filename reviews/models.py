from django.db import models
from django.contrib.auth import get_user_model

class Review(models.Model):

    RATINGS = [
        (1, "1 Star"),
        (2, "2 Stars"),
        (3, "3 Stars"),
        (4, "4 Stars"),
        (5, "5 Stars"),
    ]

    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="user"
    )
    designer = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="rated_designer"
    )

    rating = models.IntegerField(choices=RATINGS)
    comment = models.TextField(max_length=900)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "designer")

    def __str__(self):
        return f"{self.user} - {self.designer} ({self.rating})"

