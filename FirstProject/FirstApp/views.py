from django.shortcuts import render
from  django.http import  HttpResponse
# Create your views here.
def display(request):
    s="<h2>Hello I am From Django <h2>"
    return HttpResponse(s)
