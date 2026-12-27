from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('register-user/', views.register, name='register_user'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('session-demo/', views.session_demo, name='session_demo'),
    path('delete-session/', views.delete_session, name='delete_session'),
    path('clear-session/', views.clear_session, name='clear_session'),
    path('role-dashboard/', views.role_dashboard, name='role_dashboard'),
    path(
        'student-dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),
    path(
        'students/',
        views.student_list,
        name='student_list'
    ),
    path(
        'students/add/',
        views.add_student,
        name='add_student'
    ),
    path(
        'students/edit/<int:student_id>/',
        views.edit_student,
        name='edit_student'
    ),
    path(
        'students/delete/<int:student_id>/',
        views.delete_student,
        name='delete_student'
    ),
    path(
        'departments/',
        views.department_list,
        name='department_list'
    ),
    path(
        'departments/add/',
        views.add_department,
        name='add_department'
    ),
    path(
        'courses/',
        views.course_list,
        name='course_list'
    ),
    path(
        'courses/add/',
        views.add_course,
        name='add_course'
    ),
    path(
        'courses/edit/<int:course_id>/',
        views.edit_course,
        name='edit_course'
    ),
    path(
        'courses/delete/<int:course_id>/',
        views.delete_course,
        name='delete_course'
    ),
    path(
        'courses/assign/<int:course_id>/',
        views.assign_students,
        name='assign_students'
    ),
]