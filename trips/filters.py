import django_filters
from .models import Trip


class TripFilter(django_filters.FilterSet):
    continent = django_filters.CharFilter(field_name='country__continent')
    budget_min = django_filters.NumberFilter(field_name='budget', lookup_expr='gte')
    budget_max = django_filters.NumberFilter(field_name='budget', lookup_expr='lte')
    rating_min = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    year = django_filters.NumberFilter(field_name='start_date', lookup_expr='year')

    class Meta:
        model = Trip
        fields = ['country', 'continent', 'budget_min', 'budget_max', 'rating_min', 'year']
