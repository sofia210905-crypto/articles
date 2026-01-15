from django.urls import path
from . import views
from .api_views import ArticleListAPI, ArticleDetailAPI, ArticlePublishedAPI

urlpatterns = [
    path('', views.article_list, name='article_list'),                     # /articles
    path('<int:id>/', views.article_detail, name='article_detail'),        # /articles/<id>/
    path('create/', views.article_create, name='article_create'),          # /articles/create
    path('<int:id>/edit/', views.article_edit, name='article_edit'),

    path('api/articles/', ArticleListAPI.as_view(), name='api_article_list'),
    path('api/articles/<int:id>/', ArticleDetailAPI.as_view(), name='api_article_detail'),
    path('api/articles/published/', ArticlePublishedAPI.as_view(), name='api_article_published'),
    # /articles/<id>/edit
]