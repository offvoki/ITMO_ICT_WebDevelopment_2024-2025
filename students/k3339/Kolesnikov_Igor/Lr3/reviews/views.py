from django.shortcuts import render
from rest_framework import viewsets
from .models import Assignment, Criteria, Submission, Review
from .serializers import (
    AssignmentSerializer,
    CriteriaSerializer,
    SubmissionSerializer,
    ReviewSerializer
)
# API для заданий
class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

# API для критериев
class CriteriaViewSet(viewsets.ModelViewSet):
    queryset = Criteria.objects.all()
    serializer_class = CriteriaSerializer

# API для решений студентов
class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer

# API для проверок заданий
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer