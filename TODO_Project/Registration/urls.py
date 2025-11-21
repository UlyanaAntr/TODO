
from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('', views.welcome, name = 'welcome'),
    path('register/', views.register, name = 'register'),
    path('sign_in/', views.register, name = 'sign_in'),
]
