from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import * 
# from .views import listDoctor,   # ancienne vue fonction
from . import views
urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    # path('doctors/',listDoctor,name='lis'),  # ancienne version
    path('doctors/',ListeDoctorView.as_view(),name='listedoctors'),
    path('doctors/add/',AddDoctorView.as_view(),name='addDoctor'),
    path('doctors/<int:id>/',views.detailDoctor,name='doctorsDetails'),
    path('patients/',ListPatient.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous/',MesRdvs.as_view(),name='listeRendezvous'),
    path('rendezvous/<int:pk>/update/',UpdateRdvView.as_view(),name='Update'),
    path('rendezvous/<int:pk>/delete/',DeleteAppointement.as_view(),name='Delete'),
    path('login/', LoginView.as_view(
        template_name='login_form.html',
        redirect_authenticated_user=True,  # déjà connecté -> redirigé vers LOGIN_REDIRECT_URL
    ), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),  # POST uniquement (Django 5+)
]
