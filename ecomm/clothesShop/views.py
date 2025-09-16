from rest_framework import generics
from django.shortcuts import render
from .serializer import ClotheSerializer
from .models import Clothe

# Create your views here.
class ClotheListView(generics.ListAPIView):
    queryset = Clothe.objects.all()
    serializer_class = ClotheSerializer