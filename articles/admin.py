from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'published', 'created_at')
    list_filter = ('published',)
    search_fields = ('title', 'slug', 'content')
    prepopulated_fields = {"slug": ("title",)}

