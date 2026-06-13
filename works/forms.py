from django import forms
from .models import Work

class WorkForm(forms.ModelForm):

    class Meta:
        model = Work
        fields = ("title", "description", "work_image", "is_completed",)

