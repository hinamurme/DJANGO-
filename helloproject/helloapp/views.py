from django.shortcuts import render
# Create your views here.
def hello(request):
    a="Hello"
    return render(request,'testApp/hello.html',{'a':a})