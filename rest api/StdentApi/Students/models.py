# from django.db import models
# class Student(models.Model):
#     name=models.CharField(max_length=100)
#     age=models.IntegerField(max_length=255)
#     course=models.CharField(max_length=100)

#     def__str__(self):
#        returnself.name

# # Create your models here.
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField()

    def _str_(self):
        return self.name
