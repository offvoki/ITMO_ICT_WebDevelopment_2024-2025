from rest_framework import serializers
from .models import Assignment, Criteria, Submission, Review


# Сериализатор для модели Assignment
class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = "__all__"

# Сериализатор для критериев оценки
class CriteriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Criteria
        fields = "__all__"

# Сериализатор для решений студентов
class SubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = "__all__"

# Сериализатор для проверки заданий
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"