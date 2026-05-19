from django.urls import path
from .views import home, info

urlpatterns = [
    path('', home),
    path('info/', info),
]