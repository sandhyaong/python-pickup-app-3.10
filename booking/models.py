# from django.db import models

# # Create your models here.
# class Booking(models.Model):
#     name = models.CharField(max_length=100)
#     pickup_location = models.CharField(max_length=200)
#     dropoff_location = models.CharField(max_length=200)
#     pickup_time = models.DateTimeField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     cost = models.IntegerField()

#     def __str__(self):
#         return f"Booking for {self.name} from {self.pickup_location} to {self.dropoff_location} at {self.pickup_time}"
# New
from django.db import models
from django.contrib.auth.models import User

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    name = models.CharField(max_length=100)
    pickup_location = models.CharField(max_length=200)
    dropoff_location = models.CharField(max_length=200)
    pickup_time = models.DateTimeField()
    cost = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.pickup_location} → {self.dropoff_location}"
