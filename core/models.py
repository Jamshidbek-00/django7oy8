from django.db import models

# Create your models here.
class Employee(models.Model):
    full_name = models.CharField(max_length=60)
    position = models.CharField(max_length=50)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    

    def __str__(self):
        return f"{self.full_name} - {self.position}"
    

class Student(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=50)
    score = models.IntegerField()

    def __str__(self):
        return self.name
    