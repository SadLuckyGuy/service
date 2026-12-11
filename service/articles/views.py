from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import ArticleForm


def article_list(request):
    """Отображение статей: /articles"""
    articles = Article.objects.all()
    return render(request, 'articles/article_list.html', {'articles': articles})


def article_create(request):
    """Создание статьи: /articles/create"""
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('articles:list')
    else:
        form = ArticleForm()
    return render(request, 'articles/article_form.html', {
        'form': form,
        'page_title': 'Новая публикация',
        'button_text': 'Опубликовать',
    })


def article_edit(request, article_id):
    """Редактирование статьи: /articles/<id>/edit"""
    article = get_object_or_404(Article, pk=article_id)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('articles:list')
    else:
        form = ArticleForm(instance=article)
    return render(request, 'articles/article_form.html', {
        'form': form,
        'article': article,
        'page_title': f'Редактирование: {article.title}',
        'button_text': 'Сохранить изменения',
    })