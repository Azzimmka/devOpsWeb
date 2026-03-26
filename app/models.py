from django.db import models

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=256)

class MyUser(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)



