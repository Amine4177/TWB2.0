from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from AppointementApp.models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title='date du rdv'
    parameter_name='filter'

    def lookups(self, request, model_admin):
        return [('today','Today'),('upcoming','Upcoming App'),('week','This week')]

    def queryset(self, request, queryset):
        today=timezone.localdate()
        if self.value()=='today':
            return queryset.filter(appointment_date__date=today)
        if self.value()=='upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        if self.value()=='week':
            start=today-timedelta(days=today.weekday())
            end=start+ timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


@admin.action(description="Make appointments confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):

    actions = [
        confirmed_appointments
    ]

    list_display = (
        'id',
        'reason',
        'status',
        'duration_minutes',
        'appointment_date',
        'doctor',
        'patient'
    )

    list_filter = (
        "status",
        "appointment_date",
        DateAppointmentFilter
    )

    list_editable = (
        'status',
    )

    search_fields = (
        'reason',
        'status'
    )

    list_per_page = 2

    ordering = (
        '-appointment_date',
    )

    readonly_fields = (
        "created_at",
        "update_at"
    )

    fieldsets = (
        (
            "Description",
            {
                "fields": (
                    'reason',
                    'status',
                    'prescription'
                )
            }
        ),
        (
            "Date And Duration",
            {
                "fields": (
                    "appointment_date",
                    "duration_minutes"
                )
            }
        ),
        (
            "Doctor And Patient",
            {
                "fields": (
                    "patient",
                    "doctor"
                )
            }
        ),
        (
            "Planification",
            {
                "fields": (
                    "created_at",
                    "update_at"
                )
            }
        )
    )