from django.db import models
class anyname(models.Model):
               name = models.CharField(max_length=100)
               age = models.IntegerField()