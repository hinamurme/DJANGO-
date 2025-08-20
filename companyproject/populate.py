import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'companyproject.settings')

import django
django.setup()

from jobapp.models import Hydjobs,Punejobs,Bangjobs
from faker import Faker
from random import randint, choice
from datetime import datetime, timedelta

fake = Faker()

def phonenumbergen():
    """Generate a valid 10-digit phone number starting with 6–9."""
    d1 = randint(6, 9)
    num = str(d1)
    for _ in range(9):
        num += str(randint(0, 9))
    return int(num)

def random_date():
    """Generate a random date within the last 2 years."""
    start_date = datetime.now() - timedelta(days=730)
    end_date = datetime.now()
    return fake.date_between(start_date=start_date, end_date=end_date)

def populate(n):
    eligibility_choices = ["B.Tech", "MCA", "MBA", "B.Sc", "Any Graduate"]

    for _ in range(n):
        ftitle = fake.job()
        fdate = random_date()
        fcompany = fake.company()
        feligibility = choice(eligibility_choices)
        femail = fake.email()
        fphonenumber = phonenumbergen()

        Bangjobs.objects.get_or_create(
            tittle=ftitle,
            date=fdate,
            eligibility=feligibility,
            company=fcompany,
            email=femail,
            phoneno=fphonenumber
        )

if __name__ == "__main__":
    n = int(input("Enter Number of Records: "))
    populate(n)
    print(f"{n} Records Inserted Successfully.....")
