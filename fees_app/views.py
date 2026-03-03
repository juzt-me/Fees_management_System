from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Fees

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home(request):
    return render(request, 'home.html')

@login_required
def fees_payment(request):
    if request.method == 'POST':
        student_name = request.POST['student_name']
        try:
            amount = float(request.POST['amount'])
            Fees.objects.create(student_name=student_name, amount=amount)
        except ValueError:
            return render(request, 'fees_payment.html', {'error': 'Amount must be a number'})
        return redirect('home')
    return render(request, 'fees_payment.html')
