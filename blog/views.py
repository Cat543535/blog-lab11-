from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.db.models import Q
from .models import Article, SearchHistory
from .forms import UserRegisterForm


# Функция регистрации
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # авто-вход после регистрации
            messages.success(request, 'Успешная регистрация!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'blog/register.html', {'form': form})


# Функция выхода
def user_logout(request):
    logout(request)
    return redirect('home')


# Главная страница(список +поиск +история)
def home(request):
    query = request.GET.get('q')  # Получаем текст из поиска

    # Логика Истории
    # Если есть запрос И пользователь вошел то сохраняем в бд
    if query and request.user.is_authenticated:
        SearchHistory.objects.create(user=request.user, query=query)

    #Логика Поиска
    articles = Article.objects.all().order_by('-created_at')

    if query:
        articles = articles.filter(
            Q(title__icontains=query) |
            Q(author__username__icontains=query) |
            Q(content__icontains=query)
        )

    #Получение истории для отображения
    my_history = None
    if request.user.is_authenticated:
        # Берем последние 5 запросов пользователя
        my_history = SearchHistory.objects.filter(user=request.user).order_by('-created_at')[:5]

    return render(request, 'blog/home.html', {
        'articles': articles,
        'query': query,
        'history': my_history
    })