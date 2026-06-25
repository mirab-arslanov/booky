from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class BaseTitleModel(models.Model):
    title = models.CharField('Название', max_length=150)

    class Meta:
        abstract = True


class BaseTextModel(models.Model):
    text = models.TextField('Текст', blank=True, null=True)

    class Meta:
        abstract = True


# class Series(BaseTitleModel):
#     author = models.ForeignKey(
#         User, on_delete=models.CASCADE,
#         verbose_name='Автор', related_name='series'
#     )


class Character(models.Model):
    name = models.CharField('Имя', max_length=150)
    role = models.CharField(
        'Роль', max_length=300, blank=True, null=True,
        help_text='Роль в истории'
    )
    description = models.TextField(
        'Описание внешности', help_text='Как выглядит ваш герой?',
        blank=True, null=True
    )
    image = models.ImageField('Изображение', blank=True, null=True)


class Story(BaseTitleModel):
    genre = models.CharField('Жанр', max_length=150, blank=True, null=True)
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

    author = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name='Автор', related_name='series'
    )
    # series = models.ForeignKey(
    #     Series, on_delete=models.CASCADE,
    #     verbose_name='Серия', related_name='story'
    # )
    character = models.ManyToManyField(
        Character, verbose_name='Персонажи', related_name='story'
    )


# class Idea(BaseTitleModel, BaseTextModel):
#     story = models.ForeignKey(
#         Story, on_delete=models.CASCADE, verbose_name='История'
#     )


# class KeyPoint(BaseTitleModel, BaseTextModel):
#     pass


# class StoryLine(BaseTitleModel):
#     description = models.TextField('Описание', blank=True, null=True)
#     key_point = models.ForeignKey(
#         KeyPoint, on_delete=models.CASCADE, verbose_name='Ключевая точка'
#     )
#     story = models.ForeignKey(
#         Story, on_delete=models.CASCADE, verbose_name='История'
#     )
