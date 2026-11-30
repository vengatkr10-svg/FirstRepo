from django.db import models
class Employee(models.Model):
    name=models.CharField(max_length=255)
    age=models.IntegerField()
    salary=models.IntegerField()
    department=models.CharField(255)

    def __str__(self):
        return self.name
# Create your models here.
