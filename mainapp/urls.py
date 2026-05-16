from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('articles/', views.article_list, name='articles'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
    path('podcasts/', views.podcast_list, name='podcasts'),
    path('resources/', views.resource_list, name='resources'),
]