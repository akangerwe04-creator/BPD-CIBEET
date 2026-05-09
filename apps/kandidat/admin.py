from django.contrib import admin
from .models import Kandidat


@admin.register(Kandidat)
class KandidatAdmin(admin.ModelAdmin):
    list_display = ('nomor_urut', 'nama', 'kategori', 'dusun', 'aktif')
    list_filter = ('kategori', 'aktif', 'dusun')
    search_fields = ('nama',)
