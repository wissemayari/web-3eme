from django import forms

from .models import Appointment

DATETIME_FORMAT = '%Y-%m-%dT%H:%M'


class AppointmentForm(forms.ModelForm):
    """Formulaire de prise de rendez-vous (le patient vient de l'URL)."""

    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'reason']
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}, format=DATETIME_FORMAT),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['appointment_date'].input_formats = [DATETIME_FORMAT, '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M']


class AppointmentUpdateForm(AppointmentForm):
    """Modification par le patient : date et motif uniquement (pas le statut)."""

    class Meta(AppointmentForm.Meta):
        fields = ['appointment_date', 'reason']
