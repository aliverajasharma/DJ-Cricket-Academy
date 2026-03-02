# academy/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q
from .models import *
from .forms import *
import datetime

def home(request):
    featured_sessions = TrainingSession.objects.filter(is_active=True, date__gte=datetime.date.today()).order_by('date')[:4]
    achievements = Achievement.objects.all().order_by('-date_achieved')[:6]
    gallery_images = GalleryImage.objects.filter(is_featured=True)[:8]
    coaches = CoachProfile.objects.filter(is_active=True)[:4]
    
    context = {
        'featured_sessions': featured_sessions,
        'achievements': achievements,
        'gallery_images': gallery_images,
        'coaches': coaches,
    }
    return render(request, 'academy/home.html', context)

def about(request):
    coaches = CoachProfile.objects.filter(is_active=True)
    stats = {
        'total_students': StudentProfile.objects.filter(is_active=True).count(),
        'total_coaches': coaches.count(),
        'total_sessions': TrainingSession.objects.filter(is_active=True).count(),
        'achievements': Achievement.objects.count(),
    }
    
    context = {
        'coaches': coaches,
        'stats': stats,
    }
    return render(request, 'academy/about.html', context)

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            
            # Send WhatsApp message if consent given
            if contact_message.whatsapp_consent:
                # In production, integrate with WhatsApp API
                pass
            
            messages.success(request, 'Your message has been sent successfully! We will contact you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'academy/contact.html', {'form': form})

def gallery(request):
    images = GalleryImage.objects.all().order_by('-uploaded_at')
    categories = GalleryImage.CATEGORIES
    
    selected_category = request.GET.get('category')
    if selected_category:
        images = images.filter(category=selected_category)
    
    context = {
        'images': images,
        'categories': categories,
        'selected_category': selected_category,
    }
    return render(request, 'academy/gallery.html', context)

def session_list(request):
    sessions = TrainingSession.objects.filter(is_active=True, date__gte=datetime.date.today())
    
    # Filtering
    session_type = request.GET.get('type')
    level = request.GET.get('level')
    
    if session_type:
        sessions = sessions.filter(session_type=session_type)
    if level:
        sessions = sessions.filter(level=level)
    
    context = {
        'sessions': sessions,
        'session_types': TrainingSession.SESSION_TYPES,
        'levels': TrainingSession.LEVEL_CHOICES,
    }
    return render(request, 'academy/session_list.html', context)

def session_detail(request, pk):
    session = get_object_or_404(TrainingSession, pk=pk)
    is_registered = False
    if request.user.is_authenticated and hasattr(request.user, 'studentprofile'):
        is_registered = SessionRegistration.objects.filter(
            student=request.user.studentprofile,
            session=session
        ).exists()
    
    context = {
        'session': session,
        'is_registered': is_registered,
        'available_slots': session.available_slots(),
    }
    return render(request, 'academy/session_detail.html', context)

# Registration Views
# academy/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import CustomUserCreationForm, StudentProfileForm
from .models import StudentProfile

def register_student(request):
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        student_form = StudentProfileForm(request.POST, request.FILES)
        
        if user_form.is_valid() and student_form.is_valid():
            # Save user
            user = user_form.save()
            
            # Save student profile
            student_profile = student_form.save(commit=False)
            student_profile.user = user
            student_profile.save()
            
            # Log the user in
            username = user_form.cleaned_data.get('username')
            password = user_form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
            
            return redirect('dashboard')  # Or wherever you want to redirect
            
    else:
        user_form = CustomUserCreationForm()
        student_form = StudentProfileForm()
    
    return render(request, 'academy/register_student.html', {
        'user_form': user_form,
        'student_form': student_form,
    })
    
# academy/views.py - Update register_parent function

def register_parent(request):
    if request.method == 'POST':
        # Change from UserCreationForm to CustomUserCreationForm
        user_form = CustomUserCreationForm(request.POST)  # Changed this line
        parent_form = ParentProfileForm(request.POST)
        
        # Handle children information from the form
        child_names = request.POST.getlist('child_name[]')
        child_ages = request.POST.getlist('child_age[]')
        child_genders = request.POST.getlist('child_gender[]')
        emergency_contact = request.POST.get('emergency_contact', '')
        
        if user_form.is_valid() and parent_form.is_valid():
            # Save user
            user = user_form.save()
            
            # Save parent profile
            parent_profile = parent_form.save(commit=False)
            parent_profile.user = user
            parent_profile.save()
            
            # Create children profiles if provided
            for i in range(len(child_names)):
                if child_names[i]:  # Only create if name is provided
                    # Create a child user first
                    child_username = f"{user.username}_child_{i+1}"
                    child_email = f"{child_username}@example.com"  # Default email
                    
                    # Create child user (simplified - you might want to improve this)
                    # In production, you'd want to generate a proper email and password
                    child_user = User.objects.create_user(
                        username=child_username,
                        email=child_email,
                        password='temp_password_123',  # Default password
                        first_name=child_names[i]
                    )
                    
                    # Create student profile for the child
                    StudentProfile.objects.create(
                        user=child_user,
                        parent=parent_profile,
                        phone=parent_profile.phone,  # Use parent's phone
                        address=parent_profile.address,  # Use parent's address
                        emergency_contact=emergency_contact if emergency_contact else parent_profile.phone,
                        date_of_birth=datetime.date.today() - datetime.timedelta(days=int(child_ages[i]) * 365) if child_ages[i] and child_ages[i].isdigit() else None
                    )
            
            messages.success(request, 'Parent registration successful! Please login.')
            return redirect('login')
    else:
        user_form = CustomUserCreationForm()  # Changed this line
        parent_form = ParentProfileForm()
    
    return render(request, 'academy/register_parent.html', {
        'user_form': user_form,
        'parent_form': parent_form,
    })

def register_coach(request):
    if request.method == 'POST':
        # Change from UserCreationForm to CustomUserCreationForm
        user_form = CustomUserCreationForm(request.POST)  # Changed this line
        coach_form = CoachProfileForm(request.POST, request.FILES)
        
        if user_form.is_valid() and coach_form.is_valid():
            user = user_form.save()
            coach_profile = coach_form.save(commit=False)
            coach_profile.user = user
            coach_profile.save()
            
            messages.success(request, 'Coach registration successful! Please wait for admin approval.')
            return redirect('login')
    else:
        user_form = CustomUserCreationForm()  # Changed this line
        coach_form = CoachProfileForm()
    
    return render(request, 'academy/register_coach.html', {
        'user_form': user_form,
        'coach_form': coach_form,
    })

# Student Dashboard Views
@login_required
def student_dashboard(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    upcoming_sessions = SessionRegistration.objects.filter(
        student=student,
        session__date__gte=datetime.date.today(),
        is_confirmed=True
    ).order_by('session__date')[:5]
    
    recent_progress = StudentProgress.objects.filter(student=student).order_by('-date_assessed')[:3]
    recent_achievements = Achievement.objects.filter(student=student).order_by('-date_achieved')[:3]
    
    context = {
        'student': student,
        'upcoming_sessions': upcoming_sessions,
        'recent_progress': recent_progress,
        'recent_achievements': recent_achievements,
    }
    return render(request, 'academy/student_dashboard.html', context)

@login_required
def student_profile(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    return render(request, 'academy/student_profile.html', {'student': student})

@login_required
def edit_student_profile(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    
    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        student_form = StudentProfileForm(request.POST, request.FILES, instance=student)
        
        if user_form.is_valid() and student_form.is_valid():
            user_form.save()
            student_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('student_profile')
    else:
        user_form = UserEditForm(instance=request.user)
        student_form = StudentProfileForm(instance=student)
    
    return render(request, 'academy/edit_student_profile.html', {
        'user_form': user_form,
        'student_form': student_form,
    })

@login_required
def my_sessions(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    registrations = SessionRegistration.objects.filter(student=student).order_by('-registration_date')
    
    context = {
        'registrations': registrations,
    }
    return render(request, 'academy/my_sessions.html', context)

@login_required
def register_for_session(request, session_id):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    session = get_object_or_404(TrainingSession, pk=session_id)
    student = request.user.studentprofile
    
    # Check if already registered
    if SessionRegistration.objects.filter(student=student, session=session).exists():
        messages.warning(request, 'You are already registered for this session.')
        return redirect('session_detail', pk=session_id)
    
    # Check if session has available slots
    if session.available_slots() <= 0:
        messages.error(request, 'This session is full. Please choose another session.')
        return redirect('session_detail', pk=session_id)
    
    # Register for session
    registration = SessionRegistration.objects.create(
        student=student,
        session=session,
        is_confirmed=True  # Auto-confirm for now
    )
    
    messages.success(request, f'Successfully registered for {session.name}!')
    return redirect('my_sessions')

@login_required
def student_progress(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    progress_list = StudentProgress.objects.filter(student=student).order_by('-date_assessed')
    
    # Calculate averages
    batting_avg = progress_list.aggregate(models.Avg('batting_score'))['batting_score__avg'] or 0
    bowling_avg = progress_list.aggregate(models.Avg('bowling_score'))['bowling_score__avg'] or 0
    fielding_avg = progress_list.aggregate(models.Avg('fielding_score'))['fielding_score__avg'] or 0
    
    context = {
        'progress_list': progress_list,
        'batting_avg': batting_avg,
        'bowling_avg': bowling_avg,
        'fielding_avg': fielding_avg,
    }
    return render(request, 'academy/student_progress.html', context)

@login_required
def student_achievements(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    achievements = Achievement.objects.filter(student=student).order_by('-date_achieved')
    
    context = {
        'achievements': achievements,
    }
    return render(request, 'academy/student_achievements.html', context)

@login_required
def student_attendance(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    attendance_records = Attendance.objects.filter(student=student).order_by('-date')
    
    # Calculate attendance statistics
    total_sessions = attendance_records.count()
    present_count = attendance_records.filter(status='Present').count()
    attendance_percentage = (present_count / total_sessions * 100) if total_sessions > 0 else 0
    
    context = {
        'attendance_records': attendance_records,
        'total_sessions': total_sessions,
        'present_count': present_count,
        'attendance_percentage': round(attendance_percentage, 2),
    }
    return render(request, 'academy/student_attendance.html', context)

@login_required
def student_payments(request):
    if not hasattr(request.user, 'studentprofile'):
        messages.error(request, 'Access denied. Student profile required.')
        return redirect('home')
    
    student = request.user.studentprofile
    payments = Payment.objects.filter(student=student).order_by('-payment_date')
    
    context = {
        'payments': payments,
    }
    return render(request, 'academy/student_payments.html', context)

# Coach Dashboard Views
@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def coach_dashboard(request):
    coach = request.user.coachprofile
    today = datetime.date.today()
    
    today_sessions = TrainingSession.objects.filter(
        coach=coach,
        date=today,
        is_active=True
    )
    
    upcoming_sessions = TrainingSession.objects.filter(
        coach=coach,
        date__gte=today,
        is_active=True
    ).exclude(date=today).order_by('date')[:5]
    
    total_students = SessionRegistration.objects.filter(
        session__coach=coach,
        session__date__gte=today
    ).values('student').distinct().count()
    
    context = {
        'coach': coach,
        'today_sessions': today_sessions,
        'upcoming_sessions': upcoming_sessions,
        'total_students': total_students,
    }
    return render(request, 'academy/coach_dashboard.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def coach_profile(request):
    coach = request.user.coachprofile
    return render(request, 'academy/coach_profile.html', {'coach': coach})

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def edit_coach_profile(request):
    coach = request.user.coachprofile
    
    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        coach_form = CoachProfileForm(request.POST, request.FILES, instance=coach)
        
        if user_form.is_valid() and coach_form.is_valid():
            user_form.save()
            coach_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('coach_profile')
    else:
        user_form = UserEditForm(instance=request.user)
        coach_form = CoachProfileForm(instance=coach)
    
    return render(request, 'academy/edit_coach_profile.html', {
        'user_form': user_form,
        'coach_form': coach_form,
    })

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def manage_sessions(request):
    coach = request.user.coachprofile
    sessions = TrainingSession.objects.filter(coach=coach).order_by('-date')
    
    context = {
        'sessions': sessions,
    }
    return render(request, 'academy/manage_sessions.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def create_session(request):
    coach = request.user.coachprofile
    
    if request.method == 'POST':
        form = TrainingSessionForm(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.coach = coach
            session.save()
            messages.success(request, 'Session created successfully!')
            return redirect('manage_sessions')
    else:
        form = TrainingSessionForm()
    
    return render(request, 'academy/create_session.html', {'form': form})

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def edit_session(request, pk):
    session = get_object_or_404(TrainingSession, pk=pk)
    
    if request.user != session.coach.user:
        messages.error(request, 'You are not authorized to edit this session.')
        return redirect('manage_sessions')
    
    if request.method == 'POST':
        form = TrainingSessionForm(request.POST, instance=session)
        if form.is_valid():
            form.save()
            messages.success(request, 'Session updated successfully!')
            return redirect('manage_sessions')
    else:
        form = TrainingSessionForm(instance=session)
    
    return render(request, 'academy/edit_session.html', {'form': form, 'session': session})

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def take_attendance(request, pk):
    session = get_object_or_404(TrainingSession, pk=pk)
    
    if request.user != session.coach.user:
        messages.error(request, 'You are not authorized to take attendance for this session.')
        return redirect('manage_sessions')
    
    registrations = SessionRegistration.objects.filter(session=session, is_confirmed=True)
    
    if request.method == 'POST':
        for registration in registrations:
            status = request.POST.get(f'status_{registration.student.id}')
            remarks = request.POST.get(f'remarks_{registration.student.id}', '')
            
            if status:
                Attendance.objects.update_or_create(
                    student=registration.student,
                    session=session,
                    date=session.date,
                    defaults={
                        'status': status,
                        'remarks': remarks,
                    }
                )
        
        messages.success(request, 'Attendance recorded successfully!')
        return redirect('manage_sessions')
    
    # Get existing attendance records
    attendance_records = {}
    for registration in registrations:
        try:
            attendance = Attendance.objects.get(
                student=registration.student,
                session=session,
                date=session.date
            )
            attendance_records[registration.student.id] = attendance
        except Attendance.DoesNotExist:
            pass
    
    context = {
        'session': session,
        'registrations': registrations,
        'attendance_records': attendance_records,
    }
    return render(request, 'academy/take_attendance.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def student_list(request):
    coach = request.user.coachprofile
    
    # Get students who have registered for this coach's sessions
    student_ids = SessionRegistration.objects.filter(
        session__coach=coach
    ).values_list('student', flat=True).distinct()
    
    students = StudentProfile.objects.filter(id__in=student_ids, is_active=True)
    
    context = {
        'students': students,
    }
    return render(request, 'academy/student_list.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'coachprofile'))
def add_progress(request, pk):
    student = get_object_or_404(StudentProfile, pk=pk)
    coach = request.user.coachprofile
    
    if request.method == 'POST':
        form = StudentProgressForm(request.POST)
        if form.is_valid():
            progress = form.save(commit=False)
            progress.student = student
            progress.coach = coach
            progress.save()
            messages.success(request, 'Progress added successfully!')
            return redirect('student_list')
    else:
        form = StudentProgressForm()
    
    context = {
        'student': student,
        'form': form,
    }
    return render(request, 'academy/add_progress.html', context)

# Parent Dashboard Views
@login_required
@user_passes_test(lambda u: hasattr(u, 'parentprofile'))
def parent_dashboard(request):
    parent = request.user.parentprofile
    children = StudentProfile.objects.filter(parent=parent)
    
    children_data = []
    for child in children:
        recent_sessions = SessionRegistration.objects.filter(
            student=child
        ).order_by('-registration_date')[:3]
        
        children_data.append({
            'child': child,
            'recent_sessions': recent_sessions,
        })
    
    context = {
        'parent': parent,
        'children_data': children_data,
    }
    return render(request, 'academy/parent_dashboard.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'parentprofile'))
def parent_profile(request):
    parent = request.user.parentprofile
    return render(request, 'academy/parent_profile.html', {'parent': parent})

@login_required
@user_passes_test(lambda u: hasattr(u, 'parentprofile'))
def parent_children(request):
    parent = request.user.parentprofile
    children = StudentProfile.objects.filter(parent=parent)
    
    context = {
        'children': children,
    }
    return render(request, 'academy/parent_children.html', context)

# Admin Dashboard View
@login_required
@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    stats = {
        'total_students': StudentProfile.objects.filter(is_active=True).count(),
        'total_coaches': CoachProfile.objects.filter(is_active=True).count(),
        'total_parents': ParentProfile.objects.count(),
        'total_sessions': TrainingSession.objects.filter(is_active=True).count(),
        'pending_payments': Payment.objects.filter(payment_status='Pending').count(),
        'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
    }
    
    recent_registrations = SessionRegistration.objects.all().order_by('-registration_date')[:10]
    upcoming_sessions = TrainingSession.objects.filter(
        is_active=True,
        date__gte=datetime.date.today()
    ).order_by('date')[:5]
    
    context = {
        'stats': stats,
        'recent_registrations': recent_registrations,
        'upcoming_sessions': upcoming_sessions,
    }
    return render(request, 'academy/admin_dashboard.html', context)

# academy/views.py
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# Add this custom logout view
@login_required
def custom_logout(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out!')
    return redirect('home')