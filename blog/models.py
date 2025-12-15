from django.db import models
from django.contrib.auth.models import User


# 1. Модель группы(категории)
class Group(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название группы")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Группа"
        verbose_name_plural = "Группы"


# 2. модель статьи
class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Текст статьи")
    group = models.ForeignKey(Group, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Группа")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"


# 3. Модель истории поиска
class SearchHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    query = models.CharField(max_length=255, verbose_name="Запрос")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время поиска")

    def __str__(self):
        return f"{self.user} - {self.query}"

    class Meta:
        verbose_name = "Запись истории"
        verbose_name_plural = "История поиска"




