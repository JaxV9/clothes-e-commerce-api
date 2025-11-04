from .models import Clothe, ClotheImage, Tag
from rest_framework import serializers

class ClotheImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClotheImage
        fields = ['image']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['name']

class ClotheSerializer(serializers.ModelSerializer):
    images = ClotheImageSerializer(many=True, read_only=True) 
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Clothe
        fields = ['id', 'name', 'tags', 'description', 'price', 'images']