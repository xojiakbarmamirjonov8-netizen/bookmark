from django.urls import path
from .api_views import (
    BookmarkListCreateAPIView,
    BookmarkDetailAPIView,
    CategoryListAPIView,
)

urlpatterns = [
    path('bookmarks/', BookmarkListCreateAPIView.as_view()),
    path('bookmarks/<int:pk>/', BookmarkDetailAPIView.as_view()),
    path('categories/', CategoryListAPIView.as_view()),
]