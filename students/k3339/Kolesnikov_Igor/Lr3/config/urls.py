from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # API приложения
    path('api/', include('reviews.urls')),

    # авторизация
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]