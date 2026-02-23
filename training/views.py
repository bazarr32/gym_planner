from django.shortcuts import render, get_object_or_404, redirect
from django import forms
from .models import Exercise


# HOME - начална страница
def home(request):
    return render(request, "training/home.html")


# LIST - показва всички упражнения
def exercise_list(request):
    exercises = Exercise.objects.all().order_by("name")
    return render(request, "training/exercise_list.html", {"exercises": exercises})


# DETAIL - показва едно упражнение
def exercise_detail(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    return render(request, "training/exercise_detail.html", {"exercise": exercise})


# FORM
class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ["name", "muscle_group", "difficulty", "equipment"]


# CREATE - създаване на упражнение
def exercise_create(request):
    if request.method == "POST":
        form = ExerciseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("exercise_list")
    else:
        form = ExerciseForm()

    return render(request, "training/exercise_create.html", {"form": form})


# EDIT - редактиране на упражнение
def exercise_edit(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)

    if request.method == "POST":
        form = ExerciseForm(request.POST, instance=exercise)
        if form.is_valid():
            form.save()
            return redirect("exercise_detail", pk=pk)
    else:
        form = ExerciseForm(instance=exercise)

    return render(request, "training/exercise_edit.html", {
        "form": form,
        "exercise": exercise
    })


# DELETE - изтриване
def exercise_delete(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)

    if request.method == "POST":
        exercise.delete()
        return redirect("exercise_list")

    return render(request, "training/exercise_delete.html", {
        "exercise": exercise
    })
def about(request):
    return render(request, "training/about.html")
def statistics(request):
    total_exercises = Exercise.objects.count()

    context = {
        "total_exercises": total_exercises
    }

    return render(request, "training/statistics.html", context)
def contact(request):
    return render(request, "training/contact.html")
def dashboard(request):
    exercises = Exercise.objects.all()

    context = {
        "exercises": exercises
    }

    return render(request, "training/dashboard.html", context)