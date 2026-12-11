from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient

from .forms import AppointmentForm
from .models import Appointment

# Correspondance entre le segment d'URL (regex) et le statut du modèle
STATUS_FROM_URL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


def rdv_par_statut(request, status):
    statut = STATUS_FROM_URL[status]
    rdvs = (Appointment.objects.filter(status=statut)
            .select_related('doctor', 'patient'))
    context = {'rdvs': rdvs, 'status_label': statut.label}
    return render(request, 'Appointment/rdv_par_statut.html', context)


class ListRdv(ListView):
    model = Appointment
    template_name = 'Appointment/appointment_list.html'
    context_object_name = 'rdvs'

    def get_queryset(self):
        return Appointment.objects.select_related('doctor', 'patient')


class DetailRdvView(DetailView):
    model = Appointment
    template_name = 'Appointment/appointment_detail.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = AppointmentForm  # doctor, appointment_date, reason
    template_name = 'Appointment/appointment_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

    def form_valid(self, form):
        form.instance.patient = self.patient  # statut « En attente » par défaut
        return super().form_valid(form)
