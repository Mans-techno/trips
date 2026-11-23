from django.urls import path
from .views import *

urlpatterns = [
    path('countries/', CountryListCreateView.as_view(), name='country_list_create'),
    path('countries/<int:pk>/', CountryDetailView.as_view(), name='country_detail'),
    path('trips/', TripListCreateView.as_view(), name='trip_list_create'),
    path('trips/stats/', stats_view, name='trip_stats'),
    path('trips/<int:pk>/', TripDetailView.as_view(), name='trip_detail'),
]
