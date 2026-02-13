from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=150, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    author = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)