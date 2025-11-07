from django.contrib import admin
from .models import Article, Tag, Scope


class RelationshipInline(admin.TabularInline):
    model = Scope
    extra = 5
    autocomplete_fields = ['tag']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    inlines = [RelationshipInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
