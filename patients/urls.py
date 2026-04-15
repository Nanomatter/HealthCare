from django.urls import path

from . import views

urlpatterns = [
    path("", views.patient_list, name="patient_list"),
    path("create/", views.patient_create, name="patient_create"),
    path("<int:pk>/", views.patient_detail, name="patient_detail"),
    path("<int:pk>/update/", views.patient_update, name="patient_update"),
    path("<int:pk>/delete/", views.patient_delete, name="patient_delete"),
    path("<int:pk>/records/add/", views.add_medical_record, name="add_medical_record"),
    path("<int:pk>/vitals/add/", views.add_vital_record, name="add_vital_record"),
]

