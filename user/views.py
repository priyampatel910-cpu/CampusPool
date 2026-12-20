from django.shortcuts import render

def home(request):
    if user.is_authenticated:
        return render(request, 'userhome.html')

    return render(request, 'home.html')
    