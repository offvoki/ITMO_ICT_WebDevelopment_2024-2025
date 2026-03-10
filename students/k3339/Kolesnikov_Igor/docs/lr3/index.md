# Лабораторная работа №3. Реализация серверной части на Django REST Framework

Цель: овладеть практическими навыками реализации web‑сервисов средствами Django REST Framework с токен‑авторизацией (Djoser).

Тематика: преподаватель создаёт задания, критерии оценок и варианты задания; студенты отправляют решения; другие студенты проводят peer‑review по критериям.

API доступно по префиксу `/api/`, аутентификация — по префиксу `/auth/` (Djoser).

## Модели базы данных 
1. **Assignment** — задание (title, description, created_at, author=User).
2. **Criteria** — критерии оценивания задания (assignment FK, description, max_score).
3. **AssignmentOption** — вариант задания (assignment FK, title, description).
4. **Submission** — решение студента (assignment FK, student=User, content, submitted_at).
5. **Review** — проверка решения (submission FK, reviewer=User, score, comment, reviewed_at).

## Описание эндпоинтов (DRF ModelViewSet)

### Assignments
- GET /api/assignments/ — список заданий
- POST /api/assignments/ — создать задание
- GET /api/assignments/{id}/ — детально
- PUT/PATCH /api/assignments/{id}/ — обновить
- DELETE /api/assignments/{id}/ — удалить

### Criteria
- GET /api/criteria/
- POST /api/criteria/
- GET /api/criteria/{id}/
- PUT/PATCH /api/criteria/{id}/
- DELETE /api/criteria/{id}/

### Submissions
- GET /api/submissions/
- POST /api/submissions/
- GET /api/submissions/{id}/
- PUT/PATCH /api/submissions/{id}/
- DELETE /api/submissions/{id}/

### Reviews
- GET /api/reviews/
- POST /api/reviews/
- GET /api/reviews/{id}/
- PUT/PATCH /api/reviews/{id}/
- DELETE /api/reviews/{id}/

### Auth (Djoser)
- POST /auth/token/login/ — получить токен
- POST /auth/token/logout/ — удалить токен
- GET /auth/users/me/ — текущий пользователь
- POST /auth/users/ — регистрация

Заголовок для защищённых запросов: `Authorization: Token <auth_token>`.

## Основные части кода

### `reviews/urls.py`
```python
router = DefaultRouter()
router.register(r'assignments', AssignmentViewSet)
router.register(r'criteria', CriteriaViewSet)
router.register(r'submissions', SubmissionViewSet)
router.register(r'reviews', ReviewViewSet)
urlpatterns = [
    path('', include(router.urls)),
]
```

### `reviews/views.py` (фрагменты)
```python
class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

class SubmissionViewSet(viewsets.ModelViewSet):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
```
Аналогично устроен `CriteriaViewSet`.

### `config/urls.py` (подключение API и Djoser)
```python
path('api/', include('reviews.urls')),
path('auth/', include('djoser.urls')),
path('auth/', include('djoser.urls.authtoken')),
```


