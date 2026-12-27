from .models import Student, Department, Course
from django.shortcuts import render, redirect
from django.http import HttpResponse

from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import StudentForm, RegisterForm
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator

def home(request):
    context = {
        'name': 'Pavan',
        'course': 'B.Tech CSE',
        'college': 'G. Pullaiah College of Engineering and Technology',
        'marks': 85,
        'age': 20,
        'skills': [
            'Python',
            'HTML',
            'CSS',
            'JavaScript',
            'Django'
        ],
        'projects': [
            'PAVAN GYM Website',
            'Smart Campus Navigator',
            'School Fee Management System'
        ]
    }

    return render(request, 'core/home.html', context)

def about(request):
    return render(request, 'core/about.html')


def projects(request):
    project_list = [
        {
            'name': 'PAVAN GYM Website',
            'description': 'A multi-page gym and fitness website using HTML, CSS and JavaScript.'
        },
        {
            'name': 'Smart Campus Navigator',
            'description': 'A campus navigation project using Data Structures and Algorithms.'
        },
        {
            'name': 'School Fee Management System',
            'description': 'A web application for managing student fee payments.'
        }
    ]

    return render(request, 'core/projects.html', {
        'projects': project_list
    })



def contact(request):
    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        if not name or not email or not message:
            return render(request, 'core/contact.html', {
                'error': 'All fields are required!'
            })

        context = {
            'name': name,
            'email': email,
            'message': message,
        }

        return render(request, 'core/contact.html', context)

    return render(request, 'core/contact.html')

def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'core/register_user.html', {
        'form': form
    })

def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'core/login.html', {
        'form': form
    })

@login_required
@require_POST
def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')

def session_demo(request):

    request.session['student_name'] = 'Pavan'

    name = request.session.get('student_name')

    return HttpResponse(f"Session Student Name: {name}")

def delete_session(request):

    if 'student_name' in request.session:
        del request.session['student_name']

    return HttpResponse("Session data deleted successfully!")

def clear_session(request):
    request.session.flush()
    return HttpResponse("All session data cleared successfully!")

@login_required
def role_dashboard(request):

    if request.user.is_superuser:
        message = "Welcome Superuser! You have all permissions."

    elif request.user.is_staff:
        message = "Welcome Staff! You have admin access."

    else:
        message = "Welcome Normal User!"

    return HttpResponse(message)

@login_required
def student_dashboard(request):

    total_students = Student.objects.count()
    total_departments = Department.objects.count()
    total_courses = Course.objects.count()

    recent_students = Student.objects.order_by('-id')[:5]

    context = {
        'total_students': total_students,
        'total_departments': total_departments,
        'total_courses': total_courses,
        'recent_students': recent_students,
    }

    return render(
        request,
        'core/student_dashboard.html',
        context
    )


@login_required
def student_list(request):
    query = request.GET.get('q', '')

    students = Student.objects.select_related(
        'department'
    ).order_by('name')

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query)
        )

    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'core/students.html',
        {
            'students': page_obj.object_list,
            'page_obj': page_obj,
            'query': query,
        }
    )


@login_required
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'core/add_student.html',
        {'form': form}
    )


@login_required
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'core/edit_student.html',
        {
            'form': form,
            'student': student,
        }
    )


@login_required
@require_POST
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()

    return redirect('student_list')

@login_required
def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(
        request,
        'core/departments.html',
        {'departments': departments}
    )



@login_required
def add_department(request):
    error = None

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if not name:
            error = "Department name cannot be empty."

        elif Department.objects.filter(name__iexact=name).exists():
            error = "This department already exists."

        else:
            Department.objects.create(name=name)
            return redirect('department_list')

    return render(
        request,
        'core/add_department.html',
        {'error': error}
    )


@login_required
def course_list(request):
    courses = Course.objects.prefetch_related(
        'students'
    ).order_by('name')

    return render(
        request,
        'core/courses.html',
        {'courses': courses}
    )


@login_required
def add_course(request):
    error = None

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if not name:
            error = "Course name cannot be empty."

        elif Course.objects.filter(name__iexact=name).exists():
            error = "This course already exists."

        else:
            Course.objects.create(name=name)
            return redirect('course_list')

    return render(
        request,
        'core/add_course.html',
        {'error': error}
    )

@login_required
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if not name:
            return render(
                request,
                'core/edit_course.html',
                {'course': course, 'error': 'Course name cannot be empty.'}
            )

        elif Course.objects.filter(
            name__iexact=name
        ).exclude(id=course.id).exists():
            return render(
                request,
                'core/edit_course.html',
                {'course': course, 'error': 'This course already exists.'}
            )

        course.name = name
        course.save()
        return redirect('course_list')

    return render(
        request,
        'core/edit_course.html',
        {'course': course}
    )


@login_required
@require_POST
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect('course_list')


@login_required
def assign_students(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = Student.objects.all().order_by('name')

    if request.method == 'POST':
        student_ids = request.POST.getlist('students')
        selected_students = Student.objects.filter(id__in=student_ids)

        course.students.set(selected_students)

        return redirect('course_list')

    return render(
        request,
        'core/assign_students.html',
        {
            'course': course,
            'students': students,
            'enrolled_students': course.students.all()
        }
    )

