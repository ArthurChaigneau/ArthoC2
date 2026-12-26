from django.db import models

# Create your models here.
class Rat(models.Model):
    iuc = models.TextField()
    user = models.TextField()
    first_up = models.DateTimeField()
    last_up = models.DateTimeField()

class Rapport(models.Model):
    module = models.TextField()
    retour = models.TextField()
    date =models.DateTimeField(auto_now_add=True)
    rat = models.ForeignKey(Rat, on_delete=models.CASCADE,
        related_name="rapports")

class Module(models.Model):
    nom = models.TextField()
    description = models.TextField(blank=True)

class Github(models.Model):
    repo = models.TextField()
    token = models.TextField()
