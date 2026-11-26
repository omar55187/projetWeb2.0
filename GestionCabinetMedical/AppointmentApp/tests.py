import shutil
import tempfile
from datetime import timedelta

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError
from django.test import TestCase, override_settings
from django.utils import timezone

# pyrefly: ignore[missing-import]
from AccountApp.models import Doctor, Patient
# pyrefly: ignore[missing-import]
from AppointmentApp.models import Appointment


TEMP_MEDIA_ROOT = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class AppointmentModelTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA_ROOT, ignore_errors=True)
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='dr_smith',
            password='password123',
            license_number='123456',
            phone='12345678',
        )
        self.patient = Patient.objects.create_user(
            username='pat_doe',
            password='password123',
            national_id='87654321',
            phone='87654321',
        )
        self.future_date = timezone.now() + timedelta(days=2)
        self.past_date = timezone.now() - timedelta(days=2)

    def test_valid_future_appointment_defaults(self):
        appt = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            reason='Consultation générale',
            appointment_date=self.future_date,
        )
        appt.full_clean()
        appt.save()

        self.assertEqual(appt.status, Appointment.Status.PENDING)
        self.assertEqual(appt.duration_minutes, 30)
        self.assertIsNotNone(appt.created_at)
        self.assertIsNotNone(appt.updated_at)

    def test_past_appointment_date_rejected_on_creation(self):
        appt = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            reason='Contrôle',
            appointment_date=self.past_date,
        )
        with self.assertRaises(ValidationError) as ctx:
            appt.full_clean()
        self.assertIn('appointment_date', ctx.exception.message_dict)

    def test_past_appointment_modifiable_without_changing_date(self):
        # Saved bypassing full_clean to simulate an appointment whose date is now in the past
        appt = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason='Consultation passée',
            appointment_date=self.past_date,
        )
        appt.status = Appointment.Status.CONFIRMED
        appt.prescription = SimpleUploadedFile('ordonnance.pdf', b'%PDF-1.4 test', content_type='application/pdf')
        appt.full_clean()
        appt.save()
        self.assertEqual(appt.status, Appointment.Status.CONFIRMED)

    def test_changing_date_to_past_rejected(self):
        appt = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason='Consultation',
            appointment_date=self.future_date,
        )
        appt.appointment_date = self.past_date
        with self.assertRaises(ValidationError) as ctx:
            appt.full_clean()
        self.assertIn('appointment_date', ctx.exception.message_dict)

    def test_prescription_non_pdf_rejected(self):
        appt = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            reason='Suivi',
            appointment_date=self.future_date,
            prescription=SimpleUploadedFile('notes.txt', b'not a pdf', content_type='text/plain'),
        )
        with self.assertRaises(ValidationError) as ctx:
            appt.full_clean()
        self.assertIn('prescription', ctx.exception.message_dict)

    def test_unique_doctor_appointment_date_constraint(self):
        Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason='RDV 1',
            appointment_date=self.future_date,
        )
        patient2 = Patient.objects.create_user(
            username='pat_two',
            password='password123',
            national_id='11112222',
            phone='11112222',
        )
        with self.assertRaises(IntegrityError):
            Appointment.objects.create(
                doctor=self.doctor,
                patient=patient2,
                reason='RDV 2 même créneau',
                appointment_date=self.future_date,
            )

    def test_ordering_by_appointment_date(self):
        later = self.future_date + timedelta(hours=3)
        earlier = self.future_date + timedelta(hours=1)
        a2 = Appointment.objects.create(
            doctor=self.doctor, patient=self.patient, reason='Later', appointment_date=later
        )
        a1 = Appointment.objects.create(
            doctor=self.doctor, patient=self.patient, reason='Earlier', appointment_date=earlier
        )
        self.assertEqual(list(Appointment.objects.all()), [a1, a2])
