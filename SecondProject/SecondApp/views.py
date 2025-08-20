from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def time(request):
    time=datetime.datetime.now()
    s='<h2>Now Date And Time:'+str(time)+'</h2>'
    return HttpResponse(s)

