from rest_framework import viewsets, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Destination, DestinationImage
from .serializers import DestinationSerializer, DestinationImageSerializer


class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all().order_by('place_name')
    serializer_class = DestinationSerializer
    permission_classes = [permissions.AllowAny]


class DestinationImageViewSet(viewsets.ModelViewSet):
    queryset = DestinationImage.objects.select_related('destination').all()
    serializer_class = DestinationImageSerializer
    permission_classes = [permissions.AllowAny]
    parser_classes = [MultiPartParser, FormParser]
