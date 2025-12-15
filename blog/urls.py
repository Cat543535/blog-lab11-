from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    # указываем шаблон
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
]