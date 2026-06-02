from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_user, name='add_user'),
    path('search/', views.search_user, name='search_user'),
    path('delete/<int:id>/', views.delete_user, name='delete_user'),
]