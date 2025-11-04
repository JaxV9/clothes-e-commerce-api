from django.db import models

# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Clothe(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    tags = models.ManyToManyField(Tag, related_name="clothes")

    def __str__(self):
        return self.name
    
class ClotheImage(models.Model):
    clothe = models.ForeignKey(Clothe, related_name="images", on_delete=models.CASCADE)
    image = models.CharField()

    def __str__(self):
        return self.clothe.name