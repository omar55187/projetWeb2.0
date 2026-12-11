from datetime import timedelta

from django.contrib.auth.hashers import check_password
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AccountApp.models import Doctor, Patient, speciality
from AppointmentApp.models import Appointment


class DoctorCreationTests(TestCase):
    def setUp(self):
        self.speciality = speciality.objects.create(name='Cardiologie')

    def test_doctor_form_is_reachable_from_the_list(self):
        response = self.client.get(reverse('doctor_list'))

        self.assertContains(response, reverse('doctor_create'))
        self.assertEqual(self.client.get(reverse('doctor_create')).status_code, 200)

    def test_valid_form_creates_doctor_with_hashed_password_and_speciality(self):
        response = self.client.post(
            reverse('doctor_create'),
            {
                'username': 'dr_example',
                'first_name': 'Alex',
                'last_name': 'Martin',
                'email': 'alex@example.com',
                'license_number': '123456',
                'phone': '+21666666666',
                'speciality': [self.speciality.pk],
                'password': 'simple123',
            },
        )

        doctor = Doctor.objects.get(username='dr_example')
        self.assertRedirects(
            response,
            reverse('doctor_detail', kwargs={'doctor_id': doctor.pk}),
        )
        self.assertTrue(check_password('simple123', doctor.password))
        self.assertEqual(list(doctor.speciality.all()), [self.speciality])
        self.assertContains(
            self.client.get(reverse('doctor_detail', kwargs={'doctor_id': doctor.pk})),
            'Alex Martin',
        )

    def test_doctor_details_display_their_appointments(self):
        doctor = Doctor.objects.create(
            username='dr_schedule',
            license_number='654321',
            phone='87654321',
        )
        patient = Patient.objects.create(
            username='patient_schedule',
            national_id='12345678',
            phone='12348765',
            first_name='Sam',
            last_name='Patient',
        )
        Appointment.objects.create(
            doctor=doctor,
            patient=patient,
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
        )

        response = self.client.get(
            reverse('doctor_detail', kwargs={'doctor_id': doctor.pk})
        )

        self.assertContains(response, 'Sam Patient')
        self.assertContains(response, 'Consultation')
        self.assertContains(response, 'En attente')
        self.assertNotContains(response, 'Aucun rendez-vous')
