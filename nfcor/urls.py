from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.contrib.auth.views import LoginView
from .views import development_continues


urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    # path('pages/', include('django.contrib.flatpages.urls')),
    path('about/', TemplateView.as_view(template_name='main/about.html'), name='about'),
    path('vozmogm/', TemplateView.as_view(template_name='main/vozmogn.html'), name='vozmogm'),
    path('vozmogm/ekg', TemplateView.as_view(template_name='main/ekg.html'), name='ekg'),
    path('vozmogm/hkg', TemplateView.as_view(template_name='main/hekg.html'), name='hekg'),
    path('vozmogm/ehokg', TemplateView.as_view(template_name='main/ehokg.html'), name='ehokg'),
    path('vozmogm/smad', TemplateView.as_view(template_name='main/smad.html'), name='smad'),
    path('contacts/', TemplateView.as_view(template_name='main/contacts.html'), name='contacts'),
    path('', include('core.urls')),
    path('users/', include('users.urls', namespace='users')),
    path('messaging/', include('messaging.urls')),
    path('anketa/', include('anketa.urls')),
    path('pages/', include('django.contrib.flatpages.urls')),

    path('account/login/', LoginView.as_view(template_name='users/login.html'), name='login'),
    path('users/register/', LoginView.as_view(template_name='main/register.html'), name='register'),

    path('development/', development_continues, name='development'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
