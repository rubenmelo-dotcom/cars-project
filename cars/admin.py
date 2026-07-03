from tabnanny import verbose
from django.contrib import admin
from .models import Car, Brand


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    class Meta:
        verbose_name = 'Brand'
        verbose_name_plural = "Brand's"
    list_display = 'name',
    list_display_links = 'name',


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    class Meta:
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'

    list_display = 'brand', 'model', 'factory_year', \
         'model_year', 'value',
    list_display_links = 'brand',
    search_fields = 'brand', 'model',
    list_per_page = 15

