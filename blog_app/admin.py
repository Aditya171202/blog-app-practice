from django.contrib import admin
from .models import Author, Post


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author_username', 'updated_at', 'created_at')
    list_filter = ('author', 'created_at')
    search_fields = ('title', 'content')

    def author_username(self, obj):
        return obj.author.user.username
    author_username.short_description = 'Author Username'
