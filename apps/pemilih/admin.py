from django.contrib import admin
from .models import Pemilih


@admin.register(Pemilih)
class PemilihAdmin(admin.ModelAdmin):
    list_display = ('nik', 'nama', 'tps', 'hak_pilih_wilayah', 'hak_pilih_perempuan')
    list_filter = ('tps', 'hak_pilih_wilayah', 'hak_pilih_perempuan')
    search_fields = ('nik', 'nama')
