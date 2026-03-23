from django.db import models

# Create your models here.

class Blog(models.Model):
    title = models.CharField(max_length=100)
    short_description = models.CharField(max_length=250)
    content = models.TextField()

    image = models.ImageField(null=True, blank=True)
    priority = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

# M , V, T

