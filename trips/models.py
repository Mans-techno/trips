from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Country(models.Model):
    continents = [
        ('Asia', 'Азия'),
        ('Europe', 'Европа'),
        ('Africa', 'Африка'),
        ('America', 'Америка'),
    ]
    name = models.CharField(max_length=100, unique=True)
    continent = models.CharField(max_length=20, choices=continents)

    def __str__(self):
        return self.name


class Trip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trips')
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='trips')
    city = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.city
