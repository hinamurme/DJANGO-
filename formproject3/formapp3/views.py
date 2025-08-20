from django.shortcuts import render
from .forms import FeedBack
# Create your views here.
def feedback(request):
    form=FeedBack()
    if request.method=='POST':
        form=FeedBack(request.POST)
        if form.is_valid():
            print("Basic Validation Completed and Printing Data")
            print("Name:",form.cleaned_data['name'])
            print("RollNo:",form.cleaned_data['rollno'])
            print('Email:',form.cleaned_data['email'])
            print('Password:',form.cleaned_data['password'])
            print('rPassword:',form.cleaned_data['rpassword'])
            print('FeedBack:',form.cleaned_data['feedback'])
    else:
        form = FeedBack()  # only create empty form if GET request
    return render(request,'testApp/formapp3.html',{'form':form})
