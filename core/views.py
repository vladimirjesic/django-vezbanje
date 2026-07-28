from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'index.html')

def about(request):
    return HttpResponse("This is my about page!")

def product(request, name):
    return HttpResponse(f"This is {name}")

def user(request, userId):
    return HttpResponse(f"User with id {userId}")
