# core/admin.py

from django.contrib import admin
from .models import BreadType, BreadSection, Event


class BreadSectionInline(admin.StackedInline):
    model = BreadSection
    extra = 1


@admin.register(BreadType)
class BreadTypeAdmin(admin.ModelAdmin):
    list_display = ["title", "is_published", "order"]
    prepopulated_fields = {"slug": ("title",)}
    inlines = [BreadSectionInline]


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["title", "date", "location", "is_published"]
    list_filter = ["is_published", "date"]