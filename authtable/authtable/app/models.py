from django.db import models

# Create your models here.
from django.contrib.auth.models import User


# Create your models here.

class Registration(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    age=models.IntegerField(null=True)
    phone=models.CharField(max_length=10)