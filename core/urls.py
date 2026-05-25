from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), # Admin lives here
    path('', include('store.urls')), # All store URLs are included here
]