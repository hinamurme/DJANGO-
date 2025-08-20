from django.shortcuts import render
import datetime
# Create your views here.
def welcome(request):
    date=datetime.datetime.now()
    name='Hina'
    rollno=32
    marks=56.00
    dict = {'insert_datetime': date,'Name':name,'rollno':rollno,'marks':marks}
    return render(request,"app1/index.html",context=dict)