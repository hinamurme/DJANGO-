from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hyd_jobs(request):
    s='<h2>Hyd Jobs Information</h2>'
    return HttpResponse(s)
def pune_jobs(request):
    s='<h2>Pune Jobs Information</h2>'
    return HttpResponse(s)
def Banglore_jobs(request):
    s='<h2>Bangalore Jobs Information</h2>'
    return HttpResponse(s)
