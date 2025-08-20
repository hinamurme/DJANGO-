from django.db import models
# Create your models here.
class Student(models.Model):
    sno=models.IntegerField()
    sname=models.CharField(max_length=20)
    marks=models.FloatField()
    sadd=models.CharField(max_length=30)