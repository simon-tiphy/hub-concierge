from django.db import models

class Shop(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    description = models.TextField()
    keywords = models.TextField(help_text="Comma-separated keywords")
    logo_url = models.URLField(blank=True, null=True)
    map_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

    def get_keywords_list(self):
        return [k.strip().lower() for k in self.keywords.split(',')]
