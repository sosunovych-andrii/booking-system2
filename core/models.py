from django.core.exceptions import ValidationError
from django.db import models

# Create your models here.
class RoomType(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return self.name


class Room(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    room_type = models.ForeignKey(
        RoomType,
        on_delete=models.SET_NULL,
        null=True,
        related_name="rooms"
    )
    capacity = models.PositiveIntegerField()
    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled")
    ]
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE
    )
    user_name = models.CharField(max_length=222)
    email = models.EmailField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="pending"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.room}: {self.user_name}"

    def clean(self) -> None:
        if self.start_time >= self.end_time:
            raise ValidationError("End time must be after start time")
