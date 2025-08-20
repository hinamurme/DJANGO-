from django.shortcuts import render
import datetime
# Create your views here.
def temp_view(request):
    date=datetime.datetime.now()
    name="Hina"
    rollno=203
    marks=100
    my_dict={'date':date,'name':name,'rollno':rollno,'marks':marks}
    return render(request ,'testapp/index.html',my_dict)