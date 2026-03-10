from django.db import models
from django.contrib.auth.models import User


# Модель конференции
class Conference(models.Model):
    name = models.CharField(max_length=200)
    topic = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField()
    location_description = models.TextField()
    participation_terms = models.TextField()

    def __str__(self):
        return self.name


# Модель регистрации пользователя на выступление
class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE)
    presentation_topic = models.CharField(max_length=200)

    # результат выступления (указывает администратор)
    recommended = models.BooleanField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.conference.name}"


# Модель отзывов о конференции
class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review {self.conference.name} - {self.user.username}"