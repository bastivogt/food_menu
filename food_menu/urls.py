from django.urls import path

from food_menu import views

app_name = "food_menu"
urlpatterns = [
    path("", views.index, name="index")
]