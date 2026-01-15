from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Doctor, Patient, Appointment, Bill
from .forms import PatientRegistrationForm, DoctorRegistrationForm


# -------------------- Home --------------------
def home(request):
    return render(request, 'home.html')


# -------------------- Login --------------------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


# -------------------- Logout --------------------
def logout_view(request):
    logout(request)
    return redirect('home')


# -------------------- Patient Registration --------------------
def patient(request):
    if request.method == "POST":
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            patient = form.save()
            login(request, patient.user)
            return redirect('home')
    else:
        form = PatientRegistrationForm()
    return render(request, 'patient.html', {'form': form})


# -------------------- Doctor Registration --------------------
def doctor_registration(request):
    if request.method == "POST":
        form = DoctorRegistrationForm(request.POST)
        if form.is_valid():
            doctor = form.save()
            login(request, doctor.user)
            return redirect('home')
    else:
        form = DoctorRegistrationForm()
    return render(request, 'doctor_registration.html', {'form': form})


# -------------------- Appointment Booking --------------------
@login_required
def appointment(request):
    if request.method == "POST":
        doctor_id = request.POST.get("doctor")
        date = request.POST.get("date")
        time = request.POST.get("time")

        doctor = Doctor.objects.get(id=doctor_id)
        patient = request.user.patient

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            date=date,
            time=time
        )

        return redirect('home')

    doctors = Doctor.objects.all()
    return render(request, "appointment.html", {"doctors": doctors})


# -------------------- Billing --------------------
@login_required
def bill(request):
    if request.method == "POST":
        patient_id = request.POST.get('patient')
        service = int(request.POST.get('service'))
        doctor_fee = int(request.POST.get('doctor_fee'))
        medicine = int(request.POST.get('medicine'))

        patient = Patient.objects.get(id=patient_id)

        Bill.objects.create(
            patient=patient,
            service_charges=service,
            doctor_fee=doctor_fee,
            medicine_cost=medicine,
            total_amount=0   # calculated in save()
        )

        return redirect('success')

    patients = Patient.objects.all()
    return render(request, 'bill.html', {'patients': patients})


# -------------------- Success Page --------------------
def success(request):
    return render(request, 'success.html')
@login_required
def view_appointment(request):
    if not request.user.is_staff:
        return redirect('home')
    appointments = Appointment.objects.filter(doctor=request.user.doctor).order_by('-date', '-time')
    return render(request, 'view_appointment.html', {'appointments': appointments, 'doctor': request.user.doctor})

@login_required
def approve_appointment(request):
    if request.method == "POST" and request.user.is_staff:
        appointment_id = request.POST.get("appointment_id")
        try:
            appointment = Appointment.objects.get(id=appointment_id, doctor=request.user.doctor)
            appointment.status = "Confirmed"
            appointment.save()
        except Appointment.DoesNotExist:
            pass

    return redirect('viewappointment')