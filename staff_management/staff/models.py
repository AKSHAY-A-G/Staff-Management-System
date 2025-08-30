from django.db import models

# Create your models here.
from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)
    role = models.CharField(max_length=50)
    join_date = models.DateField()
    age = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.name
