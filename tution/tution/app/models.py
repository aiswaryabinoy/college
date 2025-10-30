from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    user_type=models.IntegerField(default=1)
    status=models.IntegerField(default=0)

class Teacher(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Age=models.IntegerField()
    Phone_number=models.CharField(max_length=255)

class Student(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Age=models.IntegerField()
    Phone_number=models.CharField(max_length=255)

    
