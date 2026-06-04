# core/models.py

from django.db import models
from django.utils.text import slugify


class BreadType(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    intro = models.TextField(blank=True)
    image = models.ImageField(upload_to="bread_types/", blank=True, null=True)
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class BreadSection(models.Model):
    bread_type = models.ForeignKey(
        BreadType,
        on_delete=models.CASCADE,
        related_name="sections"
    )
    title = models.CharField(max_length=160, blank=True)
    paragraph = models.TextField(blank=True)
    image = models.ImageField(upload_to="bread_sections/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title or f"Section for {self.bread_type.title}"


class Event(models.Model):
    title = models.CharField(max_length=160)

    image = models.ImageField(
        upload_to="events/",
        blank=True,
        null=True
    )

    date = models.DateField()

    start_time = models.TimeField(
        blank=True,
        null=True
    )

    location = models.CharField(
        max_length=160,
        blank=True
    )

    description = models.TextField(blank=True)

    additional_info = models.TextField(
        blank=True
    )

    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return self.title