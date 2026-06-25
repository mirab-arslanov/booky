from django.views.generic import (
    CreateView, UpdateView, DeleteView, ListView, DetailView, TemplateView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Story, Character
from .forms import StoryForm, CharacterForm


class IndexView(TemplateView):
    template_name = 'pages/index.html'


class StoryListView(ListView, LoginRequiredMixin):
    model = Story
    ordering = 'id'
    paginate_by = 10
    template_name = 'templates/stories.html'


class StoryDetailView(DetailView, LoginRequiredMixin):
    model = Story
    template_name = 'templates/story.html'


class StoryCreateView(CreateView, LoginRequiredMixin):
    model = Story
    form_class = StoryForm
    template_name = 'templates/stories.html'
    success_url = reverse_lazy('story:detail')


class StoryDeleteView(DeleteView, LoginRequiredMixin):
    model = Story
    template_name = 'templates/story.html'
    success_url = reverse_lazy('story:list')


class StoryUpdateView(UpdateView, LoginRequiredMixin):
    model = Story
    form_class = StoryForm
    template_name = 'templates/story.html'
    success_url = reverse_lazy('story:detail')


class CharacterListView(ListView):
    model = Character
    ordering = 'id'
    paginate_by = 20
    template_name = 'templates/characters.html'


class CharacterDetailView(DetailView):
    model = Character
    template_name = 'templates/character.html'


class CharacterCreateView(CreateView):
    model = Character
    form_class = CharacterForm
    template_name = 'templates/characters.html'
    success_url = reverse_lazy('character:detail')


class CharacterDeleteView(DeleteView):
    model = Character
    template_name = 'templates/character.html'
    success_url = reverse_lazy('character:list')


class CharacterUpdateView(UpdateView):
    model = Character
    form_class = CharacterForm
    template_name = 'templates/character.html'
    success_url = reverse_lazy('character:detail')
