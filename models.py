# stories/models.py
from django.db import models
from django.conf import settings
from django.utils import timezone

class Story(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stories')
    title = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title or f"Story {self.id}"

    class Meta:
        db_table = 'stories'
        ordering = ['-updated_at']

class Chapter(models.Model):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='chapters')
    title = models.CharField(max_length=255, blank=True)
    content = models.TextField(blank=True)
    chapter_number = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Chapter {self.chapter_number}: {self.title}"

    class Meta:
        db_table = 'chapters'
        ordering = ['chapter_number']