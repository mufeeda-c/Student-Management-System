from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import StudentForm
from .models import Students

# Create your views here.

@login_required
def student_dashboard(request):
    students=Students.objects.all().order_by("-id")
    active=students.filter(is_active=True)
    # print(active)
    courses = Students.objects.values_list("course", flat=True).distinct()
    print(courses)
    totalcourse=len(courses)
    totalstudents=len(students)
    activestudents=len(active)
    return render(request,"dashboard.html",{"students":students,"totalcourse":totalcourse ,"length":totalstudents,"activestudents":activestudents})


@login_required
def add_Student(request):
    if request.method=="POST":
        print(request)
        form=StudentForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
        else:
            print("invalid")
            print(form.errors)      # <-- Add this
            print(form.errors.as_json())
    else:
        form=StudentForm()
    return render(request,"addStudent.html",{'form':form})