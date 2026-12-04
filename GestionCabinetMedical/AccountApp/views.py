from django.http import HttpResponse
from django.shortcuts import render

from AccountApp.models import Doctor

# Create your views here.

def home(request):
    return HttpResponse("Welcome to the Medical Cabinet Management System!")

def doctorList(request):
    # Logic to retrieve and display the list of doctors
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctorlist.html', {'doctors': doctors})