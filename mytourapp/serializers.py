from . models import *
from rest_framework import serializers

class TourismSerializers(serializers.ModelSerializer):
    class Meta:
        model=Tourism
        fields='__all__'