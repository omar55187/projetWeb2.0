from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.validators import MaxLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.
class User (AbstractUser):
    pass 

class speciality(models.Model): 
    name = models.CharField(max_length=50) 
    class Meta:
        verbose_name_plural = "specialities"
        verbose_name = "speciality"

    def __str__(self):
         return f"{self.name}"


numberValidator = RegexValidator(r'^\d{8}$', 'Phone number must be entered in the format: "+999999999". Up to 15 digits allowed.')
class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone=models.CharField(max_length=15, unique=True, validators=[numberValidator])
    speciality = models.ManyToManyField(speciality, blank=True, related_name="doctors")
    class Meta:
         verbose_name_plural = "doctors"
         verbose_name = "doctor"
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.license_number}"

     
def birth_date_validator(date):
    if date >= timezone.localdate():
        raise ValidationError("Birth date cannot be in the future.")

    
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True)
    phone=models.CharField(max_length=15, unique=True, validators=[numberValidator])
    birth_date = models.DateField(blank=True, null=True, validators=[birth_date_validator])
    class Meta:
         verbose_name_plural = "patients"
         verbose_name = "patient"


       