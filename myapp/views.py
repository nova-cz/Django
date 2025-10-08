from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("<h1>Bonito dia</h1>")

def hello(request, username): 
    print(username)
    return HttpResponse("<h2>Hello %s<h2>" % username)

def about(request):
    return HttpResponse("<h1>About</h1>")