from django.contrib import admin
from django.http import HttpResponse
from django.urls import path

def index(request):
    return HttpResponse("🚀 Hello from Django on Fly.io!")

def health(request):
    return HttpResponse("ok")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", index),
    path("health/", health),
]
