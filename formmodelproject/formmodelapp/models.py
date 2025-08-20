from django.db import models
# Create your models here.
class StudModel(models.Model):
    rollno=models.IntegerField()
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    marks=models.FloatField()
