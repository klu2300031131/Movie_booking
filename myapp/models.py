from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255)
    image_url = models.URLField()
    genre = models.CharField(max_length=255)
    duration = models.IntegerField(help_text="Duration in minutes")
    release_date = models.DateField()
    rating = models.FloatField()
    reviews = models.TextField()
    description = models.TextField()

    def __str__(self):
        return self.title
