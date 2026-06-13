from django import forms
from .models import Measurement, ClientMeasurement

class CreateMeasurementForm(forms.ModelForm):

    class Meta:
        model = Measurement
        fields = ("title", "shirt_measurement", "trouser_measurement",)

class ClientMeasurementForm(forms.ModelForm):

    class Meta:
        model = ClientMeasurement
        fields = ("title", "shirt_measurement", "trouser_measurement")

