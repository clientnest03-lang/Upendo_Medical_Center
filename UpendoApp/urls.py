from django.urls import path
from . import views
from django.shortcuts import render
from django.contrib.auth import views as auth_view

urlpatterns=[
    path('',views.home, name='home'),
    path('Register-doctor', views.register, name='register'),
    path('emailverification', views.emailVerification, name='emailVerification'),
    path('verificationform', views.verificationform, name='verificationform'),
    path('login-doctor', views.loginDoctor, name='login'),
    path('doctor-dashboard', views.dashboard, name='dashboard'),
    path('DashboardEmergency', views.DashboardEmergency, name='DashboardEmergency'),
    path('emergencyinfromation', views.emergencyinfromation, name='emergencyinfromation'),
    path('respond_emergency/<int:emerg>', views.respond_emergency, name='respond_emergency'),
    path('emergency_accomplished/<int:accomplished>', views.emergency_accomplished, name='emergency_accomplished'),
    path('patients', views.patients, name='patients'),
    path('patient_Admission/<int:admit>', views.patient_Admission, name='patient_Admission'),
    path('logout-doctor', views.logout_doctor, name='logout'),
    path('Emergency_affirmation', lambda request: render(request, 'affirmation2.html'), name='Emergnecy_affirmation'),
    path('booking', views.booking, name='booking'),
    path('bookings', views.bookings, name='bookings'),
    path('approval/<int:doctor>', views.approval, name='approval'),
    path('dis_approval', views.dis_approval, name='dis_approval'),
    path('create_profile', views.createProfile, name='createprofile'),
    path('wait_for_approval', lambda request: render(request, 'wait_forApproval.html'), name='waitApproval'),
    path('admin_dashboard', views.admin_dashboard, name='admin_dashboard'),
    path('pending_doctors', views.pending_doctors, name='pending_doctors'),
    path('Services', views.Services, name='Services'),
    path('delete_service/<int:service_id>', views.delete_service, name='delete_service'),
    path('Edit_service/<int:service_id>', views.Edit_service, name='Edit_service'),
    path('viewDoctor/<int:doctor>', views.viewDoctor, name='viewDoctor'),
    path('accessDenied', lambda request: render(request, 'accessDenied.html'), name='accessDenied'),
    path('AddDoctor', views.AddDoctor, name='AddDoctor'),
    path('AddPatient', views.AddPatient, name='AddPatient'),
    path('password_reset', auth_view.PasswordResetView.as_view(template_name = 'password_Reset/password_reset_form.html'), name='password_reset'),
    path('password_reset/done/', auth_view.PasswordResetDoneView.as_view(template_name = 'password_Reset/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_view.PasswordResetConfirmView.as_view(template_name = 'password_Reset/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_view.PasswordResetDoneView.as_view(template_name = 'password_Reset/password_reset_complete.html'), name='password_reset_complete')
]
