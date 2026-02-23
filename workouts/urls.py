from django.urls import path
from . import views

urlpatterns = [
    path("workouts/", views.workout_list, name="workout_list"),
    path("workouts/create/", views.workout_create, name="workout_create"),
    path("workouts/<int:pk>/", views.workout_detail, name="workout_detail"),
    path("workouts/<int:pk>/edit/", views.workout_edit, name="workout_edit"),
    path("workouts/<int:pk>/delete/", views.workout_delete, name="workout_delete"),
    path("", views.workout_list, name="workout_list"),
    path("create/", views.workout_create, name="workout_create"),
    path("<int:pk>/add-exercise/", views.workout_add_exercise, name="workout_add_exercise"),
]
