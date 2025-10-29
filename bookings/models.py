from django.db import models
from ground.models import Ground

class Booking(models.Model):
    ground = models.ForeignKey(Ground, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    date = models.DateField()
    time_slot = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.ground.name} ({self.date})"
