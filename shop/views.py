from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Главная страница")

def about(request):
    return HttpResponse("О нас")

def contact(request):
    return HttpResponse("Контакты")

def product_list(request):
    return HttpResponse("Список товаров")

def product_detail(request, pk):
    return HttpResponse(f"Товар #{pk}")

def login_view(request):
    return HttpResponse("Страница входа")

def register_view(request):
    return HttpResponse("Страница регистрации")

def logout_view(request):
    return HttpResponse("Выход выполнен")