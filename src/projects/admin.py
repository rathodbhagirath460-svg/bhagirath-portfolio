from django.contrib import admin

# Register your models here.

from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'is_featured',
        'is_published', 'created_at'
    )
    list_filter = ('is_published', 'is_featured')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}