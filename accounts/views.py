from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from accounts.models import CustomUser

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = CustomUser.objects.create_user(username=username, password=password, role='client')
        login(request, user)
        return redirect('/')
    return render(request, 'register.html')