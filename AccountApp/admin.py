from django.contrib import admin

from AccountApp.models import *
from AppointementApp.models import Appointment
from django.contrib.auth.admin import UserAdmin


class AppointmentStacked(admin.TabularInline):
    model = Appointment
    extra = 1

@admin.register(User)
class UserAdminPerdo(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            'Informations',
            {
                'fields': (
                    'email',
                    'first_name',
                    'last_name'
                )
            }
        ),
    )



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
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request,obj,form,change)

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