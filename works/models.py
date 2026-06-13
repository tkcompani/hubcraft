from django.db import models
from django.contrib.auth import get_user_model

class Work(models.Model):
    #linking user
    owner = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="works"
    )

    title = models.CharField(max_length=100)
    description = models.TextField(max_length=700)
    work_image = models.ImageField(
        upload_to="works_images/",
        blank=True,
    )
    is_completed = models.BooleanField(default=False)
    #TO DO -> reactions-likes, start_date, end_date, etc 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

