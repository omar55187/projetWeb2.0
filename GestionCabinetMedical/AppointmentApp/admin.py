from django.contrib import admin



from AppointmentApp.models import Appointment

@admin.action(description="update selected appointments ")
def update_appointments(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")


# Register your models here.
@admin.register(Appointment)
class AppointmentAdminPersonalized(admin.ModelAdmin):
    list_display=("reason","status","appointment_date")
    list_filter=("status","appointment_date")
    list_per_page=10
    search_fields=("status","reason",)
    list_editable=("status",)
    readonly_fields=("created_at","updated_at")
    fieldsets=(

        ("Appointment Information",{
            "fields":("doctor","patient","reason","prescription","status","duration_minutes","appointment_date")
        }),
        ("Timestamps",{
            "fields":("created_at","updated_at")
        })
    )