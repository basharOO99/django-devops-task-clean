from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcom to Djano Book Shop")

urlpatterns = [
    path('', home),                 # ✅ مسار صريح
    path('admin/', admin.site.urls),
    path('', include('books.urls')),
]
