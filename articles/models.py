from django.db import models
from django.core.exceptions import ValidationError


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='Раздел')

    def __str__(self):
        return self.name


class Article(models.Model):

    title = models.CharField(max_length=256, verbose_name='Название')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(null=True, blank=True, verbose_name='Изображение',)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'

    def __str__(self):
        return self.title


class Scope(models.Model):
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, verbose_name='Раздел')
    article = models.ForeignKey('Article', on_delete=models.CASCADE, related_name='scopes', verbose_name='Статья')
    is_main = models.BooleanField(default=False, verbose_name='Основной раздел')

    class Meta:
        verbose_name = 'Тематический раздел'
        verbose_name_plural = 'ТЕМАТИКИ СТАТЬИ'

    def __str__(self):
        return f'{self.article.title} — {self.tag.name}'

    def clean(self):
        if self.is_main:
            main_scopes = Scope.objects.filter(article=self.article, is_main=True)
            if self.pk:
                main_scopes = main_scopes.exclude(pk=self.pk)
            if main_scopes.exists():
                raise ValidationError('У статьи может быть только один основной раздел.')