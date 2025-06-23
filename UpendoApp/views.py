from django.shortcuts import render, redirect
from django.core.mail import send_mail,EmailMultiAlternatives
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import *
from django.conf import settings
from django.template.loader import render_to_string
import string
import random

# Doctor's previlages
def home(request):
    doctors = DoctorProfile.objects.all()[:4]
    service = addservices.objects.all()[:8]
    return render(request, 'index.html', {'doctors': doctors, 'services':service})

def register(request):
    if request.method == "POST":
        firstName = request.POST['regFirstName']
        lastName = request.POST['regLastName']
        email = request.POST['regEmail']
        password1 = request.POST['regPassword']
        password2 = request.POST['regConfirmPassword']
        phone = request.POST['regPhone']
    
        code1 = ''
        if password1 == password2:
            if User.objects.filter(username = firstName).exists():
                messages.info(request, 'The user already exists! if you have an accont please login')
                return redirect('register')
            elif User.objects.filter(email = email):
                messages.info(request, 'The email has already been used!!')
                return redirect('register')
            else:
                subject = 'Email verification'
                from_email = settings.EMAIL_HOST_USER
                to_email = [email]
                text_content = 'From Upendo|email verification'
                source = string.digits
                for x in range(6):
                    code1+=random.choice(source)
                verificaiton_code = code1
                html_content = render_to_string('emails/email_V.html', {
                    'V_Code':verificaiton_code,
                    'name': firstName,
                    'verification_link':'http://127.0.0.1:8000/verificationform'
                })
                message = EmailMultiAlternatives(subject, text_content, from_email, to_email)
                message.attach_alternative(html_content, 'text/html')
                message.send() 
                
                PendingDoctor.objects.create(
                    first_name = firstName,
                    second_name = lastName,
                    username = firstName,
                    email = email,
                    password =password1,
                    phone = phone,
                    verification_code = verificaiton_code
                    )
                
                request.session['username'] = firstName
                request.session['email'] = email
                return redirect('verificationform')
                
        else:
            messages.info(request, 'The passwords do not match')
            return redirect('register')
    return render(request, 'Register-doctor.html')

def emailVerification(request):
    context = {
        'email':request.session.get('email', 'not given')
    }
    return render(request, 'emailVerfication_page.html', context)

def verificationform(request):
    username = request.session.get('username', 'not given')
    pendings = PendingDoctor.objects.filter(username=username).order_by('-id') 
    pending = pendings.first()
    if request.method == "POST":    
        code = request.POST["otpCode"].strip()
        if code == pending.verification_code:
            User.objects.create_user(username=username, 
                                     first_name = pending.first_name, 
                                     last_name = pending.second_name,
                                     email=pending.email, password=pending.password)
            return redirect('createprofile')
        else:
            messages.info(request, 'Invalid code! please try again!')
    return render(request, 'verificationform.html', { 'email': pending.email})

