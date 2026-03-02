from django.contrib import admin

# Register your models here.
# academy/admin.py
from django.contrib import admin
from .models import *

@admin.register(CoachProfile)
class CoachProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialization', 'experience', 'is_active']
    list_filter = ['is_active', 'specialization']
    search_fields = ['user__first_name', 'user__last_name', 'specialization']

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'batting_style', 'join_date', 'is_active']
    list_filter = ['is_active', 'batting_style', 'join_date']
    search_fields = ['user__first_name', 'user__last_name', 'school_college']

@admin.register(ParentProfile)
class ParentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'relationship', 'phone']
    search_fields = ['user__first_name', 'user__last_name']

@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = ['name', 'session_type', 'coach', 'date', 'start_time', 'available_slots']
    list_filter = ['session_type', 'level', 'is_active', 'date']
    search_fields = ['name', 'coach__user__first_name', 'coach__user__last_name']

@admin.register(SessionRegistration)
class SessionRegistrationAdmin(admin.ModelAdmin):
    list_display = ['student', 'session', 'registration_date', 'payment_status', 'is_confirmed']
    list_filter = ['payment_status', 'is_confirmed', 'registration_date']
    search_fields = ['student__user__first_name', 'student__user__last_name']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject']

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['student', 'title', 'category', 'date_achieved']
    list_filter = ['category', 'date_achieved']
    search_fields = ['title', 'student__user__first_name']

@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'coach', 'date_assessed', 'overall_score']
    list_filter = ['date_assessed', 'session_type']
    search_fields = ['student__user__first_name', 'coach__user__first_name']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['student', 'amount', 'payment_status', 'payment_date']
    list_filter = ['payment_status', 'payment_method', 'payment_date']
    search_fields = ['student__user__first_name', 'transaction_id']

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'uploaded_at', 'is_featured']
    list_filter = ['category', 'is_featured']
    search_fields = ['title', 'description']

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['student', 'rating', 'session', 'created_at', 'is_approved']
    list_filter = ['rating', 'is_approved', 'created_at']
    search_fields = ['student__user__first_name', 'comment']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'session', 'date', 'status']
    list_filter = ['status', 'date']
    search_fields = ['student__user__first_name']

admin.site.register(SessionCategory)