from django.db import models

class Students(models.Model):
    Name = models.CharField(max_length=255)
    Department = models.CharField(max_length=255)
    Phone = models.IntegerField(max_length=255)
    Email = models.EmailField(max_length=255)
    Age = models.IntegerField(default=21)
# Create your models here.
