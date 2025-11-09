from django.db import models

# Create your models here.
class Student(models.Model):
    email = models.EmailField()
    name = models.CharField(max_length=10)
    age = models.IntegerField()
    course =models.CharField(max_length=20)

    def __str__(self):
        return self.name 