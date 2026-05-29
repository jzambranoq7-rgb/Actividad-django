from django.contrib import admin
from django.urls import path
from app1.views import presentacion
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', presentacion),
]