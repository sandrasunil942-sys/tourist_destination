from rest_framework import serializers
from . import models
from .models import Destination,DestinationImage


class DestinationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DestinationImage
        fields = ['id', 'image']

class DestinationSerializer(serializers.ModelSerializer):
    images = DestinationImageSerializer(many=True, read_only=True)

    class Meta:
        model = Destination
        fields = ['id', 'place_name', 'weather', 'state', 'district', 'description', 'google_map_link', 'images']
