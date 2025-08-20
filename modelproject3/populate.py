import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'companyproject.settings')
import django
django.setup()

from jobapp.models import Hydjobs
from faker import Faker
from random import *

fake = Faker()

def phonenumbergen():
    d1 = randint(6, 9)  # First digit between 6–9
    num = str(d1)
    for i in range(9):  # Remaining 9 digits
        num += str(randint(0, 9))
    return int(num)

def populate(n):
    for i in range(n):
        ftittle = fake.tittle()
        fdate = fake.date()
        fcompany=fake.company()
        feligibility=fake.eligibility()
        femail = fake.email()
        fphonenumber = phonenumbergen()
        faddress = fake.address()

        # Corrected 'phoneno' instead of 'phneno'
        Hydjobs.objects.get_or_create(
            tittle=ftittle,
            date=fdate,
            email=femail,
            phoneno=fphonenumber,
            address=faddress,
            company=fcompany,
            eligibility=feligibility,


        )

n = int(input("Enter Number of Records: "))
populate(n)
print(f"{n} Records Inserted Successfully.....")