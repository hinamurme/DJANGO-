from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def time(request):
    date=datetime.datetime.now()
    h=int(date.strftime('%H'))
    msg="<h2>Hello Guys"
    if h<12:
        msg=msg+"GOOD MORNING"
        if (h>12 and h<16):
            msg=msg+"GOOD AFTERNOON"
            if h>16 and h<21:
                msg=msg+"GOOD EVENING"
            else:
                msg=msg+'GOOD NIGHT'
                msg=msg+"</h2><hr>"
                msg=msg+'<h1>Now Server time is :'+str(date)+'</h1>'
    return HttpResponse(msg)
