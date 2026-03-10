from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import Conference
from .forms import ReviewForm
from .models import Registration
from .forms import RegistrationForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

# Представление регистрации пользователя
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})

# Представление списка конференций
# Список конференций с поиском и пагинацией
def conference_list(request):

    query = request.GET.get("q")

    conferences = Conference.objects.all()

    # Поиск по названию конференции
    if query:
        conferences = conferences.filter(name__icontains=query)

    paginator = Paginator(conferences, 5)

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "conference_list.html", {
        "page_obj": page_obj,
        "query": query
    })


# Представление страницы одной конференции
def conference_detail(request, conference_id):
    conference = Conference.objects.get(id=conference_id)
    return render(request, "conference_detail.html", {"conference": conference})


# Регистрация пользователя на конференцию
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


# Удаление регистрации
@login_required
def delete_registration(request, registration_id):

    registration = get_object_or_404(Registration, id=registration_id)

    if registration.user == request.user:
        registration.delete()

    return redirect("conference_list")

# Добавление отзыва
@login_required
def add_review(request, conference_id):

    conference = get_object_or_404(Conference, id=conference_id)

    if request.method == "POST":
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.conference = conference
            review.save()

            return redirect("conference_detail", conference_id=conference.id)

    else:
        form = ReviewForm()

    return render(request, "review_form.html", {"form": form})

# Представление таблицы участников конференций
def participants_list(request):

    registrations = Registration.objects.select_related("conference", "user")

    return render(request, "participants_list.html", {"registrations": registrations})