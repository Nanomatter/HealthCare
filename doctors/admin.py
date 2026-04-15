from django.contrib import admin

from .models import Doctor, Specialization

admin.site.register(Specialization)
admin.site.register(Doctor)

# Register your models here.
