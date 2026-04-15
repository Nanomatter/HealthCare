from django import forms
from django.forms import formset_factory

from .models import Appointment, Prescription


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            "patient",
            "doctor",
            "appointment_date",
            "appointment_time",
            "appointment_type",
            "status",
            "follow_up_date",
            "reason",
            "notes",
        ]
        widgets = {
            "appointment_date": forms.DateInput(attrs={"type": "date"}),
            "appointment_time": forms.TimeInput(attrs={"type": "time"}),
            "follow_up_date": forms.DateInput(attrs={"type": "date"}),
            "reason": forms.Textarea(attrs={"rows": 3}),
            "notes": forms.Textarea(attrs={"rows": 2}),
        }


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ["valid_until", "notes"]
        widgets = {"valid_until": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 2})}


class PrescriptionItemForm(forms.Form):
    medicine_name = forms.CharField(max_length=200)
    dosage = forms.CharField(max_length=100, required=False)
    frequency = forms.CharField(max_length=100, required=False)
    duration = forms.CharField(max_length=100, required=False)
    instructions = forms.CharField(max_length=200, required=False)


PrescriptionItemFormSet = formset_factory(PrescriptionItemForm, extra=1, can_delete=True)

