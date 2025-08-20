from django.db import models
# Create your models here.
class Student(models.Model):
    rollno=models.IntegerField()
    name=models.CharField(max_length=20)
    dob=models.DateField()
    marks=models.FloatField()
    phoneno=models.BigIntegerField()
    email=models.EmailField()
    address=models.TextField()
