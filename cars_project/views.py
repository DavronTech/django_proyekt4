from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Cars Home Page")


def info(request):
    return HttpResponse("Cars Info Page")

# Create your views here.
