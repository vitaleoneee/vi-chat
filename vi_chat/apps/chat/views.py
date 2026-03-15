import random

from django.http import HttpResponse

from vi_chat.apps.chat.greetings_templates import GREETINGS_TEMPLATES


def get_random_greeting(request):
    name = request.GET.get("name").title()
    template = random.choice(GREETINGS_TEMPLATES)
    greeting = template.format(name=name) if "{name}" in template else template

    return HttpResponse(greeting)
