from django.db import models



class employee(models.Model):
    eno=models.IntegerField()
    ename=models.CharField(max_length=90)
    eaddr=models.CharField(max_length=90)
    esal=models.FloatField()
