from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError


class Appointment(models.Model):

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        null=True,
        upload_to='prescriptions/',
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf']
            )
        ]
    )

    class Status(models.TextChoices):
        PENDING = "pending", "En attente"
        CONFIRMED = "confirmed", "Confirmé"
        CANCELLED = "cancelled", "Annulé"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(
        default=30
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    update_at = models.DateTimeField(
        auto_now=True
    )

    appointment_date = models.DateTimeField()

    doctor = models.ForeignKey(
        "AccountApp.Doctor",
        models.CASCADE,
        related_name="appointments"
    )

    patient = models.ForeignKey(
        "AccountApp.Patient",
        models.CASCADE,
        related_name="appointments"
    )

    class Meta:
        ordering = [
            "appointment_date"
        ]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "doctor",
                    "appointment_date"
                ],
                name="unicite_patient_doctor_date",
                violation_error_message=(
                    "Ce docteur possède déjà un rendez-vous "
                    "à cette date et heure."
                )
            )
        ]

    def clean(self):

        modified_date = self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk,
                appointment_date=self.appointment_date
            ).exists()
        )

        if (
            modified_date
            and self.appointment_date < timezone.now()
        ):
            raise ValidationError(
                "La date du rendez-vous doit être dans le futur."
            )

    def __str__(self):
        return (
            f"Rendez-vous du {self.appointment_date} "
            f"avec le Dr. {self.doctor.username} "
            f"pour le patient {self.patient.username}"
        )