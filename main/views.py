from django.shortcuts import render

from django.http import HttpResponse

def hello(requests):
    return HttpResponse("Hello world")
