# academy/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home and Public Pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('sessions/', views.session_list, name='session_list'),
    path('session/<int:pk>/', views.session_detail, name='session_detail'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='academy/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/student/', views.register_student, name='register_student'),
    path('register/parent/', views.register_parent, name='register_parent'),
    path('register/coach/', views.register_coach, name='register_coach'),
    
    # Student Dashboard
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
    path('profile/student/', views.student_profile, name='student_profile'),
    path('profile/student/edit/', views.edit_student_profile, name='edit_student_profile'),
    path('sessions/my/', views.my_sessions, name='my_sessions'),
    path('session/register/<int:session_id>/', views.register_for_session, name='register_for_session'),
    path('progress/', views.student_progress, name='student_progress'),
    path('achievements/', views.student_achievements, name='student_achievements'),
    path('attendance/', views.student_attendance, name='student_attendance'),
    path('payments/', views.student_payments, name='student_payments'),
    
    # Coach Dashboard
    path('dashboard/coach/', views.coach_dashboard, name='coach_dashboard'),
    path('profile/coach/', views.coach_profile, name='coach_profile'),
    path('profile/coach/edit/', views.edit_coach_profile, name='edit_coach_profile'),
    path('sessions/manage/', views.manage_sessions, name='manage_sessions'),
    path('session/create/', views.create_session, name='create_session'),
    path('session/<int:pk>/edit/', views.edit_session, name='edit_session'),
    path('session/<int:pk>/attendance/', views.take_attendance, name='take_attendance'),
    path('students/list/', views.student_list, name='student_list'),
    path('student/<int:pk>/progress/add/', views.add_progress, name='add_progress'),
    
    # Parent Dashboard
    path('dashboard/parent/', views.parent_dashboard, name='parent_dashboard'),
    path('profile/parent/', views.parent_profile, name='parent_profile'),
    path('children/', views.parent_children, name='parent_children'),
    
    # Admin/Staff
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    # academy/urls.py
# Change the logout URL pattern to use your custom view
    path('logout/', views.custom_logout, name='logout'),
]