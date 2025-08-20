from django.shortcuts import render
from . import forms
from .models import  StudModel
# Create your views here.
def home(request):
    return render(request,'testApp/home.html')
def StudViews(request):
    form=forms.StudForm()
    if request.method=="POST":
        form=forms.StudForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
    return render(request,'testApp/modelform.html',{'form':form})
def modelviews(request):
    std=StudModel.objects.all()
    return render(request,'testApp/model.html',{'std':std})