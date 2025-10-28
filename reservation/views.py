from django.shortcuts import render
from .models import Flight


def flight_list(request):
    flights = Flight.objects.all().order_by('date_of_departure', 'estimated_departure_time')
    return render(request, 'reservation/flight_list.html', {'flights': flights})
