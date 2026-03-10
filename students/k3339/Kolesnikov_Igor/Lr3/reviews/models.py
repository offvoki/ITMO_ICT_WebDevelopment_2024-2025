from django.db import models
from django.contrib.auth.models import User

# Модель задания, которое создаёт преподаватель
class Assignment(models.Model):
    title = models.CharField(max_length=200)  # название задания
    description = models.TextField()  # описание задания
    created_at = models.DateTimeField(auto_now_add=True)  # дата создания
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # преподаватель

    def __str__(self):
        return self.title

# Критерии оценки задания
class Criteria(models.Model):
    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="criteria"
    )
    description = models.CharField(max_length=255)  # описание критерия
    max_score = models.IntegerField()  # максимальный балл

    def __str__(self):
        return f"{self.assignment.title} - {self.description}"

# Решение задания студентом
class Submission(models.Model):
    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    student = models.ForeignKey(User, on_delete=models.CASCADE)

    content = models.TextField()  # текст решения
    submitted_at = models.DateTimeField(auto_now_add=True)  # дата отправки

    def __str__(self):
        return f"{self.student.username} - {self.assignment.title}"

# Проверка задания другим студентом
class Review(models.Model):
    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)

    score = models.IntegerField()  # выставленный балл
    comment = models.TextField()  # комментарий

    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.reviewer.username}"

class AssignmentOption(models.Model):
    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="options"
    )

    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title