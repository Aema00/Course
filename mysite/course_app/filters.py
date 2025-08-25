from django_filters.rest_framework import FilterSet
from .models import Course


class CourseFilters(FilterSet):
    class Meta:
        model = Course
        fields = {
            'category': ['exact'],
            'price': ['gt', 'lt']
        }