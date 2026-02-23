from django.shortcuts import render, get_object_or_404, redirect
from django import forms

from .models import Workout, WorkoutExercise
from training.models import Exercise


# ----------------------------
# FORMS
# ----------------------------
class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ["title", "date", "notes"]
        labels = {
            "title": "Workout title",
            "date": "Workout date",
            "notes": "Notes",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Push Day / Leg Day ..."}),
            "notes": forms.Textarea(attrs={"rows": 4, "placeholder": "Optional notes..."}),
            "date": forms.DateInput(attrs={"type": "date"}),
        }


class AddExerciseToWorkoutForm(forms.ModelForm):
    class Meta:
        model = WorkoutExercise
        fields = ["exercise", "sets", "reps", "weight_kg", "rest_seconds"]
        widgets = {
            "sets": forms.NumberInput(attrs={"min": 1}),
            "reps": forms.NumberInput(attrs={"min": 1}),
            "weight_kg": forms.NumberInput(attrs={"min": 0, "step": "0.5"}),
            "rest_seconds": forms.NumberInput(attrs={"min": 0}),
        }


# ----------------------------
# WORKOUT CRUD
# ----------------------------
def workout_list(request):
    workouts = Workout.objects.all().order_by("-date")
    return render(request, "workouts/workout_list.html", {"workouts": workouts})


def workout_detail(request, pk):
    workout = get_object_or_404(Workout, pk=pk)
    return render(request, "workouts/workout_detail.html", {"workout": workout})


def workout_create(request):
    if request.method == "POST":
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save()
            return redirect("workout_detail", pk=workout.pk)
    else:
        form = WorkoutForm()

    return render(request, "workouts/workout_create.html", {"form": form})


def workout_edit(request, pk):
    workout = get_object_or_404(Workout, pk=pk)

    if request.method == "POST":
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            return redirect("workout_detail", pk=pk)
    else:
        form = WorkoutForm(instance=workout)

    return render(request, "workouts/workout_edit.html", {"form": form, "workout": workout})


def workout_delete(request, pk):
    workout = get_object_or_404(Workout, pk=pk)

    if request.method == "POST":
        workout.delete()
        return redirect("workout_list")

    return render(request, "workouts/workout_delete.html", {"workout": workout})


# ----------------------------
# ADD EXERCISE TO WORKOUT (M2M through WorkoutExercise)
# ----------------------------
def workout_add_exercise(request, pk):
    workout = get_object_or_404(Workout, pk=pk)

    if request.method == "POST":
        form = AddExerciseToWorkoutForm(request.POST)
        if form.is_valid():
            we = form.save(commit=False)
            we.workout = workout
            we.save()
            return redirect("workout_detail", pk=workout.pk)
    else:
        form = AddExerciseToWorkoutForm()

    return render(request, "workouts/workout_add_exercise.html", {"form": form, "workout": workout})