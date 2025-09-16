from .models import Clothe, ClotheImage
from rest_framework import serializers

class ClotheImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClotheImage
        fields = ['image']

class ClotheSerializer(serializers.ModelSerializer):
    images = ClotheImageSerializer(many=True, read_only=True) 

    class Meta:
        model = Clothe
        fields = ['id', 'name', 'description', 'price', 'images']