

from django.contrib import admin

from AccountApp.models import Doctor, Patient, User, speciality
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(speciality)