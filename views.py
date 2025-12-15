from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.
def index(request):
    context = {
        'variable':"this is sent"
    }
    return render(request,'index.html',context)
    #return  HttpResponse("This is homepage")

def about(request):
   return render(request, 'about.html')

def services(request):
   return render(request, 'services.html')

def contact(request):
    return redirect('register')

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, "Registered Successfully ✅")
        return redirect('login')

    return render(request, 'register.html')


# LOGIN PAGE
'''def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid login credentials")

    return render(request, 'login.html')
'''

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('courses')
        else:
            messages.error(request, "Invalid login credentials")
            return redirect('login')  # ✅ IMPORTANT LINE

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('home')

def courses(request):
    return render(request, 'courses.html')