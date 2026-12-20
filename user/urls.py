from django.urls import path
from .views import *

app_name = 'user'

urlpatterns = [
    path('', views.homes, name='home'),
    
]