from django.db.models import Count, Sum, Avg
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Country, Trip
from .serializers import CountrySerializer, TripSerializer
from .filters import TripFilter
from .pagination import TripPagination
from django.core.cache import cache
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from .models import Trip
from .serializers import TripSerializer


class CountryListCreateView(ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class CountryDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class TripListCreateView(ListCreateAPIView):
    serializer_class = TripSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = TripFilter
    search_fields = ['city', 'notes']
    ordering_fields = ['start_date', 'budget', 'rating']
    pagination_class = TripPagination

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Trip.objects.filter(user=self.request.user).order_by('-start_date')
        return Trip.objects.all().order_by('-start_date')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TripDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = TripSerializer

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Trip.objects.filter(user=self.request.user)
        return Trip.objects.all()


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def stats_view(request):
    stats = Trip.objects.filter(user=request.user).aggregate(
        trips_count=Count('id'),
        total_spent=Sum('budget'),
        average_rating=Avg('rating'),
    )
    return Response({
        'trips_count': stats['trips_count'],
        'total_spent': stats['total_spent'] or 0,
        'average_rating': round(stats['average_rating'] or 0, 2),
    })



class TripViewSet(ModelViewSet):
    queryset = Trip.objects.all()
    serializer_class = TripSerializer

    def list(self, request, *args, **kwargs):
        key = f"trips:list:{request.get_full_path()}"  
        data = cache.get(key)
        if data is None:
            print("CACHE MISS")
            response = super().list(request, *args, **kwargs)
            cache.set(key, response.data, 60 * 5) 
            return response
        print("CACHE HIT")
        return Response(data)