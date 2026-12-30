

from django.shortcuts import render
from .models import Student

def home(request):
    if request.method == 'POST':
        name = request.POST.get('student_name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        Student.objects.create(
            student_name=name,
            email=email,
            course=course
        )

        students = Student.objects.all()

        return render(request, 'home.html', {
            'name': name,
            'email': email,
            'course': course,
            'students': students
        })

    students = Student.objects.all()

    return render(request, 'home.html', {
        'students': students
    })

from django.shortcuts import render, get_object_or_404, redirect

def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.student_name = request.POST.get('student_name')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.save()

        return redirect('home')

    return render(request, 'edit.html', {
        'student': student
    })
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(request, 'delete_confirm.html', {
        'student': student
    })



