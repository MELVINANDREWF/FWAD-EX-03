from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    register_number = models.IntegerField(unique=True)
    department = models.CharField(max_length=50)
    course = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
