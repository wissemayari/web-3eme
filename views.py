from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils.html import escape
from django.views.decorators.http import require_POST
from django.views.generic import DeleteView, ListView, UpdateView

from AppointmentApp.forms import AppointmentUpdateForm
from AppointmentApp.models import Appointment

from .models import Doctor, Patient


# ---------------------------------------------------------------- Partie IV
def bonjour(request, classe):
    return HttpResponse(f"Bonjour {escape(classe)}")


def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)  # 404 si le médecin n'existe pas
    rdvs = doctor.appointments.select_related('patient')
    context = {
        'doctor': doctor,
        'specialties': doctor.specialties.all(),
        'rdvs': rdvs,
    }
    return render(request, 'Account/doctor_detail.html', context)


def DetailRdv(request, patient_id, rdv_id):
    # Http404 si le rendez-vous n'existe pas ou n'appartient pas à ce patient
    try:
        rdv = Appointment.objects.select_related('doctor', 'patient').get(
            pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable pour ce patient.")
    return render(request, 'Account/rdv_detail.html', {'rdv': rdv, 'patient': rdv.patient})


# ---------------------------------------------------------------- Partie V
class ListMedecin(ListView):
    model = Doctor
    template_name = 'Account/doctor_list.html'
    context_object_name = 'doctors'
    ordering = ['username']


class ListPatient(ListView):
    model = Patient
    template_name = 'Account/patient_list.html'
    context_object_name = 'patients'
    ordering = ['last_name', 'first_name']


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdvs = (Appointment.objects.filter(patient=patient)
            .select_related('doctor').order_by('appointment_date'))
    return render(request, 'Account/mes_rdv.html', {'patient': patient, 'rdvs': rdvs})


class UpdateRdv(UpdateView):
    model = Appointment
    form_class = AppointmentUpdateForm  # appointment_date, reason (pas le statut)
    template_name = 'Account/rdv_form.html'
    pk_url_kwarg = 'rdv_id'

    def get_queryset(self):
        # Modification possible uniquement tant que le rendez-vous est « En attente »
        return Appointment.objects.filter(
            status=Appointment.Status.PENDING, patient_id=self.kwargs['patient_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.object.patient
        return context

    def get_success_url(self):
        return reverse('mes_rdv', args=[self.kwargs['patient_id']])


@require_POST
def AnnulerRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'Account/rdv_confirm_delete.html'
    pk_url_kwarg = 'rdv_id'
    success_url = reverse_lazy('liste_patients')

    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.kwargs['patient_id'])
