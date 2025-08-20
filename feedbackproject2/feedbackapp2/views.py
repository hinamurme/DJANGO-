from django.shortcuts import render
from feedbackapp2.forms import FeedBack, SignupForms
# Create your views here.
from django.shortcuts import render
from .forms import FeedBack

def feedback_view(request):
    form = FeedBack()
    if request.method == "POST":
        form = FeedBack(request.POST)
        if form.is_valid():
            # ✅ correct spelling
            name = form.cleaned_data['name']
            rollno = form.cleaned_data['rollno']
            email = form.cleaned_data['email']
            feedback = form.cleaned_data['feedback']
            print(name, rollno, email, feedback)
    return render(request, "testApp/feedback2.html", {"form": form})
def signup_form_view(request):
    form=SignupForms()
    if request.method=="POST":
        form=SignupForms(request.POST)
        if form.is_valid():
            print("Basic Validation Completed And  Printing Data ")
            print("Name:",form.cleaned_data['name'])
            print('Password:',form.cleaned_data['password'])
            print('Email:',form.cleaned_data['email'])
    return render(request,'testApp/signup.html',{'form':form})

