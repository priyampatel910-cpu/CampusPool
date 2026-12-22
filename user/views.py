from django.shortcuts import render, redirect
from .forms import *
from django.contrib.auth import authenticate, login

CURRENT_YEAR = 2026

def home(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html')
    return render(request, 'home.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('user:home')

    if request.method == 'POST':
        form = LoginForm(request, request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('user:home')
            else:
                return render(request, 'login.html', {
                    'form': form,
                    'error_msg': 'Invalid credentials!',
                })
    else:
        form = LoginForm()
    return render(request, 'login.html', {
        'form': form,
    })

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('user:home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.year = CURRENT_YEAR - int(user.email[1:5]) + 1
            user.username = user.email
            user.save()
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            return redirect('user:home')

        else:
            return render(request, 'signup.html', {
                'form': form,
            })
    else:
        form = CustomUserCreationForm()

    return render(request, 'signup.html', {
        'form': form,
    })
