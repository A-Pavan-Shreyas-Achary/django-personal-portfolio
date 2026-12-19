from django.shortcuts import render

def home(request):
    context = {
        'name': 'Pavan',
        'course': 'B.Tech CSE',
        'college': 'G. Pullaiah College of Engineering and Technology',
        'marks': 85,
        'skills': ['Python', 'HTML', 'CSS', 'JavaScript', 'Django' , 'DSA'],
        'age': 20,
        'projects': [
            'PAVAN GYM Website',
            'Smart Campus Navigator',
            'School Fee Management System'
    ],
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
