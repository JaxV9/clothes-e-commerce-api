from django.contrib import admin
from .models import Clothe, ClotheImage, Tag


# Register your models here.
admin.site.register([
    Clothe,
    ClotheImage,
    Tag
])
