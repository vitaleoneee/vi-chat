from django.urls import path
from django.views.generic import TemplateView
from vi_chat.apps.chat import views

app_name = "chat"
urlpatterns = [
    path("", TemplateView.as_view(template_name="chat/index.html"), name="index"),
    path("get-random-greeting/", views.get_random_greeting, name="greeting-random"),
    path("prompt-service/", views.prompt_service, name="prompt-service"),
]
