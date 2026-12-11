from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.generic import CreateView, ListView

from AccountApp.models import Doctor
from AccountApp.forms import DoctorCreationForm

# Create your views here.

def home(request, classe=None):
    if classe:
        return HttpResponse(f"Welcome to the Medical Cabinet Management System! You are in the {classe} class.")
    return HttpResponse("Welcome to the Medical Cabinet Management System!")


def doctorList(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctorlist.html', {'doctors': doctors})


class DoctorListView(ListView):
    model = Doctor
    template_name = 'Account/doctorlist.html'
    context_object_name = 'doctors'


def doctordetail(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    appointments = doctor.appointments.select_related('patient').all()
    return render(
        request,
        'Account/doctordetails.html',
        {'doctor': doctor, 'appointments': appointments},
    )


class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorCreationForm
    template_name = 'Account/doctorform.html'

    def get_success_url(self):
        return reverse('doctor_detail', kwargs={'doctor_id': self.object.pk})
