from django.urls import path
from .views import user_register,user_login,user_logout

urlpatterns = [
    path('', user_register, name="register"),
    path('login/',user_login,name="login"),
    path('logout/',user_logout,name="logout"),
]
