from .models import Measurement, ClientMeasurement
from django.contrib import admin

class ClientMeasurementAdmin(admin.ModelAdmin):
    model = ClientMeasurement
    list_display = ('user', 'title')

class MeasurementAdmin(admin.ModelAdmin):
    model = Measurement
    list_display = ('designer', 'title')

#register models
admin.site.register(ClientMeasurement, ClientMeasurementAdmin)
admin.site.register(Measurement, MeasurementAdmin)
