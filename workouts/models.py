from django.db import models
from django.core.validators import MinValueValidator
from training.models import Exercise


class Workout(models.Model):
    title = models.CharField(max_length=80)
    date = models.DateField()
    notes = models.TextField(blank=True)

    exercises = models.ManyToManyField(
        Exercise,
        through="WorkoutExercise",
        related_name="workouts",
    )

    def __str__(self):
        return f"{self.title} ({self.date})"


class WorkoutExercise(models.Model):
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)

    sets = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    reps = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0)])
    rest_seconds = models.PositiveIntegerField(default=60)

    class Meta:
        unique_together = ("workout", "exercise")

    def __str__(self):
        return f"{self.workout.title} - {self.exercise.name}"