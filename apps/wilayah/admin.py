from django.contrib import admin
from .models import Dusun, RW, TPS


@admin.register(Dusun)
class DusunAdmin(admin.ModelAdmin):
    list_display = ('nama', 'keterangan')
    search_fields = ('nama',)


@admin.register(RW)
class RWAdmin(admin.ModelAdmin):
    list_display = ('nomor', 'dusun')
    list_filter = ('dusun',)


@admin.register(TPS)
class TPSAdmin(admin.ModelAdmin):
    list_display = ('nomor', 'dusun', 'dpt_wilayah', 'dpt_perempuan')
    list_filter = ('dusun',)
