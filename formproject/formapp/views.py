from django.shortcuts import render
from . import forms
# Create your views here.
def Stud_views(request):
    form=forms.Student()
    if request.method=='POST':
        form=forms.Student(request.POST)
        if form.is_valid():
            print("Form validation Success And Printing data")
            print('RollNo:',form.cleaned_data['sno'])
            print('Name:',form.cleaned_data['sname'])
    return render(request,'testApp/form.html',{'form':form})