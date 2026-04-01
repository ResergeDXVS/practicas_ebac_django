from django.db import models

# Create your models here.
class ProductModel(models.Model):
    title = models.TextField()
    price = models.FloatField()
    description = models.TextField(default="")
    seller = models.CharField(default="")
    color = models.CharField(default="")
    product_dimensions = models.CharField(default="")

