from rest_framework.pagination import PageNumberPagination


class TripPagination(PageNumberPagination):
    page_size = 5
