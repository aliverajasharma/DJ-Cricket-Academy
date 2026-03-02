from django.db import models

# Create your models here.
# academy/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import os

def coach_profile_pic_path(instance, filename):
    return f'coach_profile_pics/{instance.user.id}/{filename}'

def student_profile_pic_path(instance, filename):
    return f'student_profile_pics/{instance.user.id}/{filename}'

def gallery_image_path(instance, filename):
    return f'gallery/{instance.category}/{filename}'

class CoachProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    experience = models.IntegerField(help_text="Years of experience")
    specialization = models.CharField(max_length=100)
    qualifications = models.TextField()
    profile_pic = models.ImageField(upload_to=coach_profile_pic_path, default='default_coach.jpg')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialization}"

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    parent = models.ForeignKey('ParentProfile', on_delete=models.SET_NULL, null=True, blank=True)
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    emergency_contact = models.CharField(max_length=15)
    school_college = models.CharField(max_length=200)
    batting_style = models.CharField(max_length=50, choices=[
        ('Right Handed', 'Right Handed'),
        ('Left Handed', 'Left Handed'),
    ])
    bowling_style = models.CharField(max_length=100, blank=True)
    profile_pic = models.ImageField(upload_to=student_profile_pic_path, default='default_student.jpg')
    join_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.batting_style}"
    
    def age(self):
        import datetime
        return datetime.date.today().year - self.date_of_birth.year

class ParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    profession = models.CharField(max_length=100)
    relationship = models.CharField(max_length=50, choices=[
        ('Father', 'Father'),
        ('Mother', 'Mother'),
        ('Guardian', 'Guardian'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.relationship}"

class SessionCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon_class = models.CharField(max_length=50, default='fas fa-cricket')
    
    def __str__(self):
        return self.name

class TrainingSession(models.Model):
    SESSION_TYPES = [
        ('Batting', 'Batting'),
        ('Bowling', 'Bowling'),
        ('Fielding', 'Fielding'),
        ('Fitness', 'Fitness'),
        ('Theory', 'Theory'),
        ('Match Practice', 'Match Practice'),
    ]
    
    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.ForeignKey(SessionCategory, on_delete=models.CASCADE)
    session_type = models.CharField(max_length=50, choices=SESSION_TYPES)
    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE)
    description = models.TextField()
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_students = models.IntegerField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    location = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def registered_count(self):
        return self.sessionregistration_set.filter(is_confirmed=True).count()
    
    def available_slots(self):
        return self.max_students - self.registered_count()
    
    def __str__(self):
        return f"{self.name} - {self.date}"

class SessionRegistration(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    session = models.ForeignKey(TrainingSession, on_delete=models.CASCADE)
    registration_date = models.DateTimeField(auto_now_add=True)
    payment_status = models.BooleanField(default=False)
    is_confirmed = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['student', 'session']
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.session.name}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    whatsapp_consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"

class Achievement(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_achieved = models.DateField()
    certificate_image = models.ImageField(upload_to='achievements/', blank=True, null=True)
    category = models.CharField(max_length=100, choices=[
        ('Tournament', 'Tournament'),
        ('Skill', 'Skill'),
        ('Academic', 'Academic'),
        ('Other', 'Other'),
    ])
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.title}"

class StudentProgress(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE)
    session_type = models.CharField(max_length=50, choices=TrainingSession.SESSION_TYPES)
    date_assessed = models.DateField()
    batting_score = models.IntegerField(help_text="Out of 100", default=0)
    bowling_score = models.IntegerField(help_text="Out of 100", default=0)
    fielding_score = models.IntegerField(help_text="Out of 100", default=0)
    fitness_score = models.IntegerField(help_text="Out of 100", default=0)
    theory_score = models.IntegerField(help_text="Out of 100", default=0)
    comments = models.TextField()
    
    def overall_score(self):
        scores = [self.batting_score, self.bowling_score, self.fielding_score, 
                 self.fitness_score, self.theory_score]
        return sum(scores) // len(scores)
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.date_assessed}"

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('Cash', 'Cash'),
        ('Card', 'Card'),
        ('UPI', 'UPI'),
        ('Bank Transfer', 'Bank Transfer'),
    ]
    
    PAYMENT_STATUS = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
        ('Refunded', 'Refunded'),
    ]
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    session_registration = models.ForeignKey(SessionRegistration, on_delete=models.CASCADE, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='Pending')
    transaction_id = models.CharField(max_length=100, blank=True)
    payment_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField()
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - ₹{self.amount}"

class GalleryImage(models.Model):
    CATEGORIES = [
        ('Training', 'Training'),
        ('Matches', 'Matches'),
        ('Events', 'Events'),
        ('Achievements', 'Achievements'),
        ('Infrastructure', 'Infrastructure'),
    ]
    
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, choices=CATEGORIES)
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class Feedback(models.Model):
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    session = models.ForeignKey(TrainingSession, on_delete=models.CASCADE, null=True, blank=True)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.rating} Stars"

class Attendance(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    session = models.ForeignKey(TrainingSession, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=[
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
        ('Leave', 'Leave'),
    ])
    check_in_time = models.TimeField(null=True, blank=True)
    check_out_time = models.TimeField(null=True, blank=True)
    remarks = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['student', 'session', 'date']
    
    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.date} - {self.status}"