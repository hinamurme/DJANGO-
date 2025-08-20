from django.shortcuts import render
from .models import Student
# Create your views here.
def Student_View(request):
    Student_list=Student.object.all()
    my_dict={'student_list':Student_list}
    return render(request, 'testApp/std.html',my_dict)
