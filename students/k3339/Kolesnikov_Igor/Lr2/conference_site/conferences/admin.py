from django.contrib import admin
from .models import Conference, Registration, Review


# Регистрация модели конференций в админке
admin.site.register(Conference)

# Регистрация модели регистраций пользователей
admin.site.register(Registration)

# Регистрация модели отзывов
admin.site.register(Review)