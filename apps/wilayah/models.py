from django.db import models


class Dusun(models.Model):
    nama = models.CharField(max_length=100, unique=True, verbose_name='Nama Dusun')
    keterangan = models.TextField(blank=True, verbose_name='Keterangan')

    class Meta:
        verbose_name = 'Dusun'
        verbose_name_plural = 'Dusun'
        ordering = ['nama']

    def __str__(self):
        return self.nama


class RW(models.Model):
    nomor = models.CharField(max_length=10, verbose_name='Nomor RW')
    dusun = models.ForeignKey(Dusun, on_delete=models.CASCADE, related_name='rw_set', verbose_name='Dusun')
    keterangan = models.TextField(blank=True, verbose_name='Keterangan')

    class Meta:
        verbose_name = 'RW'
        verbose_name_plural = 'RW'
        ordering = ['dusun', 'nomor']
        unique_together = ('nomor', 'dusun')

    def __str__(self):
        return f'RW {self.nomor} - {self.dusun}'


class TPS(models.Model):
    nomor = models.PositiveIntegerField(unique=True, verbose_name='Nomor TPS')
    dusun = models.ForeignKey(Dusun, on_delete=models.CASCADE, related_name='tps_set', verbose_name='Dusun')
    dpt_wilayah = models.PositiveIntegerField(default=0, verbose_name='DPT Keterwakilan Wilayah')
    dpt_perempuan = models.PositiveIntegerField(default=0, verbose_name='DPT Keterwakilan Perempuan')
    keterangan = models.TextField(blank=True, verbose_name='Keterangan')

    class Meta:
        verbose_name = 'TPS'
        verbose_name_plural = 'TPS'
        ordering = ['nomor']

    def __str__(self):
        return f'TPS {self.nomor} - {self.dusun}'
