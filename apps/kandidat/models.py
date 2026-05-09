from django.db import models
from apps.wilayah.models import Dusun


class Kandidat(models.Model):
    KATEGORI_CHOICES = [
        ('WILAYAH', 'Keterwakilan Wilayah'),
        ('PEREMPUAN', 'Keterwakilan Perempuan'),
    ]

    nomor_urut = models.PositiveIntegerField(verbose_name='Nomor Urut')
    nama = models.CharField(max_length=200, verbose_name='Nama Kandidat')
    kategori = models.CharField(max_length=10, choices=KATEGORI_CHOICES, verbose_name='Kategori')
    dusun = models.ForeignKey(
        Dusun,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='kandidat_set',
        verbose_name='Dusun (untuk Wilayah)',
        help_text='Isi hanya untuk kandidat Keterwakilan Wilayah',
    )
    foto = models.ImageField(upload_to='kandidat/', blank=True, null=True, verbose_name='Foto')
    keterangan = models.TextField(blank=True, verbose_name='Keterangan')
    aktif = models.BooleanField(default=True, verbose_name='Aktif')

    class Meta:
        verbose_name = 'Kandidat'
        verbose_name_plural = 'Kandidat'
        ordering = ['kategori', 'nomor_urut']
        unique_together = ('nomor_urut', 'kategori')

    def __str__(self):
        return f'No. {self.nomor_urut} - {self.nama} ({self.get_kategori_display()})'
