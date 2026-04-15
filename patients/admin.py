from django.contrib import admin

from .models import MedicalRecord, Patient, VitalRecord

admin.site.register(Patient)
admin.site.register(MedicalRecord)
admin.site.register(VitalRecord)

# Register your models here.
