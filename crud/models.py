from django.db import models


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "Todo", "todo"
        PROGRESS = "In-Progress", "in-progress"
        DONE = "Done", "done"

    description = models.CharField(max_length=20, blank=False)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO,
    )

    def __str__(self):
        return self.description