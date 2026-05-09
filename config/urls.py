"""
URL configuration for BPD Cibeet E-Rekap project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls')),
    path('kandidat/', include('apps.kandidat.urls')),
    path('wilayah/', include('apps.wilayah.urls')),
    path('pemilih/', include('apps.pemilih.urls')),
    path('rekap/', include('apps.rekap.urls')),
    path('', lambda request: redirect('rekap:beranda' if hasattr(request.user, 'role') and request.user.is_authenticated else 'accounts:login'), name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
