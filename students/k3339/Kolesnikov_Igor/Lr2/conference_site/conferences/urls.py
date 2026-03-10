# Импорт маршрутизации
from django.urls import path
from . import views

urlpatterns = [

    # Регистрация пользователя
    path("register/", views.register, name="register"),

    # Список конференций
    path("", views.conference_list, name="conference_list"),

    # Страница конференции
    path("conference/<int:conference_id>/", views.conference_detail, name="conference_detail"),

    # Регистрация на выступление
    path("conference/<int:conference_id>/register/", views.register_for_conference, name="register_for_conference"),

    # Удаление регистрации
    path("registration/<int:registration_id>/delete/", views.delete_registration, name="delete_registration"),

    # Добавление отзыва
    path("conference/<int:conference_id>/review/", views.add_review, name="add_review"),

    # Таблица участников конференций
    path("participants/", views.participants_list, name="participants_list"),
]

