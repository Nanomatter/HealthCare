from django.contrib import admin

from .models import Dispensing, Medicine, MedicineCategory, StockMovement

admin.site.register(MedicineCategory)
admin.site.register(Medicine)
admin.site.register(Dispensing)
admin.site.register(StockMovement)

# Register your models here.
