from rest_framework import serializers
from .models import Article


class ArticleSerializer(serializers.ModelSerializer):

    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)

    class Meta:
        model = Article
        fields = ['id', 'title', 'slug', 'content', 'published', 'created_at']
        read_only_fields = ['created_at']