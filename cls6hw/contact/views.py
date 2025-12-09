from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
from django.shortcuts import render

def contact_view(request):
    return render(request, 'contact.html')
