from django.contrib import admin
from .models import Article, Group, SearchHistory

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'group', 'created_at')

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    pass

@admin.register(SearchHistory)
class SearchHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'query', 'created_at')