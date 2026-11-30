from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError


def validate_birth_date(v):
    if v >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd'hui"
        )


number_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="Le numéro doit contenir exactement 8 chiffres."
)


class User(AbstractUser):
    pass


class Doctor(User):
    licence_numbers = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(4)]
    )

    phone = models.CharField(
        max_length=8,
        unique=True,
        validators=[number_validator]
    )

    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    specialities = models.ManyToManyField(
        "AccountApp.Speciality",
        related_name="doctors"
    )

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    def __str__(self):
        return f"{self.username} - License: {self.licence_numbers}"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[number_validator]
    )

    phone = models.CharField(
        max_length=8,
        validators=[number_validator]
    )

    birth_date = models.DateField(
        validators=[validate_birth_date]
    )

    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.username} - National ID: {self.national_id}"


class Speciality(models.Model):
    name = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Speciality"
        verbose_name_plural = "Specialities"

    def __str__(self):
        return self.name