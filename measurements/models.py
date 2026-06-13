from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse

#personal measurement model
class ClientMeasurement(models.Model):
    #user linking
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='user_measurement'
    )
    #other field
    title = models.CharField(max_length=100, null=True, blank=True)
    shirt_measurement = models.TextField(max_length=800)
    trouser_measurement = models.TextField(max_length=800)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("user_list")

#measurement by designer model
class Measurement(models.Model):
    #user linking
    designer = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="designer"
    )
    client = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='client'
    )
    #other fields
    title = models.CharField(max_length=50)
    shirt_measurement = models.TextField(max_length=900, blank=True)
    trouser_measurement = models.TextField(max_length=900, blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("m_list")

