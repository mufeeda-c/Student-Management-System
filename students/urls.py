from django.urls import path
from .views import student_dashboard,add_Student

urlpatterns = [
    path('/dashboard', student_dashboard, name="dashboard"),
    path('/addStudent',add_Student,name="addStudent")
]
