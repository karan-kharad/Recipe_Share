from django.db import models

# Create your models here.
class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    phone = models.CharField(max_length=15)

class Car(models.Model):
    car_name = models.CharField(max_length=100)
    Speed = models.IntegerField(default=50)

    def __str__(self):
        return self.car_name