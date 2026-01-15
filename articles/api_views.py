from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from .models import Article
from .serializers import ArticleSerializer

class ArticleListAPI(generics.ListCreateAPIView):
    """
    API для получения списка статей и создания новых
    GET /api/articles/ - получить все статьи
    POST /api/articles/ - создать новую статью
    """
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    permission_classes = [AllowAny]  # Разрешаем доступ всем

class ArticleDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    """
    API для работы с конкретной статьей
    GET /api/articles/<id>/ - получить статью
    PUT /api/articles/<id>/ - обновить статью
    DELETE /api/articles/<id>/ - удалить статью
    """
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    permission_classes = [AllowAny]  # Разрешаем доступ всем
    lookup_field = 'id'

class ArticlePublishedAPI(generics.ListAPIView):
    """
    API для получения только опубликованных статей
    GET /api/articles/published/ - получить опубликованные статьи
    """
    queryset = Article.objects.filter(published=True)
    serializer_class = ArticleSerializer
    permission_classes = [AllowAny]