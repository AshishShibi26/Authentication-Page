from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

# Create your views here.
def register(request):
    if request.method == 'POST':
        a = request.POST.get('username')
        b = request.POST.get('password')
        if User.objects.filter(username = a).exists():
            return render(request, 'auth.html', {'error': 'Username already exists'})
        User.objects.create_user(username = a, password = b)
        return redirect('Login Page')
    return render(request, 'auth.html')

def login_view(request):
    error = ""
    if request.method == 'POST':
        a = request.POST.get('username')
        b = request.POST.get('password')
        user = authenticate(
            username=a,
            password=b
        )
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Invalid Credentials'
    return render(request, 'login.html', {
        'error': error
    })

def dashboard(request):
    return render(request, 'dashboard.html')

