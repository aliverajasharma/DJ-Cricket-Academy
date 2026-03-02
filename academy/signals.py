# academy/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import StudentProfile, ParentProfile, CoachProfile

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # Check user type based on registration path or email pattern
        # This is a basic implementation
        pass

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    # Save related profiles if they exist
    if hasattr(instance, 'studentprofile'):
        instance.studentprofile.save()
    if hasattr(instance, 'parentprofile'):
        instance.parentprofile.save()
    if hasattr(instance, 'coachprofile'):
        instance.coachprofile.save()