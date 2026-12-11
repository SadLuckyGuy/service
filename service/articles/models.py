from django.db import models


class Article(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    content = models.TextField('Текст публикации')
    author = models.CharField('Автор', max_length=100, default='Аноним')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title