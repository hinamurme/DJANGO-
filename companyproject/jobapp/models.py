from django.db import models
# Create your models here.
class Hydjobs(models.Model):
    tittle=models.CharField(max_length=40)
    date=models.DateField()
    eligibility=models.CharField(max_length=30)
    company=models.CharField(max_length=70)
    email=models.EmailField()
    phoneno=models.BigIntegerField()
class Punejobs(models.Model):
        tittle = models.CharField(max_length=40)
        date = models.DateField()
        eligibility = models.CharField(max_length=30)
        company = models.CharField(max_length=30)
        email = models.EmailField()
        phoneno = models.BigIntegerField()


class Bangjobs(models.Model):
    tittle = models.CharField(max_length=40)
    date = models.DateField()
    eligibility = models.CharField(max_length=30)
    company = models.CharField(max_length=30)
    email = models.EmailField()
    phoneno = models.BigIntegerField()
