from django.contrib import admin
from .models import Country, Trip


class CountryAdmin(admin.ModelAdmin):
    list_display = ['name', 'continent']
    list_filter = ['continent']


class TripAdmin(admin.ModelAdmin):
    list_display = ['city', 'country', 'user', 'start_date', 'budget', 'rating']
    list_filter = ['country__continent', 'rating']


admin.site.register(Country, CountryAdmin)
admin.site.register(Trip, TripAdmin)
