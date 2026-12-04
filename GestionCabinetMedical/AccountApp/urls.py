from . import views
from django.urls import path

urlpatterns = [
    path('home/', views.home, name='appaccount_home'),
    path('doctors/', views.doctorList, name='doctor_list'),
]
