from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'appointment_date', 'duration_minutes', 'status')
    search_fields = ('patient__last_name', 'patient__first_name', 'doctor__last_name', 'doctor__first_name', 'status')
    list_filter = ('patient', 'doctor', 'status')
    ordering = ('appointment_date',)