from .models import  Property
from django_filters import FilterSet

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'city':['exact'],
            'price':['gt','lt'],
            'max_guests':['exact'],
            'property_role':['exact']
        }

