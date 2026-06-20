from django.db import models

class Person(models.Model):
    full_name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    info = models.TextField()