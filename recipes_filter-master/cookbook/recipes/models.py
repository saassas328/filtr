from django.db import models
from django.db.models import CASCADE


class Category(models.Model):
    name = models.CharField(max_length=50)

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    time = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=CASCADE)
    calories = models.IntegerField()