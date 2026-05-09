from django.contrib import admin
from .models import RekapTPS, DetailRekap


class DetailRekapInline(admin.TabularInline):
    model = DetailRekap
    extra = 0


@admin.register(RekapTPS)
class RekapTPSAdmin(admin.ModelAdmin):
    list_display = ('tps', 'kategori', 'suara_sah', 'suara_tidak_sah', 'status', 'submitted_at')
    list_filter = ('kategori', 'status', 'tps__dusun')
    inlines = [DetailRekapInline]


@admin.register(DetailRekap)
class DetailRekapAdmin(admin.ModelAdmin):
    list_display = ('rekap', 'kandidat', 'jumlah_suara')
    list_filter = ('rekap__kategori',)
