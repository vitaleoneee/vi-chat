from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/", include("vi_chat.apps.users.urls")),
    path("", include("vi_chat.apps.chat.urls")),
]
