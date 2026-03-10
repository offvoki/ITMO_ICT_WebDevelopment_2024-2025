# Импорт функций маршрутизации
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Подключение маршрутов приложения
    path('', include('conferences.urls')),

    # Подключение стандартной авторизации Django
    path('accounts/', include('django.contrib.auth.urls')),
]