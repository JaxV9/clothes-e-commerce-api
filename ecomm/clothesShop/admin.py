from django.contrib import admin
from .models import Clothe, ClotheImage


# Register your models here.
admin.site.register([
    Clothe,
    ClotheImage
])
