from django.shortcuts import render , redirect  , get_object_or_404
from django.http import HttpRequest
from .models import Course , Student
from .forms import StudentForm , CourseForm

def all_students(request : HttpRequest):

    courses = Course.objects.all()
    students = Student.objects.all()
 
    context = {
        'courses' : courses,
        'students' : students
    }

    return render(request , 'main/index.html' , context)

def students_by_course(request : HttpRequest , course_id) : 

    courses = Course.objects.all()
    students = Student.objects.filter(course_id = course_id)
    
    context = {
        'courses' : courses,
        'students' : students
    }

    return render(request , 'main/index.html' , context)

def student_detail(request : HttpRequest , pk):

    courses = Course.objects.all()
    student = get_object_or_404( Student , pk = pk)

    context = {
        'courses' : courses,
        'student' : student
    }

    return render(request , 'main/detail.html' , context)

def add_student(request:HttpRequest):
    if request.user.is_staff:

        if request.method == "POST":
            form = StudentForm(data=request.POST , files=request.FILES)
            if form.is_valid():
                student = form.save()
                return redirect('student_detail' , pk=student.pk)
            
        else:
            form = StudentForm()

        context = {
            'form' : form 
            }

        return render(request , 'main/add_student.html' , context)
    
    return redirect('all_students')

def add_course(request : HttpRequest):
    if request.user.is_staff:
        if request.method == 'POST':
            form = CourseForm(data=request.POST , files=request.FILES)

            if form.is_valid():
                course = form.save()
                return redirect('all_students')
            
        else:
            form = CourseForm()

        context = {
            'form' : form
            }

        return render(request , 'main/add_student.html' , context)
    
    return redirect('all_students')

def update_student(request : HttpRequest , pk):
    if request.user.is_staff:
        student = Student.objects.get(pk=pk)
        if request.method =="POST":
            form = StudentForm(data=request.POST , files=request.FILES , instance=student)
            if form.is_valid:
                form.save()
                return redirect('student_detail' , pk=student.id)
            
        else: 
            form = StudentForm(instance=student)
        
        context = {
            'form': form,
            'student' : student
        }

        return render(request, 'main/add_student.html' , context)
    
    return redirect('all_students')

        

    

    


