from django.urls import path
from django.http import HttpResponse
from .views import BookListView, BookDetailView, BookTemplateView

urlpatterns = [
    path('', BookTemplateView.as_view(), name='book-template'),   # الصفحة الرئيسية
    path('book-list/', BookListView.as_view(), name='book-list'),
    path('book-detail/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('favicon.ico', lambda request: HttpResponse(status=204)),
]
