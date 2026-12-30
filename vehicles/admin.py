from django.contrib import admin
from .models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'make',
        'model',
        'year',
        'mileage',
        'purchase_price',
        'status',
    )

    search_fields = ('make', 'model')
    list_filter = ('year', 'status')