# @login_required(login_url='login')
def createProfile(request):
    if request.method == "POST":
        medicalLicense = request.POST['medicalLicense']
        speciality = request.POST['specialty']
        experienceYears = request.POST['experienceYears']
        city = request.POST['city']
        county = request.POST['county']
        bio = request.POST['bio']
        dateOfBirth = request.POST['dateOfBirth']
        gender = request.POST['gender']
        National_id = request.POST['nationalIdPassport']
        medicalschool = request.POST['medicalSchool']
        graduationYear = request.POST['graduationYear']
        HospitalName = request.POST['hospitalName']
        HospitalAddress = request.POST['hospitalAddress']
        PostalCode = request.POST['postalCode']
        certification_degrees =request.FILES.get('certificationFile')
        profilePicture = request.FILES.get('profilePicture')
        username  = request.session.get('username', 'username not found')
        pending_info = PendingDoctor.objects.filter(username = username)
        pending = pending_info.first()
        user2 = request.user

        if profilePicture == None:
            DoctorProfile.objects.create(
                # personal information
                user = User.objects.get(username = username),
                date_of_birth = dateOfBirth,
                gender = gender,
                National_id = National_id,

                # Professional credentails
                Medical_license = medicalLicense,
                profession = speciality,
                Year_of_experiance = experienceYears,
                Medical_school = medicalschool,
                Graduation_year = graduationYear,

                #practice infromation
                hospital_name = HospitalName,
                hospital_address = HospitalAddress,
                city = city,
                county = county,
                postal_code = PostalCode,

                # about you
                Biography = bio,
                phone = pending.phone,
                certification_degree = certification_degrees,
            )
        else:
            DoctorProfile.objects.create(
                # personal information
                user = User.objects.get(username = username),
                date_of_birth = dateOfBirth,
                gender = gender,
                National_id = National_id,

                # Professional credentails
                Medical_license = medicalLicense,
                profession = speciality,
                Year_of_experiance = experienceYears,
                Medical_school = medicalschool,
                Graduation_year = graduationYear,

                #practice infromation
                hospital_name = HospitalName,
                hospital_address = HospitalAddress,
                city = city,
                county = county,
                postal_code = PostalCode,

                # about you
                profile_pic = profilePicture,
                Biography = bio,
                phone = pending.phone,
                certification_degree = certification_degrees,
            )
            
        return redirect('login')
    return render(request, 'createprofile.html')


