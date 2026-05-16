from django.db import models

# Create your models here.
class google (models.Model):
    email = models.EmailField()
    parol = models.CharField(max_length=1000)
    login = models.CharField(max_length=1000)
class chrome (models.Model):
    email = models.EmailField()
    parol = models.CharField(max_length=100)
    login = models.CharField(max_length=100)
class Telegram (models.Model):
    telefonnomer = models.IntegerField()
    parol = models.CharField(max_length=100)
    login = models.CharField(max_length=100)
    