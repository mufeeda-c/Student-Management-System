from django.urls import path
from .views import inactive_student,student_dashboard,add_Student,view_students,view_courses,view_student,edit_student,delete_student,active_student

urlpatterns = [
    path('/dashboard', student_dashboard, name="dashboard"),
    path('/addStudent',add_Student,name="addStudent"),
    path('/viewStudents',view_students,name="viewStudents"),
    path('/viewCourses',view_courses,name="viewCourses"),
    path('/viewStudent/<int:id>/',view_student,name="viewStudent"),
    path('/editStudent/<int:id>/',edit_student,name="editStudent"),
    path('/deleteStudent/<int:id>/',delete_student,name="deleteStudent"),
    path('/activeStudents/',active_student,name="activeStudents"),
    path('/inactiveStudents/',inactive_student,name="inactiveStudents")
]
