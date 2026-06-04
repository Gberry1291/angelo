from django.shortcuts import render, get_object_or_404
from .models import BreadType, Event


def home(request):
    bread_types = BreadType.objects.filter(is_published=True)
    events = Event.objects.filter(is_published=True)

    return render(request, "angelo/home.html", {
        "bread_types": bread_types,
        "events": events,
    })


def bread_detail(request, slug):
    bread_types = BreadType.objects.filter(is_published=True)
    bread = get_object_or_404(
        BreadType.objects.prefetch_related("sections"),
        slug=slug,
        is_published=True,
    )

    return render(request, "angelo/bread_detail.html", {
        "bread_types": bread_types,
        "bread": bread,
    })

def event_detail(request, pk):
    event = get_object_or_404(
        Event,
        pk=pk,
        is_published=True
    )

    bread_types = BreadType.objects.filter(is_published=True)

    return render(request, "angelo/event_detail.html", {
        "event": event,
        "bread_types": bread_types,
    })