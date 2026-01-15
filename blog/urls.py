from django.urls import path, include
from django.views.generic import RedirectView
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('articles/', include('articles.urls')),  # если есть приложение articles
    # Перенаправление на статьи или другую страницу
    path('', RedirectView.as_view(url='/articles/')),
]