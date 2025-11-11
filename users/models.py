from django.db import models

# Create your models here.

class Users(models.Model):
    name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    address = models.CharField(max_length=60)
    role = models.CharField(max_length=10) #admin,student
    password =models.CharField(max_length=25,default='Secret@123')
