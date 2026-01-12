from django.urls import path
from . import views

urlpatterns = [
    path('', views.timeline, name='timeline'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/create/', views.post_create, name='post_create'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:pk>/delete/', views.post_confirm_delete, name='post_confirm_delete'),
    path('api/weather/', views.weather, name='weather'),
]
