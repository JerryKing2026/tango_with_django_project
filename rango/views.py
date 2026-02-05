from django.shortcuts import render
from django.http import HttpResponse

def index(request): #create one view– called index.
    return HttpResponse("Rango says hey there partner!")
    """
    Each view takes in at least one argument– a HttpRequest object, which also
    lives in the django.http module. Convention dictates that this is named request,
    but you can rename this to whatever you want if you so desire.
    """
