from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class BaseModel(models.Model):
    title = models.CharField('Название', max_length=150)

    class Meta:
        abstract = True


class Genre(BaseModel):
    pass


class Story(BaseModel):
    logline = models.CharField(
        'Логлайн', max_length=150, blank=True, null=True
    )
    setting = models.TextField('Сеттинг', blank=True, null=True)
    tone = models.TextField('Тон', blank=True, null=True)
    theme = models.TextField(
        'Тема',
        help_text='Какой посыл или идею несет ваша история?',
        blank=True, null=True
    )
    protagonist = models.TextField('Протагонист', blank=True, null=True)
    conflict_antagonist = models.TextField(
        'Конфликт/Антагонист', blank=True, null=True
    )

    author = models.ForeignKey(User, on_delete=models.CASCADE)
    genre = models.ManyToManyField(Genre)


class Character(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=300, blank=True, null=True)
    description = models.TextField(
        'Описание внешности', help_text='Как выглядит ваш герой?',
        blank=True, null=True
    )
    image = models.ImageField(blank=True, null=True)


class Idea(BaseModel):
    text = models.TextField(blank=True, null=True)


class KeyPoint(BaseModel):
    text = models.TextField(blank=True, null=True)


class StoryLine(BaseModel):
    description = models.TextField(blank=True, null=True)
    key_point = models.ForeignKey()
