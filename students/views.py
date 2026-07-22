from django.shortcuts import get_object_or_404, render,redirect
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
    return render(request,"dashboard.html",{"students":students,"totalcourse":totalcourse ,"length":totalstudents,"activestudents":activestudents,"inactivestudent":totalstudents-activestudents})


@login_required
def view_students(request):
    students=Students.objects.all().order_by("id")
    return render(request,"viewStudents.html",{'students':students})

@login_required
def view_courses(request):
    courses=Students.objects.values_list("course", flat=True).distinct()
    print("viewcourses :",courses)
    return render(request,"viewCourses.html",{'courses':courses})

@login_required
def view_student(request,id):
    student=Students.objects.get(id=id)
    return render(request,"student.html",{'student':student})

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
            print(form.errors)      
            print(form.errors.as_json())
    else:
        form=StudentForm()
    return render(request,"addStudent.html",{'form':form})



@login_required
def edit_student(request,id):
    student=Students.objects.get(id=id)
    print("student",student.name,student.age,student.email,student.phone)

    if request.method=='POST':
        form=StudentForm(request.POST,request.FILES,instance=student)
        print("form =",request.POST["name"])
        if form.is_valid():
            # student.name=request.POST["name"]
            # student.age=request.POST["age"]
            # student.email=request.POST["email"]
            form.save()
            return redirect("dashboard")
        else:
            print("invalid")
            print(form.errors)     
            print(form.errors.as_json())
            redirect('editStudent')
    else:
        form=StudentForm(instance=student)
    return render(request,"editStudent.html",{'student':student,"form":form})

@login_required
def delete_student(request,id):
    student=get_object_or_404(Students,id=id)
    student.delete()
    return redirect("dashboard")

@login_required
def active_student(request):
    students=Students.objects.filter(is_active=True)
    return render(request,"activeStudents.html",{"students":students})
@login_required
def inactive_student(request):
    students=Students.objects.filter(is_active=False)
    return render(request,"inactiveStudents.html",{"students":students})