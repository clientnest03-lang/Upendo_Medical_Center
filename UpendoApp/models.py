from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class DoctorProfile(models.Model):
    # personal information
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_of_birth = models.DateField(null=True)
    gender = models.CharField(max_length=20, null = True)
    National_id = models.CharField(max_length=50, null = True)

    # professional credentials
    Medical_license = models.CharField(max_length=200, null=True)
    profession = models.CharField(max_length=500)
    Year_of_experiance = models.IntegerField(null=True)
    Medical_school = models.CharField(max_length=200, null=True)
    Graduation_year = models.CharField(max_length=200, null=True)
    
    # Practice information 
    hospital_name = models.CharField(max_length=100, null = True)
    hospital_address = models.CharField(max_length=200, null = True)
    city = models.CharField(max_length=200, null=True)
    county  = models.CharField(max_length=200, null =True)
    postal_code = models.CharField(max_length=100, null =True)
    
    #about you
    profile_pic = models.FileField(upload_to='doctor_profile', default='p.jpeg', null=True, blank=True)
    Biography = models.TextField(max_length=500, null = True)
    phone = models.CharField(max_length=20, null=True)
    certification_degree = models.FileField(upload_to='certificates', null=True, blank=True)
    approval_status = models.CharField(max_length=20, choices=[
        ('Approved', 'Approved'),
        ('Disapproved', 'Disapproved'),
        ('PendingApproval', 'PendingApproval')
    ],default='PendingApproval')

    def __str__(self):
        return f"Dr.{self.user.username} - {self.profession}"


class PendingDoctor(models.Model):
    first_name = models.CharField(max_length=100, null=True)
    second_name = models.CharField(max_length=100, null=True)
    username = models.CharField(max_length=150)
    email = models.EmailField()
    password = models.CharField(max_length=128)
    field = models.CharField(max_length=100)
    profile_pic = models.ImageField(upload_to='doctor_profile/', default='p.jpeg')
    verification_code = models.CharField(max_length=6)
    phone = models.CharField(max_length=20, null=True)
    approval_status = models.CharField(
        max_length=20, 
        choices=[
        ('Approved', 'Approved'),
        ('Disapproved', 'Disapproved'),
        ('PendingApproval', 'PendingApproval')]
        ,default='PendingApproval')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
 
 
class Bookings(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    date = models.DateField(null=True)
    time = models.TimeField(null=True)
    status =models.CharField(
        max_length=20, 
        choices=[
        ('pending Booking', 'pending Booking'),
        ('Admitted', 'Admitted'),
        ('Discharged', 'Discharged')
        ], 
        default='pending Booking')
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='booking')
    created_at_date = models.DateField(auto_now_add=True, null=True)
    Created_at_time = models.TimeField(auto_now_add=True, null = True) 


    def __str__(self):
        return f"Dr. {self.doctor.username}"
    

class Emergency(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=10)
    longitude = models.CharField(max_length=2000, null=True)
    latitude = models.CharField(max_length=2000, null=True)
    Emergency_desc = models.CharField(max_length=10000, null=True)
    
    def __str__(self):
        return self.Emergency_desc


class Patients(models.Model):
    name = models.CharField(max_length=500)
    date_of_birth = models.DateField(null=True)
    gender = models.CharField(max_length=20, null=True)
    contanct = models.CharField(max_length=20, null=True)
    email = models.CharField(max_length=200, null=True)
    address = models.CharField(max_length=100, null = True)
    medical_history = models.TextField(max_length=500, null=True, blank=True)
    report_pdf = models.FileField(null=True, upload_to='Patients_reports/')
    status = models.CharField(max_length=20, 
                              choices=
                              [
                                ("Admitted", "Addmitted"),
                                ('Pending', 'Pending'),
                                ('Discharged', 'Discharged')
                              ]
                              ,default='Pending'
                              )
    doctor2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='booking2', null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name


class discharged(models.Model):
    name = models.CharField(max_length=500)
    date_of_booking = models.DateField()
    report_pdf = models.FileField(null=True, upload_to='Patients_reports/')
    doctor3 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='booking3', null=True)

    def __str__(self):
        return self.name
    
class accomplished_emergency(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=10)
    longitude = models.CharField(max_length=2000, null=True)
    latitude = models.CharField(max_length=2000, null=True)
    Emergency_desc = models.CharField(max_length=10000, null=True)
    
    def __str__(self):
        return self.Emergency_desc


class addservices(models.Model):
    service_image = models.FileField(upload_to='serviceImages', default='p.jpeg', null=True)
    service_title = models.CharField(max_length=20, null=True)
    service_description = models.TextField(max_length=2000, null=True)

    def __str__(self):
        return self.service_title