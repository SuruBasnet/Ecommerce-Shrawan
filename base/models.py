from django.db import models

# Create your models here.
class ProductType(models.Model):
    name = models.CharField(max_length=200)

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    stock = models.IntegerField()
    type = models.ForeignKey(ProductType,on_delete=models.SET_NULL,null=True)

class Rating(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    rating = models.IntegerField()