from django.db import models
class student(models.Model):
    name=models.CharField(max_length=255)
    age=models.IntegerField()
    email=models.EmailField()
    course=models.CharField(max_length=255)
    def __str__(self):
        return self.name
# Create your models here.
