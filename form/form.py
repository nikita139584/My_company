
from django.shortcuts import redirect


def contact(request):
    return redirect('form')


def home(request):
    return redirect('main')


def about(request):
    return redirect('main')
