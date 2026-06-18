from django.urls import path
from . import views
urlpatterns = [
    path('', views.home_feed, name='home_feed'),
    path('video/<int:pk>/', views.video_detail, name='video_detail')
]