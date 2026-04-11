from django.contrib import admin
from .models import MedicalRecord, Medication

admin.site.register(MedicalRecord)
admin.site.register(Medication)