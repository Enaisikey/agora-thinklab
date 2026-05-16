from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    pdf_file = models.FileField(upload_to='pdfs/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

class Podcast(models.Model):
    title = models.CharField(max_length=200)
    youtube_url = models.URLField()
    episode_number = models.IntegerField()
    release_date = models.DateField()

    def __str__(self):
        return f"Episode {self.episode_number}: {self.title}"

    class Meta:
        ordering = ['-episode_number']

class Resource(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    pdf_file = models.FileField(upload_to='resources/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title