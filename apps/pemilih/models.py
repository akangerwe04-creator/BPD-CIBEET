from django.db import models
from apps.wilayah.models import TPS


class Pemilih(models.Model):
    nik = models.CharField(max_length=16, unique=True, verbose_name='NIK')
    nama = models.CharField(max_length=200, verbose_name='Nama Lengkap')
    tps = models.ForeignKey(TPS, on_delete=models.CASCADE, related_name='pemilih_set', verbose_name='TPS')
    hak_pilih_wilayah = models.BooleanField(default=True, verbose_name='Hak Pilih Wilayah')
    hak_pilih_perempuan = models.BooleanField(default=False, verbose_name='Hak Pilih Perempuan')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Pemilih'
        verbose_name_plural = 'Pemilih'
        ordering = ['tps', 'nama']

    def __str__(self):
        return f'{self.nik} - {self.nama}'
