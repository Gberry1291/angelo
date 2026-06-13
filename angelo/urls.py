
from django.urls import path
from . import views
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.home, name="home"),
    path("bread/<slug:slug>/", views.bread_detail, name="bread_detail"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("kontakt/", views.contact, name="contact"),
    path("kontakt/danke/", views.contact_success, name="contact_success"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)