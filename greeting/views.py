from django.shortcuts import render
from .models import UserProfile

def home_view(request):
    greeting = None
    error = None

    if request.method == 'POST':
        user_name = request.POST.get('name', '').strip()

        if not user_name:
            error = "Имя не может быть пустым!"
        else:
            user = UserProfile(name=user_name)
            user.save()
            greeting = f"Привет, {user_name}! Мы рады Вас приветствовать."

    context = {
        'greeting': greeting,
        'error': error
    }
    return render(request, 'home.html', context)
