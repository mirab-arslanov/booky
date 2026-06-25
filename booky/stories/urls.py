from django.urls import include, path

from .views import (
    IndexView, StoryListView, StoryDetailView, StoryCreateView,
    StoryDeleteView, StoryUpdateView,
    CharacterListView, CharacterDetailView, CharacterCreateView,
    CharacterDeleteView, CharacterUpdateView
)


app_name = 'story'


character_patterns = [
    path('', CharacterListView.as_view(), name='list'),
    path('<int:char_id>/', CharacterDetailView.as_view(), name='detail'),
    path('create/', CharacterCreateView.as_view(), name='create'),
    path(
        '<int:char_id>/delete/', CharacterDeleteView.as_view(), name='delete'
    ),
    path(
        '<int:char_id>/update/', CharacterUpdateView.as_view(), name='update'
    ),
]


story_patterns = [
    path('', StoryListView.as_view(), name='list'),
    path('<int:pk>/', StoryDetailView.as_view(), name='detail'),
    path('create/', StoryCreateView.as_view(), name='create'),
    path('<int:pk>/delete/', StoryDeleteView.as_view(), name='delete'),
    path('<int:pk>/update/', StoryUpdateView.as_view(), name='update'),
    path(
        '<int:pk>/characters/',
        include(character_patterns, namespace='character')
    )
]


urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('stories/', include(story_patterns)),
]
