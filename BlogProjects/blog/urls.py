from django.urls import path
from .import views

urlpatterns = [
    path('api/register',views.get_register),
    path('api/login', views.get_login)
  
]