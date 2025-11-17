from faker import Faker
fake = Faker()
import random
from .models import *

def seed_db(n=10)->None:
    try:

        for _ in range(0 , n):

            department_obj = Department.objects.all()
            random_index = random.randint(0, len(department_obj) -1)
            department = department_obj[random_index]
            student_id = fake.unique.random_int(min=1000, max=9999)
            student_name = fake.name()
            student_email = fake.email()
            student_age = random.randint(18, 25)
            student_address = fake.address()    

            student_id_obj = StudentID.objects.create(student_id=student_id)

            student = Student.objects.create(
                Department=department,
                student_id=student_id_obj,
                student_name=student_name,
                student_email=student_email,
                student_age=student_age,
                student_address=student_address
            )
    except Exception as e:
        print(f"An error occurred: {e}")