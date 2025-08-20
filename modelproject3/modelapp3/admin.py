from django.contrib import admin
from .models import Student
# Register your models here.
class Studentadmin(admin.ModelAdmin):
    list_display = ['rollno','name','dob','marks','phoneno','email','address']
admin.site.register(Student,Studentadmin)
