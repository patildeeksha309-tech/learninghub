from django.shortcuts import render

# Home view - shows SakshamEdu welcome page
def home(request):
    return render(request, 'home.html')

# Placeholder for future views
def dashboard(request):
    return render(request, 'dashboard.html')

def login_view(request):
    return render(request, 'login.html')

