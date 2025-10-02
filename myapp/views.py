from django.shortcuts import render,redirect
from .models import Car
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User

def home(request):
    cars = Car.objects.all()
    return render(request, 'myapp/index.html', context={'cars': cars})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'myapp/login.html')

def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')    
        last_name = request.POST.get('last_name')    
        email = request.POST.get('email')    
        username = request.POST.get('username')    
        password = request.POST.get('password')    
        reser_pass = request.POST.get('reset_password')

        if first_name and last_name and email and username and password and reser_pass:
            if password != reser_pass:
                print("Passwords don't match")
            else:
                user = User(first_name=first_name, last_name=last_name, email=email, username = username)
                user.set_password(password)
                user.save()
                return redirect('login')
            
        else:
            print('malumot yetarli emas')
        
    return render(request, 'myapp/register.html')


def logout_view(request):
    logout(request)
    return redirect('home')

