from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Feedback

def home(request):
    return render(request, 'home.html')

def signup_view(request):
    if request.method == 'POST':
        username =request.POST['username']
        password =request.POST['password']
        email =request.POST['email']
        User.objects.create_user(username=username, password=password, email=email)
        return redirect('signin')
    return render(request, 'signup.html')

def signin_view(request):
    if request.method == 'POST':
        username =request.POST['username']
        password =request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('feedback')
        else:
            return render(request, 'signin.html', {'error': 'Invalid credentials'})
    return render(request, 'signin.html')

def feedback_view(request):
    if request.method == 'POST':
        rating = request.POST['rating']
        comment = request.POST['comment']
        Feedback.objects.create(user=request.user, rating=rating, comment=comment)
        return redirect('home')
    return render(request, 'feedback.html')

def logout_view(request):
    logout(request)
    return redirect('signin')
