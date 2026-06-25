from django import forms

from .models import Story, Character


# class SeriesForm(forms.ModelForm):

#     class Meta:
#         model = Series
#         fields = ('title',)


class StoryForm(forms.ModelForm):

    class Meta:
        model = Story
        exclude = ('author',)


class CharacterForm(forms.ModelForm):

    class Meta:
        model = Character
        fields = ('name', 'role', 'description', 'image')


# class IdeaForm(forms.ModelForm):

#     class Meta:
#         model = Idea
#         exclude = ('story',)


# class KeyPointForm(forms.ModelForm):

#     class Meta:
#         model = KeyPoint
#         fields = ('title', 'text')


# class StoryLineForm(forms.ModelForm):

#     class Meta:
#         model = StoryLine
#         fields = ('title', 'description', 'key_point')
