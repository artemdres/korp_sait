from django.db import models
from django.contrib.auth.models import AbstractUser


class Polzevotel(AbstractUser):
    pass 






class Rabotniki(models.Model):
    ima=models.CharField(max_length=15)
    vozrast=models.IntegerField()
    dolznost=models.CharField(max_length=50)
    zarplata=models.DecimalField(max_digits=10, decimal_places=2)
    pol=models.OneToOneField(Polzevotel, on_delete=models.CASCADE, related_name="rabotnik")
    
    
    
class Event(models.Model):
    nazvanie=models.CharField(max_length=50)
    data=models.DateField()
    opesanie=models.TextField()
    stimost=models.DecimalField(max_digits=9, decimal_places=2)
    
    
    



class Comanda(models.Model):
    nazvanie=models.CharField(max_length=50)
    event=models.ForeignKey(Event, on_delete=models.CASCADE, related_name="komandi")
    
    
