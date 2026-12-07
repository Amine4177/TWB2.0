from django.shortcuts import render
from django.http import HttpResponse, Http404
from AccountApp.models import Doctor, Patient
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django import forms
from django.shortcuts import*
from AppointementApp.forms import AppointmentForm
from AppointementApp.models import Appointment
def home(req,name):
    return HttpResponse(f"Hello {name}")

# Ancienne version (vue fonction) :
# def listDoctor(request):
#     liste=Doctor.objects.all()
#     return render(request,'accounts/liste.html', {
#         'doctors': liste
#     })

# Nouvelle version (vue classe) :
class ListeDoctorView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'


def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
    except Doctor.DoesNotExist:
        raise Http404("Ce docteur n'existe pas")
    liste_app=doctor.appointments.all()
    return render(req,'accounts/detail_doctor.html',{
        'doc':doctor , 'liste':liste_app
    })

class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    # '__all__' afficherait aussi is_superuser, groups, last_login... (hérités de AbstractUser)
    fields = [
        'username', 'password', 'first_name', 'last_name', 'email',
        'licence_numbers', 'phone', 'specialities',
    ]
    success_url = reverse_lazy('listedoctors')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Masquer le mot de passe pendant la saisie
        form.fields['password'].widget = forms.PasswordInput()
        return form

    def form_valid(self, form):
        # Chiffrer le mot de passe avant l'enregistrement (sinon il est stocké en clair)
        form.instance.set_password(form.cleaned_data['password'])
        return super().form_valid(form)


class ListPatient(ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'
    
class MesRdvs(ListView):
    template_name = 'accounts/RendezVousByPatient.html'
    context_object_name = 'rendez_vous'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


class UpdateRdvView(UpdateView):
    model = Appointment
    # Le formulaire (champs, labels, widgets) est défini dans AppointementApp/forms.py
    form_class = AppointmentForm
    template_name = 'rdv_patient_form.html'
    context_object_name = 'rdv'

    def get_queryset(self):
        # Seuls les rendez-vous "en attente" sont modifiables :
        # un autre statut renvoie une 404 même si on tape l'URL à la main
        return Appointment.objects.filter(status=Appointment.Status.PENDING)

    def get_success_url(self):
        # Retour à la liste des rendez-vous du patient concerné
        return reverse_lazy('listeRendezvous', kwargs={'user_id': self.object.patient_id})


class DeleteAppointement(DeleteView):
    model = Appointment
    template_name = 'confirm_rdv.html'
    context_object_name = 'rdv'

    def get_success_url(self):
        # Après suppression : retour à la liste des rendez-vous du patient
        return reverse_lazy('listeRendezvous', kwargs={'user_id': self.object.patient_id})
