from django.shortcuts import render
from form2app import forms
# Create your views here.
def Stud_input_Views(request):
    sent=False
    if request.method=='POST':
        form=forms.Student(request.POST)
        if form.is_valid():
            print("Form Validation Success And Printing Data")
            print('Name:',form.cleaned_data['name'])
            print('Marks:',form.cleaned_data['marks'])
            sent=True
    form=forms.Student()
    return render(request,'testApp/form2.html',{'form':form})