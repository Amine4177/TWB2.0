from django.shortcuts import render
from django.http import HttpResponse, Http404
from AccountApp.models import Doctor
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django import forms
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
