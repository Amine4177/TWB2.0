from django.contrib import admin

from AccountApp.models import *
import AppointementApp


class AppointmentStacked(admin.TabularInline):
    model = AppointementApp.models.Appointment
    extra = 1


@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'username',
        'first_name',
        'last_name',
        'licence_numbers',
        'phone'
    )

    inlines = [AppointmentStacked]

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'licence_numbers'
    )

    list_filter = (
        'specialities',
    )

    list_editable = (
        'phone',
    )

    readonly_fields = (
        'created_at',
        'update_at'
    )

    fieldsets = (
        (
            "Personal Info",
            {
                "fields": (
                    'username',
                    'first_name',
                    'last_name',
                    'email'
                )
            }
        ),
        (
            "Professional Info",
            {
                "fields": (
                    "licence_numbers",
                    "phone",
                    "specialities"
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

    ordering = (
        '-created_at',
    )


@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):

    list_display = (
        'national_id',
        'username',
        'first_name',
        'last_name',
        'phone',
        'birth_date'
    )

    ordering = (
        '-created_at',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'national_id'
    )

    list_editable = (
        'phone',
    )

    readonly_fields = (
        "created_at",
        "update_at"
    )

    fieldsets = (
        (
            "Personal Info",
            {
                "fields": (
                    'national_id',
                    'username',
                    'first_name',
                    'last_name',
                    'email'
                )
            }
        ),
        (
            "Contact Info",
            {
                "fields": (
                    "phone",
                    "birth_date"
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


@admin.register(Speciality)
class SpecialityAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'name'
    )

    search_fields = (
        'name',
    )

    list_editable = (
        'name',
    )