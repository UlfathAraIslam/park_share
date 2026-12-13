from django.db import models
from django.contrib.auth.models import User

class ParkingSpace(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='parking_spaces'
    )

    title = models.CharField(max_length=200)
    address = models.CharField(max_length=255)
    description = models.TextField()
    price_per_hour = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    image = models.ImageField(
        upload_to='parking/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    
    available_spaces = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title