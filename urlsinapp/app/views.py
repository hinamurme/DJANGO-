from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hyd(r):
    s="<h2>hyd good morning</h2>"
    return HttpResponse(s)
def ten(r):
    s="<h2>ten good morning</h2>"
    return HttpResponse(s)
def karna(r):
    s="<h2>karna good morning</h2>"
    return HttpResponse(s)
def Bang(r):
    s="<h2>bang good morning</h2>"
    return HttpResponse(s)
def Maha(r):
    s="<h2>Maha good morning</h2>"
    return HttpResponse(s)