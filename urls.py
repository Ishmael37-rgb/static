# stories/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('stories/', views.story_list, name='story_list'),
    path('stories/<int:story_id>/', views.story_detail, name='story_detail'),
    path('stories/<int:story_id>/chapters/', views.add_chapter, name='add_chapter'),
    path('chapters/<int:chapter_id>/', views.chapter_detail, name='chapter_detail'),
    path('public/stories/', views.public_stories, name='public_stories'),
    path('public/stories/<int:story_id>/', views.public_story_detail, name='public_story_detail'),
]