from django.urls import path
from . import views, api_views

app_name = 'articles'

urlpatterns = [
    path('articles', views.article_list, name='list'),
    path('articles/create', views.article_create, name='create'),
    path('articles/<int:article_id>/edit', views.article_edit, name='edit'),

    # Бонусный JSON API
    path('api/articles', api_views.api_articles, name='api_list_create'),
    path('api/articles/<int:article_id>', api_views.api_article_detail, name='api_detail'),
]