# stories/serializers.py
from rest_framework import serializers
from .models import Story, Chapter

class ChapterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = ('id', 'title', 'content', 'chapter_number', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

class StorySerializer(serializers.ModelSerializer):
    chapters = ChapterSerializer(many=True, read_only=True)
    author_name = serializers.CharField(source='user.get_full_name', read_only=True)
    author_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Story
        fields = ('id', 'title', 'chapters', 'author_name', 'author_email', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

class StoryCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Story
        fields = ('title',)

class ChapterCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = ('title', 'content')