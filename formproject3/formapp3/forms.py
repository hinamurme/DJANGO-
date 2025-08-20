from django import forms
from django.core  import validators
class FeedBack(forms.Form):
    name=forms.CharField()
    rollno=forms.IntegerField()
    email=forms.EmailField()
    password = forms.CharField(label="Enter Password", widget=forms.PasswordInput)
    rpassword = forms.CharField(label="Enter Password(Again)", widget=forms.PasswordInput)
    feedback=forms.CharField(widget=forms.Textarea)
    def name_clean(self):
        print("Total Form Validation")
        total_cleaned=super().clean()
        print("Validation Name")
        inputName=total_cleaned.get('name')
        if inputName[0].lower()!='s':
            raise forms.ValidationError('Name Should to Start With S....')
        print('Validating RollNo')
    def rollno_clena(self):
        total_cleaned=super().clean()
        inputrollno=total_cleaned.get('rollno')
        if inputrollno<=0:
            raise forms.ValidationError('Roll No Should be >0')
    def email_clean(self):
        total_cleaned = super().clean()
        inputEmail=total_cleaned.get('email')
        if inputEmail[-10:]!='@gmail.com':
            raise forms.ValidationError('Email Extension should be Email')
    def pass_clean(self):
        total_cleaned = super().clean()
        pwd=total_cleaned.get('password')
        rpwd=total_cleaned.get('rpassword')
        if pwd !=rpwd:
            raise forms.ValidationError('Both Passwords Must Be Same')
