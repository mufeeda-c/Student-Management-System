from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, get_user_model, login, logout

# Create your views here.
User=get_user_model()

def user_register(request):
    if request.method=='POST':
        username=request.POST["username"]
        password=request.POST["password"]
        email=request.POST["email"]
        
        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "Email already registered."
            })
        user=User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        return redirect("dashboard")    
    return render(request,"register.html")

def user_login(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request,user)
            return redirect("dashboard")
        else:
            return render(request,"login.html",{"error":"Invalid username or password"})
    return render(request,"login.html")

def user_logout(request):
    logout(request)
    return redirect("login")