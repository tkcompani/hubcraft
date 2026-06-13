from django.contrib import admin
from .models import DesignerProfile, ClientProfile, CustomUser

#register models
admin.site.register(DesignerProfile)
admin.site.register(ClientProfile)
admin.site.register(CustomUser)

