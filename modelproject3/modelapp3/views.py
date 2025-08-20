from django.shortcuts import render
from .models import  Student
# Create your views here.
def Stud_Views(request):
    students=Student.objects.all()
    return render(request,'testApp/stud.html',{'students':students})

