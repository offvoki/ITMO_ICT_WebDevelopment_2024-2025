# Импорт формы создания пользователя
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Registration, Review



# Форма регистрации нового пользователя
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

# Форма регистрации на выступление
class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ["presentation_topic"]

# Форма добавления отзыва
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["text", "rating"]