from django.urls import path
from .views import home, ListeDoctorView, AddDoctorView
# from .views import listDoctor  # ancienne vue fonction
from . import views
urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    # path('doctors/',listDoctor,name='lis'),  # ancienne version
    path('doctors/',ListeDoctorView.as_view(),name='listedoctors'),
    path('doctors/add/',AddDoctorView.as_view(),name='addDoctor'),
    path('doctors/<int:id>/',views.detailDoctor,name='doctorsDetails'),
]
