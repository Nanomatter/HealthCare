from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AppointmentForm, PrescriptionForm, PrescriptionItemFormSet
from .models import Appointment, Prescription, PrescriptionItem


@login_required
def appointment_list(request):
    query = request.GET.get("q", "")
    status_filter = request.GET.get("status", "")
    appointments = Appointment.objects.select_related("patient", "doctor").order_by(
        "-appointment_date", "-appointment_time"
    )
    if query:
        appointments = appointments.filter(
            Q(patient__first_name__icontains=query)
            | Q(patient__last_name__icontains=query)
            | Q(doctor__first_name__icontains=query)
            | Q(doctor__last_name__icontains=query)
        )
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    return render(
        request,
        "appointments/appointment_list.html",
        {
            "appointments": appointments,
            "query": query,
            "status_filter": status_filter,
            "status_choices": Appointment.STATUS_CHOICES,
        },
    )


@login_required
def today_appointments(request):
    appointments = Appointment.objects.select_related("patient", "doctor").filter(
        appointment_date=date.today()
    )
    return render(
        request,
        "appointments/appointment_list.html",
        {
            "appointments": appointments,
            "query": "",
            "status_filter": "",
            "status_choices": Appointment.STATUS_CHOICES,
        },
    )


@login_required
def appointment_detail(request, pk: int):
    appointment = get_object_or_404(Appointment, pk=pk)
    prescription = getattr(appointment, "prescription", None)
    return render(
        request,
        "appointments/appointment_detail.html",
        {"appointment": appointment, "prescription": prescription},
    )


@login_required
def appointment_create(request):
    initial = {}
    if request.GET.get("patient"):
        initial["patient"] = request.GET.get("patient")
    if request.GET.get("doctor"):
        initial["doctor"] = request.GET.get("doctor")

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save()
            messages.success(request, "Appointment booked successfully!")
            return redirect("appointment_detail", pk=appt.pk)
    else:
        form = AppointmentForm(initial=initial)
    return render(request, "appointments/appointment_form.html", {"form": form, "title": "Book Appointment"})


@login_required
def appointment_update(request, pk: int):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, "Appointment updated successfully!")
            return redirect("appointment_detail", pk=appointment.pk)
    else:
        form = AppointmentForm(instance=appointment)
    return render(
        request,
        "appointments/appointment_form.html",
        {"form": form, "title": "Update Appointment", "appointment": appointment},
    )


@login_required
def appointment_delete(request, pk: int):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        appointment.delete()
        messages.success(request, "Appointment deleted.")
        return redirect("appointment_list")
    return render(request, "appointments/appointment_confirm_delete.html", {"appointment": appointment})


@login_required
def add_prescription(request, pk: int):
    appointment = get_object_or_404(Appointment, pk=pk)
    if hasattr(appointment, "prescription"):
        messages.info(request, "Prescription already exists for this appointment.")
        return redirect("appointment_detail", pk=appointment.pk)

    if request.method == "POST":
        p_form = PrescriptionForm(request.POST)
        items_formset = PrescriptionItemFormSet(request.POST, prefix="items")
        if p_form.is_valid() and items_formset.is_valid():
            prescription: Prescription = p_form.save(commit=False)
            prescription.appointment = appointment
            prescription.save()
            for item_form in items_formset:
                if item_form.cleaned_data and not item_form.cleaned_data.get("DELETE"):
                    PrescriptionItem.objects.create(
                        prescription=prescription,
                        medicine_name=item_form.cleaned_data.get("medicine_name", "").strip(),
                        dosage=item_form.cleaned_data.get("dosage", "").strip(),
                        frequency=item_form.cleaned_data.get("frequency", "").strip(),
                        duration=item_form.cleaned_data.get("duration", "").strip(),
                        instructions=item_form.cleaned_data.get("instructions", "").strip(),
                    )
            messages.success(request, "Prescription added successfully!")
            return redirect("appointment_detail", pk=appointment.pk)
    else:
        p_form = PrescriptionForm()
        items_formset = PrescriptionItemFormSet(prefix="items")

    return render(
        request,
        "appointments/prescription_form.html",
        {"appointment": appointment, "p_form": p_form, "items_formset": items_formset},
    )
