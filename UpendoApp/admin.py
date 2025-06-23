from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(DoctorProfile)
admin.site.register(Bookings)
admin.site.register(Emergency)
admin.site.register(PendingDoctor)
admin.site.register(Patients)
admin.site.register(addservices)