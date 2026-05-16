from django.contrib import admin
from .models import Article, Podcast, Resource

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    fields = ('title', 'body', 'cover_image', 'pdf_file')

class PodcastAdmin(admin.ModelAdmin):
    list_display = ('episode_number', 'title', 'release_date')
    search_fields = ('title',)

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')

admin.site.register(Article, ArticleAdmin)
admin.site.register(Podcast, PodcastAdmin)

admin.site.site_header = "Agora ThinkLab - ადმინ პანელი"
admin.site.site_title = "Agora Admin"