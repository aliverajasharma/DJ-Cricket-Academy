# academy/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from .models import *

class UserEditForm(UserChangeForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop('password')

class StudentProfileForm(forms.ModelForm):
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    
    class Meta:
        model = StudentProfile
        fields = ['parent', 'date_of_birth', 'phone', 'address', 'emergency_contact', 
                 'school_college', 'batting_style', 'bowling_style', 'profile_pic']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

class ParentProfileForm(forms.ModelForm):
    class Meta:
        model = ParentProfile
        fields = ['phone', 'address', 'profession', 'relationship']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

class CoachProfileForm(forms.ModelForm):
    class Meta:
        model = CoachProfile
        fields = ['phone', 'address', 'experience', 'specialization', 
                 'qualifications', 'profile_pic']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'qualifications': forms.Textarea(attrs={'rows': 4}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message', 'whatsapp_consent']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }
        labels = {
            'whatsapp_consent': 'I agree to receive updates on WhatsApp',
        }

class TrainingSessionForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    
    class Meta:
        model = TrainingSession
        fields = ['name', 'category', 'session_type', 'description', 'date', 
                 'start_time', 'end_time', 'max_students', 'level', 'location', 'price']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class StudentProgressForm(forms.ModelForm):
    date_assessed = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    
    class Meta:
        model = StudentProgress
        fields = ['session_type', 'date_assessed', 'batting_score', 'bowling_score', 
                 'fielding_score', 'fitness_score', 'theory_score', 'comments']
        widgets = {
            'comments': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'batting_score': 'Batting Score (0-100)',
            'bowling_score': 'Bowling Score (0-100)',
            'fielding_score': 'Fielding Score (0-100)',
            'fitness_score': 'Fitness Score (0-100)',
            'theory_score': 'Theory Score (0-100)',
        }

class AchievementForm(forms.ModelForm):
    date_achieved = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    
    class Meta:
        model = Achievement
        fields = ['title', 'description', 'date_achieved', 'certificate_image', 'category']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['session', 'rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
        }


# academy/forms.py - Add this form
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from .models import *

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make email required
        self.fields['email'].required = True
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user

# Keep your existing forms...
class UserEditForm(UserChangeForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop('password')