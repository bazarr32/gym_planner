from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("exercises/", views.exercise_list, name="exercise_list"),
    path("exercises/create/", views.exercise_create, name="exercise_create"),
    path("exercises/<int:pk>/edit/", views.exercise_edit, name="exercise_edit"),
    path("exercises/<int:pk>/delete/", views.exercise_delete, name="exercise_delete"),
    path("exercises/<int:pk>/", views.exercise_detail, name="exercise_detail"),
    path("about/", views.about, name="about"),
    path("statistics/", views.statistics, name="statistics"),
    path("contact/", views.contact, name="contact"),
    path("dashboard/", views.dashboard, name="dashboard"),
]