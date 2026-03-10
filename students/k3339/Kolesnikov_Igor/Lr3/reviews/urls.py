from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AssignmentViewSet,
    CriteriaViewSet,
    SubmissionViewSet,
    ReviewViewSet
)

router = DefaultRouter()

router.register(r'assignments', AssignmentViewSet)
router.register(r'criteria', CriteriaViewSet)
router.register(r'submissions', SubmissionViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]