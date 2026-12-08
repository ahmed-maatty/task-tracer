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
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.description