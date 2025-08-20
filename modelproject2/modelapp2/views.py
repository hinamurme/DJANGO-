from django.shortcuts import render
from .models import Student
# Create your views here.
def stud_views(request):
    stud_list=Student.objects.all()
    my_dict={'stud_list':stud_list}
    return render(request,'testApp/student.html',context=my_dict)
