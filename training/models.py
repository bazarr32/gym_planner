from django.db import models

# Create your models here.
from django.core.validators import MinValueValidator
from django.db import models


class Exercise(models.Model):
    class MuscleGroup(models.TextChoices):
        CHEST = "chest", "Chest"
        BACK = "back", "Back"
        LEGS = "legs", "Legs"
        SHOULDERS = "shoulders", "Shoulders"
        ARMS = "arms", "Arms"
        CORE = "core", "Core"

    class Difficulty(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    name = models.CharField(
        max_length=80,
        unique=True,
        error_messages={"unique": "Exercise with this name already exists."},
    )
    muscle_group = models.CharField(max_length=20, choices=MuscleGroup.choices)
    difficulty = models.CharField(max_length=20, choices=Difficulty.choices)
    equipment = models.CharField(max_length=60, blank=True)

    def __str__(self):
        return self.name

