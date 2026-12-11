from . import views
from django.urls import path

urlpatterns = [
    path('home/<str:classe>/', views.home, name='appaccount_home'),
    path('home/', views.home, name='appaccount_home'),
    path('doctors/', views.doctorList, name='doctor_list'),
    path('doctors/list/', views.DoctorListView.as_view(), name='doctor_list_view'),
    path('doctors/add/', views.DoctorCreateView.as_view(), name='doctor_create'),
    path('doctors/<int:doctor_id>/', views.doctordetail, name='doctor_detail'),
]
