from django.contrib import admin

from AccountApp.models import Doctor, Patient, User, speciality
from AppointmentApp.models import Appointment


# Register your models here.
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class doctorAdmin(admin.ModelAdmin):
    inlines = [AppointmentStacked]


admin.site.register(User)
admin.site.register(Doctor, doctorAdmin)
admin.site.register(Patient)
admin.site.register(speciality)
