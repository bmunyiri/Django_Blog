from django.db import models
from django.urls import reverse

# Create your models here.
class Post(models.Model):
    primary_key = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
    )
    body = models.TextField()


    def __str__(self):
        full_name = self.author.get_full_name() or self.author.username
        return f"{self.title} by {full_name} - {self.body[:50]}..."


    def get_absolute_url(self):
        return reverse("post_detail", kwargs={"pk": self.pk})



