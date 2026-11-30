from django.db import models
class employee(models.Model):
    name=models.CharField(max_length=100)
    salary=models.IntegerField(max_length=255)
    department=models.CharField(max_length=100)

    def __str__(self):
        return self.name

# Create your models here.
