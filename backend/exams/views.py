from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Exam
from .serializers import ExamSerializer

class ExamViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Exam.objects.all().prefetch_related('dates')
    serializer_class = ExamSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category']
    search_fields = ['name', 'conducting_body', 'category']
