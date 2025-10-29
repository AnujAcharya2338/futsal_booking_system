from django.db import models

# Create your models here.
class Ground(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    price_per_hour = models.DecimalField(max_digits=6, decimal_places=2)

    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='ground_images/', blank=True, null=True)

    def __str__(self):
        return self.name