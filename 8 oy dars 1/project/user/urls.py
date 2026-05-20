from django.urls import path
from django.contrib.auth.views import LoginView

from .views import register_user

urlpatterns = [
    path('register' , register_user , name= 'register_user'),
    path('login/' ,LoginView.as_view() , name='login')
]

