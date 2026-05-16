from django.shortcuts import render, get_object_or_404
from .models import Article, Podcast, Resource

def home(request):
    latest_articles = Article.objects.all()[:3]
    latest_podcasts = Podcast.objects.all()[:3]
    return render(request, 'mainapp/home.html', {
        'articles': latest_articles,
        'podcasts': latest_podcasts,
    })

def article_list(request):
    all_articles = Article.objects.all()
    return render(request, 'mainapp/articles.html', {'articles': all_articles})

def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'mainapp/article_detail.html', {'article': article})

def podcast_list(request):
    all_podcasts = Podcast.objects.all()
    return render(request, 'mainapp/podcasts.html', {'podcasts': all_podcasts})

def resource_list(request):
    resources = Resource.objects.all()
    return render(request, 'mainapp/resources.html', {'resources': resources})