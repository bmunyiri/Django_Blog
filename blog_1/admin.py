from django.contrib import admin
from blog_1.models import Post


class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "body",
    )


# Register your models here.
admin.site.register(Post, PostAdmin)
