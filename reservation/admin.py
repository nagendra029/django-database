from django.contrib import admin
from .models import Flight


@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ('flight_number', 'operating_airlines', 'departure_city', 'arrival_city', 'date_of_departure', 'estimated_departure_time')
    list_filter = ('operating_airlines', 'departure_city', 'arrival_city')
    search_fields = ('flight_number',)
