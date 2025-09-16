from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, "food_menu/index.html", {
        "title": "food_menu#views#index"
    })