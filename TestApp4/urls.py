from django.urls import path
from . import views

urlpatterns = [
    path('', views.register),
    path('login/', views.login_view, name = 'Login Page'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name = 'dashboard'),

]