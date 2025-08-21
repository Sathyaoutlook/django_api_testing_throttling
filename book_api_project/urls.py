# ...existing code...
from django.contrib import admin
from django.urls import path, include

from django.http import HttpResponse

def home(request):
    return HttpResponse('<h2>Welcome to the Book API!</h2><p>Try <a href="/v1/books/">v1/books/</a>, <a href="/v2/books/">v2/books/</a>, or <a href="/api/books/">api/books/</a>.</p>')

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('v1/', include(('api.urls_v1', 'v1'), namespace='v1')),
    path('v2/', include(('api.urls_v2', 'v2'), namespace='v2')),
    path('api/', include('api.urls')),
]
