# Лабораторная работа №2

РЕАЛИЗАЦИЯ ПРОСТОГО САЙТА СРЕДСТВАМИ DJANGO

**Цель:** овладеть практическими навыками реализации web‑сервисов средствами Django 3 и PostgreSQL.

**Практическое задание (вариант: Список научных конференций):**
- Хранить данные о конференциях: название, тематики, место и период проведения, описание, условия участия.
- Регистрация новых пользователей.
- Просмотр конференций и регистрация авторов на выступления; возможность редактировать и удалять свои регистрации.
- Добавление отзывов: дата конференции, текст, рейтинг (1–10), информация о комментаторе.
- Администратор через Django‑admin отмечает результат выступления (рекомендован к публикации или нет).
- Клиентская часть формирует таблицу участников по конференциям.

## Ход выполнения работы

### models.py
```python
from django.db import models
from django.contrib.auth.models import User

class Conference(models.Model):
    name = models.CharField(max_length=200)
    topic = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField()
    location_description = models.TextField()
    participation_terms = models.TextField()

class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE)
    presentation_topic = models.CharField(max_length=200)
    recommended = models.BooleanField(null=True, blank=True)

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    conference = models.ForeignKey(Conference, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
```

### forms.py
```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Registration, Review

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ["presentation_topic"]

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["text", "rating"]
```

### urls.py
```python
from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("", views.conference_list, name="conference_list"),
    path("conference/<int:conference_id>/", views.conference_detail, name="conference_detail"),
    path("conference/<int:conference_id>/register/", views.register_for_conference, name="register_for_conference"),
    path("registration/<int:registration_id>/delete/", views.delete_registration, name="delete_registration"),
    path("conference/<int:conference_id>/review/", views.add_review, name="add_review"),
    path("participants/", views.participants_list, name="participants_list"),
]
```

### Ключевые представления (views.py)
```python
@login_required
def register_for_conference(request, conference_id):
    conference = get_object_or_404(Conference, id=conference_id)
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.user = request.user
            registration.conference = conference
            registration.save()
            return redirect("conference_detail", conference_id=conference.id)
    else:
        form = RegistrationForm()
    return render(request, "registration_form.html", {"form": form})
```
(В файле также: регистрация пользователя, список/деталь конференции, добавление отзыва, удаление регистрации, таблица участников.)

## Результат
**Конференции:** 

![Конференции](../assets/lr2/img.png)

**Участники:** 

![Участники](../assets/lr2/img_1.png)

**Страница авторизации:** 

![Страница авторизации](../assets/lr2/img_2.png)

**Страница регистрации:** 

![Страница регистрации](../assets/lr2/img_3.png)

**Страница конференции:** 

![Страница конференции](../assets/lr2/img_4.png)
