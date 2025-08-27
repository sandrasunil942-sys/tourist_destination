from django.db import models

from django.contrib.auth.models import User

class Destination(models.Model):
    place_name = models.CharField(max_length=100)
    weather = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    description = models.TextField()
    google_map_link = models.URLField(blank=True, null=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='destinations',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.place_name

class DestinationImage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='destination_images/')

    def __str__(self):
        return f"Image for {self.destination.place_name}"

