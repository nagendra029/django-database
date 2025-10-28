from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.flight_list, name='home'),
    path('admin/', admin.site.urls),
    path('flights/', views.flight_list, name='flight_list'),
]

