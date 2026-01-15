from django.db import models
from django.contrib.auth.models import User


# -------------------- Doctor Model --------------------
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    consultation_fee = models.IntegerField(default=500)

    def __str__(self):
        return self.name


# -------------------- Patient Model --------------------
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(
        max_length=10,
        choices=[('Male', 'Male'), ('Female', 'Female')]
    )
    mobile = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.full_name


# -------------------- Appointment Model --------------------
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Confirmed', 'Confirmed'),
            ('Completed', 'Completed'),
            ('Cancelled', 'Cancelled'),
        ],
        default='Pending'
    )

    def __str__(self):
        return f"{self.patient.full_name} - {self.doctor.name}"


# -------------------- Bill Model --------------------
class Bill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    service_charges = models.IntegerField()
    doctor_fee = models.IntegerField()
    medicine_cost = models.IntegerField()
    total_amount = models.IntegerField()
    bill_date = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_amount = (
            self.service_charges +
            self.doctor_fee +
            self.medicine_cost
        )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Bill - {self.patient.full_name} - ₹{self.total_amount}"
