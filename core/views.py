from django.shortcuts import render

from core.models import Student

# Create your views here.

def home(request):
    return render(request, 'index.html')


def add_student(request):

    if request.method == "POST":
        Student.objects.create(
            student_id=int(request.POST.get('student_id')),
            full_name=request.POST.get('full_name'),
            department=request.POST.get('department'),
            dob=request.POST.get('dob'),
            gender=request.POST.get('gender'),
            address=request.POST.get('address')
        )

    return render(request, 'add_student.html')


def all_student(request):

    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, 'all_student.html', context)