from django.contrib import admin
from .models import StudModel
# Register your models here.
class AdminStud(admin.ModelAdmin):
    list_display = ['rollno','name','age','marks']
admin.site.register(StudModel,AdminStud)