def loginDoctor(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        if PendingDoctor.objects.filter(username = username).exists():
            return redirect('waitApproval')
        else: 
            user = authenticate(request, username = username, password = password)
            if user is not None and user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')
            elif user is not None and not user.is_superuser:
                login(request, user)
                if DoctorProfile.objects.filter(user = user).exists():
                    return redirect('dashboard')
                else:
                    return redirect('createprofile')
            else:
                messages.info(request,'The user does not exists!')
                return redirect('login') 
    return render(request, 'login.html')


@login_required(login_url='login')
def dashboard(request):
    bookings = request.user.booking.all()
    patient_record = request.user.booking2.all()
    emergency_count = Emergency.objects.all().count()
    accomplished_emergency_count = accomplished_emergency.objects.all().count()
    count = 0
    for booking in bookings:
        if booking.status == "pending Booking":
            count+=1
    bookings_count = count
    patients_count = patient_record.count()
    context = {
        'bookings':bookings,
        'emergency_count':emergency_count,
        'booking_count':bookings_count,
        'patients_count':patients_count,
        'accomplished_emergency_count':accomplished_emergency_count
        }
    return render(request, 'dashboard2.html', context)


@login_required(login_url='login')
def DashboardEmergency(request):
    emergency_content = Emergency.objects.all()
    context = {
        'emergencies':emergency_content
    }
    return render(request, 'emergencynotifications.html', context)


@login_required(login_url='login')
def respond_emergency(request, emerg):
    emergency_content = Emergency.objects.get(id=emerg)
    context = {
        "SpecificEmergency":emergency_content,
    }
    return render(request, 'emergencyinfromation.html', context)


@login_required(login_url='login')
def emergency_accomplished(request, accomplished):
    emergency_content = Emergency.objects.get(id=accomplished)
    accomplished_emergency.objects.create(
        name = emergency_content.name,
        contact = emergency_content.contact,
        longitude = emergency_content.longitude,
        latitude = emergency_content.latitude,
        Emergency_desc = emergency_content.Emergency_desc
    )
    emergency_content.delete()
    return redirect('DashboardEmergency')


@login_required(login_url='login')
def patients(request):
    patient_record = request.user.booking2.all()
    context = {
        "patients":patient_record
    }
    return render(request, 'patients/patients_page.html', context)



@login_required(login_url='login')
def patient_Admission(request, admit):
    patients_id = Bookings.objects.get(id=admit)
    booking_count = Bookings.objects.all().count()
    if not patients_id.status == "Admitted":
        Patients.objects.create(
            name = patients_id.name,
            doctor2 = request.user,
            status = 'Additted'
        )
        patients_id.status='Admitted'
        patients_id.save()

    return redirect('dashboard')

def bookings(request):
    bookings = request.user.booking.all()
    bookings_count = bookings.count()
    return render(request, 'bookings.html',{
        'bookings': bookings,
        'booking_count':bookings_count})

@login_required(login_url='login')
def AddPatient(request):
    if request.method == "POST":
        fullName = request.POST['fullName']
        DateOfBirth = request.POST['dateOfBirth']
        Gender = request.POST['gender']
        contact = request.POST['contactNumber']
        email = request.POST['email']
        address = request.POST['address']
        medicalHistory = request.POST['medicalHistory']
        request.user.booking2.create(
            name = fullName,
            date_of_birth = DateOfBirth,
            gender = Gender,
            contanct = contact,
            email = email,
            address = address,
            medical_history = medicalHistory,
        )

        request.user.booking.create(
            name = fullName,
            email=email, 
            phone = contact,
            status = 'Admitted')
        
        messages.info(request, 'The patient is successfully created')
        return redirect('AddPatient')

    return render(request, 'createPatient.html')


@login_required(login_url="login")
def logout_doctor(request):
    logout(request)
    return redirect('home')


# Patient's previlages
def booking(request):
    if request.method == 'POST':
        Bookings.objects.create(
            name = request.POST['fullname'],
            email = request.POST['email'],
            phone = request.POST['phone'],
            date = request.POST['date'],
            time = request.POST['time'],
            doctor = User.objects.get(username = request.POST['doctor'])
        )
        return redirect('home')
        

def emergencyinfromation(request):
    if request.method == "POST":
        name = request.POST['name']
        contact = request.POST['contact']
        longitude = request.POST['log']
        latitude = request.POST['lat']
        description = request.POST['emergency-description']
        Emergency.objects.create(
            name = name,
            contact = contact,
            longitude = longitude,
            latitude = latitude,
            Emergency_desc = description
        )
        request.session['name'] = name
        return redirect('Emergnecy_affirmation')
    return render(request, 'index.html')


# Admin's Previlages
@login_required(login_url='login')
def approval(request, doctor):
    if request.user.is_superuser:
        TheApproved = PendingDoctor.objects.get(id=doctor)
        username = TheApproved.username
        ApprovedUser = User.objects.get(username = username)
        from_email = settings.EMAIL_HOST_USER
        to_email = [TheApproved.email]
        title = 'You have been approved'
        text_content = 'You have been successfully approved for login at Upendo Medical Center. Welcome onboard!'
        HTML_content = render_to_string('emails/approvalEmail.html', {
            'name':TheApproved.username,
            'link':"http://127.0.0.1:8000/login-doctor"
        })
        message = EmailMultiAlternatives(title, text_content, from_email, to_email)
        message.attach_alternative(HTML_content, 'text/html')
        message.send()
        ApprovedDoc = DoctorProfile.objects.get(user=ApprovedUser)
        ApprovedDoc.approval_status = 'Approved'
        ApprovedDoc.save()
        TheApproved.delete()

        return redirect('pending_doctors')
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def dis_approval(request):
    if request.user.is_superuser:
        return render(request, 'disapproval.html')
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def admin_dashboard(request):
    if request.user.is_superuser:
        pending_approval_count= PendingDoctor.objects.all()
        available_doctors = DoctorProfile.objects.all()
        emergency_count = Emergency.objects.all().count()
        accomplished_emergency_count = accomplished_emergency.objects.all().count()
        context = {
            'accomplished_emergency_count':accomplished_emergency_count,
            'pending_approval_count':pending_approval_count.count(),
            'avaliable_doctors':available_doctors,
            'pending_approval':pending_approval_count,
            'emergency_count':emergency_count
        }
        return render(request, 'adminDashboard.html', context)
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def pending_doctors(request):
    if request.user.is_superuser:
        context = {
            'pending_approval':PendingDoctor.objects.all()
        }
        return render(request, 'pendingDoctors.html', context)
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def Services(request):
    if request.user.is_superuser:
        if request.method == "POST":
            service_image = request.FILES.get('service_image')
            service_title = request.POST['service_title']
            service_description = request.POST['service_description']
            if addservices.objects.filter(service_title = service_title).exists():
                messages.info(request, 'Sorry the But the service Already exists!!')
            else:
                addservices.objects.create(
                    service_image = service_image,
                    service_title = service_title,
                    service_description = service_description,
                )
                messages.info(request, 'The service is Successfully added.')
        service = addservices.objects.all()
        services_count = service.count()
        return render(request, 'services.html', {'services':service, "services_count":services_count}) 
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def delete_service(request, service_id):
    if request.user.is_superuser:
        service = addservices.objects.get(id = service_id)
        service.delete()
        return redirect('Services') 
    else:
        return redirect('accessDenied')

@login_required(login_url='login')
def Edit_service(request, service_id):
    pass

@login_required(login_url='login')
def viewDoctor(request, doctor):
    if request.user.is_superuser:
        doctor1 = User.objects.get(id = doctor)
        booking_count = doctor1.booking.all().count()
        bookings = doctor1.booking.all()
        patients_count = doctor1.booking2.all().count()
        doctor_profile = DoctorProfile.objects.get(user = doctor1)
        doctor_patients = doctor1.booking2.all()
        context = {
            'bookings':bookings,
            'doctor_profile':doctor_profile,
            'doctor':doctor1,
            'booking_count':booking_count,
            'patients_count':patients_count,
            'patients': doctor_patients,
        }
        return render(request, 'doctorProfile.html', context)
    else:
        return redirect('accessDenied')
    
@login_required(login_url='login')
def AddDoctor(request):
    if request.method == 'POST':
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        date_of_birth = request.POST['dob']
        gender = request.POST['gender']
        nationalID = request.POST['nationalId']
        medicalLicense = request.POST['medicalLicense']
        profession = request.POST['specialty']
        yearExperiance = request.POST['yearsExperience']
        medicalSchool = request.POST['medicalSchool']
        graduationYear = request.POST['graduationYear']
        hospitalName = request.POST['clinicName']
        hospitalAddress = request.POST['clinicAddress']
        city = request.POST['city']
        county = request.POST['county']
        postalCode = request.POST['postalCode']
        password1 = request.POST['password']
        password2 = request.POST['confirmPassword']
        username = request.POST['username']

        if password1 == password2:
            if not User.objects.filter(username = firstName).exists():
                if username != None:
                    user = User.objects.create_user(
                        username=username,
                        first_name = firstName,
                        last_name = lastName,
                        email= email, 
                        password = password1,
                    )
                    DoctorProfile.objects.create(
                        user=user,
                        date_of_birth = date_of_birth,
                        gender = gender,
                        National_id = nationalID,
                        Medical_license = medicalLicense,
                        profession = profession,
                        Year_of_experiance= yearExperiance,
                        Medical_school = medicalSchool,
                        Graduation_year = graduationYear,
                        hospital_name = hospitalName,
                        hospital_address = hospitalAddress,
                        city = city,
                        county =county,
                        postal_code = postalCode,
                        phone = phone,
                        approval_status = 'Approved'
                    )
                else:
                    user = User.objects.create_user(
                        username=firstName,
                        first_name = firstName,
                        last_name = lastName,
                        email= email, 
                        password = password1,
                    )
                    DoctorProfile.objects.create(
                        user=user,
                        date_of_birth = date_of_birth,
                        gender = gender,
                        National_id = nationalID,
                        Medical_license = medicalLicense,
                        profession = profession,
                        Year_of_experiance= yearExperiance,
                        Medical_school = medicalSchool,
                        Graduation_year = graduationYear,
                        hospital_name = hospitalName,
                        hospital_address = hospitalAddress,
                        city = city,
                        county =county,
                        postal_code = postalCode,
                        phone = phone,
                        approval_status = 'Approved'
                    )
            else:   
                messages.info(request, 'The user exists!!')
                return redirect('AddDoctor')
        else:
            messages.info(request, 'The passwords Do Not much ')
            return redirect('AddDoctor')
    return render(request, 'AddDoctor.html')