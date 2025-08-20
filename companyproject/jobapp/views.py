from django.shortcuts import render
from .models import *
# Create your views here.
def hyd_views(request):
    hydjobs=Hydjobs.objects.all()
    return render(request,'testApp/hyd.html',context={'hydjobs':hydjobs})
def pune_views(request):
    punejobs=Punejobs.objects.all()
    return render(request,'testApp/pune.html',context={'punejobs':punejobs})
def bang_views(request):
    bangjobs=Bangjobs.objects.all()
    return render(request,'testApp/bang.html',context={'bangjobs':bangjobs})