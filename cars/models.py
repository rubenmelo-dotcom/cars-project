from django.db import models
from datetime import datetime


class Brand(models.Model):
    def __str__(self):
        return self.name

    name = models.CharField(max_length=200)


class Car(models.Model):
    def __str__(self):
        return self.model
    
    model = models.CharField(max_length=200)
    brand = models.ForeignKey(
        Brand, on_delete=models.PROTECT, related_name='car_brand'
    )
    factory_year = models.IntegerField(blank=True, null=True)
    model_year = models.IntegerField(blank=True, null=True)
    plate = models.CharField(max_length=10, blank=True, null=True)
    value = models.FloatField(blank=True, null=True)
    photo = models.ImageField(upload_to='cars/%Y/%m', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    

class CarInventory(models.Model):
    cars_count = models.IntegerField()
    cars_value = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = '-created_at',

    def __str__(self):
        return f'Qtd: {self.cars_count} - Valor: $ {self.cars_value}'
    