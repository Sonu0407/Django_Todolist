from django.db import models

# Create your models here.
class Task(models.Model):
    Task_name = models.CharField(max_length=200)
    Description = models.TextField()
    Status = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Task_name
