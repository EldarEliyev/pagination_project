from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from.models import Furniture
from.serializers import FurnitureSerializer


class SmallSetPagination(PageNumberPagination):
    page_size = 5 
    page_size_query_param = 'page_size'
    max_page_size = 100


class FurnitureViewSet(viewsets.ModelViewSet):
    queryset = Furniture.objects.all()
    serializer_class = FurnitureSerializer
    pagination_class = SmallSetPagination

    
