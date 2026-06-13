from django.shortcuts import render, get_object_or_404,redirect
from .models import BreadType, Event
from django.conf import settings
from django.core.mail import send_mail
from .forms import ContactForm
import time
from django.utils import timezone

def home(request):
    today = timezone.localdate()

    bread_types = BreadType.objects.filter(is_published=True)

    events = Event.objects.filter(
        is_published=True,
        date__gte=today,
    ).order_by("date", "start_time")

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

def contact(request):
    bread_types = BreadType.objects.filter(is_published=True)

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]

            full_message = f"""
Neue Nachricht über die Website

Name: {name}
E-Mail: {email}

Nachricht:
{message}
"""

            started = request.session.get("contact_form_time")

            if started:
                elapsed = time.time() - started

                if elapsed < 3:
                    form.add_error(None, "Form submitted too quickly.")

            send_mail(
                subject=f"Website Kontakt: {subject}",
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )

            return redirect("contact_success")

    else:
        request.session["contact_form_time"] = time.time()
        form = ContactForm()

    return render(request, "angelo/contact.html", {
        "form": form,
        "bread_types": bread_types,
    })


def contact_success(request):
    bread_types = BreadType.objects.filter(is_published=True)

    return render(request, "angelo/contact_success.html", {
        "bread_types": bread_types,
    })