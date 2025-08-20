from django import forms
class Student(forms.Form):
    sno=forms.IntegerField()
    sname=forms.CharField()
