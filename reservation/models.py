from django.db import models

class Flight(models.Model):
    id = models.AutoField(primary_key=True)
    flight_number = models.CharField(max_length=20)
    operating_airlines = models.CharField(max_length=255)
    departure_city = models.CharField(max_length=255)
    arrival_city = models.CharField(max_length=255)
    date_of_departure = models.DateField()
    estimated_departure_time = models.TimeField()

    def __str__(self):
        return f"{self.operating_airlines} - {self.flight_number}"

    class Meta:
        db_table = 'flight'