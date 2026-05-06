# stories/views.py
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .models import Story, Chapter
from .serializers import StorySerializer, StoryCreateSerializer, ChapterSerializer, ChapterCreateSerializer

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def story_list(request):
    if request.method == 'GET':
        stories = Story.objects.filter(user=request.user)
        serializer = StorySerializer(stories, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = StoryCreateSerializer(data=request.data)
        if serializer.is_valid():
            story = Story.objects.create(user=request.user, title=serializer.validated_data.get('title', ''))
            # Create first empty chapter
            Chapter.objects.create(story=story, chapter_number=1)
            return Response(StorySerializer(story).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def story_detail(request, story_id):
    try:
        story = Story.objects.get(id=story_id, user=request.user)
    except Story.DoesNotExist:
        return Response({'error': 'Story not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = StorySerializer(story)
        return Response(serializer.data)

    elif request.method == 'PUT':
        story.title = request.data.get('title', story.title)
        story.save()
        serializer = StorySerializer(story)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        story.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_chapter(request, story_id):
    try:
        story = Story.objects.get(id=story_id, user=request.user)
    except Story.DoesNotExist:
        return Response({'error': 'Story not found'}, status=status.HTTP_404_NOT_FOUND)
    
    next_number = story.chapters.count() + 1
    chapter = Chapter.objects.create(
        story=story,
        title=request.data.get('title', f'Chapter {next_number}'),
        content=request.data.get('content', ''),
        chapter_number=next_number
    )
    serializer = ChapterSerializer(chapter)
    return Response(serializer.data, status=status.HTTP_201_CREATED)

@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def chapter_detail(request, chapter_id):
    try:
        chapter = Chapter.objects.get(id=chapter_id, story__user=request.user)
    except Chapter.DoesNotExist:
        return Response({'error': 'Chapter not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        chapter.title = request.data.get('title', chapter.title)
        chapter.content = request.data.get('content', chapter.content)
        chapter.save()
        serializer = ChapterSerializer(chapter)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        chapter.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([AllowAny])
def public_stories(request):
    stories = Story.objects.all().order_by('-created_at')
    serializer = StorySerializer(stories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def public_story_detail(request, story_id):
    try:
        story = Story.objects.get(id=story_id)
        serializer = StorySerializer(story)
        return Response(serializer.data)
    except Story.DoesNotExist:
        return Response({'error': 'Story not found'}, status=status.HTTP_404_NOT_FOUND)