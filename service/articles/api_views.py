import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Article


def _serialize_article(article: Article) -> dict:
    return {
        'id': article.id,
        'title': article.title,
        'author': article.author,
        'content': article.content,
        'created_at': article.created_at.isoformat(),
        'updated_at': article.updated_at.isoformat(),
    }


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def api_articles(request):
    """GET /api/articles — список статей; POST /api/articles — создание статьи."""
    if request.method == 'GET':
        data = [_serialize_article(a) for a in Article.objects.all()]
        return JsonResponse({'articles': data, 'count': len(data)})

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Некорректный JSON'}, status=400)

    title = (payload.get('title') or '').strip()
    content = (payload.get('content') or '').strip()
    author = (payload.get('author') or 'API Client').strip()

    if not title or not content:
        return JsonResponse({'error': 'Поля title и content обязательны'}, status=400)

    article = Article.objects.create(title=title, content=content, author=author)
    return JsonResponse(_serialize_article(article), status=201)


@csrf_exempt
@require_http_methods(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_article_detail(request, article_id):
    """GET / PUT / PATCH / DELETE для конкретной статьи по ID."""
    article = get_object_or_404(Article, pk=article_id)

    if request.method == 'GET':
        return JsonResponse(_serialize_article(article))

    if request.method == 'DELETE':
        article.delete()
        return JsonResponse({'status': 'deleted', 'id': article_id})

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Некорректный JSON'}, status=400)

    if 'title' in payload and payload['title'].strip():
        article.title = payload['title'].strip()
    if 'content' in payload and payload['content'].strip():
        article.content = payload['content'].strip()
    if 'author' in payload and payload['author'].strip():
        article.author = payload['author'].strip()

    article.save()
    return JsonResponse(_serialize_article(article))