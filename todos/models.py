from django.db import models

class Todo(models.Model):
    """
    Todo Resource Model.
    Represents a task in the system.
    """
    title = models.CharField(max_length=200, help_text="The title of the todo item.")
    description = models.TextField(blank=True, help_text="Detailed description of the task.")
    completed = models.BooleanField(default=False, help_text="Status of the task.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
