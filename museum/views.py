from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def accident(request):
    return render(request, 'accident.html')


def nature(request):
    return render(request, 'nature.html')


def myths(request):
    return render(request, 'myths.html')