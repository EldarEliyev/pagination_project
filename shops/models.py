from django.db import models


class Furniture(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    material = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10,  decimal_places=2)

    def __str__(self):
        return self.name 
    

    